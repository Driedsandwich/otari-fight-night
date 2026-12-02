"""Development harness: run team files through the kit's own pipeline and grader, calling Ollama
directly (no Otari). For tuning only; real fight cards come from `make fight` on the kit.

Run from the kit clone root (so data/sample.csv resolves):
  uv run python notes/harness.py --team team.yml --team teams/x.yml --seeds 11,22,33 --rows 50 --out results.jsonl
Stock results are cached per (seed, rows, preset) in stock_cache.json next to --out.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
import time
from pathlib import Path

import httpx

sys.path.insert(0, str(Path.cwd()))
from fightnight.grade import grade  # noqa: E402
from fightnight.otari import ChatResult  # noqa: E402
from fightnight.pipeline import run_team  # noqa: E402
from fightnight.referee import load_sample, make_dataset  # noqa: E402
from fightnight.team import load_team  # noqa: E402
from fightnight import ollama as ollama_mod  # noqa: E402


def make_chat(base: str, timeout: float):
    http = httpx.Client(timeout=timeout)

    def chat(model: str, messages: list[dict], max_tokens: int) -> ChatResult:
        name = model.split(":", 1)[1] if model.startswith("ollama:") else model
        body = {"model": name, "messages": messages, "max_tokens": max_tokens, "temperature": 0.1}
        t0 = time.perf_counter()
        r = http.post(f"{base}/v1/chat/completions", json=body)
        sec = time.perf_counter() - t0
        r.raise_for_status()
        d = r.json()
        u = d.get("usage") or {}
        return ChatResult(content=d["choices"][0]["message"].get("content") or "", prompt_tokens=int(u.get("prompt_tokens") or 0),
                          completion_tokens=int(u.get("completion_tokens") or 0), seconds=sec, request_id=None, provider="ollama", model=name)

    return chat


DUMP = None


def run(team_path: Path, seed: int, rows: int, preset: str, chat, sizes: dict) -> dict:
    team = load_team(team_path)
    with tempfile.TemporaryDirectory() as td:
        golden, messy, sha = make_dataset(seed, rows, preset, Path(td))
    sample = load_sample()
    calls = []
    t0 = time.perf_counter()
    cleaned, stats = run_team(team, [dict(r) for r in messy], sample, chat, calls.append)
    wall = time.perf_counter() - t0
    g = grade(golden, messy, cleaned)
    if DUMP is not None:
        DUMP.mkdir(parents=True, exist_ok=True)
        (DUMP / f"{team.name}_{seed}_{rows}.json").write_text(json.dumps({"golden": golden, "messy": messy, "cleaned": cleaned}, ensure_ascii=False, default=str))
    weights = 0.0
    for m in team.models():
        m2 = m.split(":", 1)[1] if m.startswith("ollama:") else m
        weights += sizes.get(m2, 0.0)
    return {
        "team": team.name, "file": str(team_path), "seed": seed, "rows": rows, "preset": preset, "messy_sha": sha,
        "net": g.repair_pct, "fixed": g.fixed, "broken": g.broken, "problems": g.problems, "dup_kept": g.dup_kept,
        "dropped": g.dropped, "junk_kept": g.junk_kept, "per_column": g.per_column, "seconds": round(wall, 1),
        "requests": len(calls), "failed": sum(1 for c in calls if c.error), "unparsed": sum(c.unparsed for c in calls),
        "weights_gb": round(weights, 2),
        "stages": [{"name": s.name, "model": s.model, "requests": s.requests, "rows": s.rows, "seconds": round(s.seconds, 1),
                    "unparsed": s.unparsed, "refused_drops": s.refused_drops, "failed": s.failed_requests,
                    "prompt_tokens": s.prompt_tokens, "completion_tokens": s.completion_tokens} for s in stats],
        "at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--team", action="append", default=[])
    ap.add_argument("--seeds", default="11")
    ap.add_argument("--rows", type=int, default=50)
    ap.add_argument("--preset", default="medium")
    ap.add_argument("--ollama", default="http://127.0.0.1:11434")
    ap.add_argument("--timeout", type=float, default=900)
    ap.add_argument("--no-stock", action="store_true")
    ap.add_argument("--out", required=True)
    ap.add_argument("--dump-dir", default=None)
    a = ap.parse_args()
    global DUMP
    DUMP = Path(a.dump_dir) if a.dump_dir else None
    out = Path(a.out)
    cache_path = out.with_name("stock_cache.json")
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    chat = make_chat(a.ollama, a.timeout)
    sizes = ollama_mod.sizes(a.ollama)
    n = 0
    for seed in [int(s) for s in a.seeds.split(",") if s.strip()]:
        key = f"{seed}:{a.rows}:{a.preset}"
        if not a.no_stock and key not in cache:
            cache[key] = run(Path("teams/stock.yml"), seed, a.rows, a.preset, chat, sizes)
            cache_path.write_text(json.dumps(cache, indent=1))
        stock = cache.get(key)
        for t in a.team:
            r = run(Path(t), seed, a.rows, a.preset, chat, sizes)
            r["stock_net"] = stock["net"] if stock else None
            r["delta"] = round(r["net"] - stock["net"], 1) if stock else None
            with out.open("a") as f:
                f.write(json.dumps(r) + "\n")
            n += 1
            print(f"seed {seed} {r['team']}: net {r['net']} (stock {r['stock_net']}) delta {r['delta']} fixed {r['fixed']} broken {r['broken']} dup_kept {r['dup_kept']} {r['seconds']}s req {r['requests']} failed {r['failed']} unparsed {r['unparsed']}", flush=True)
    print(f"done {n} runs", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
