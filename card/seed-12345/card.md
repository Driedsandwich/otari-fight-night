# Fight card: Otari Fight Night

**route-and-repair** beat the stock team by **+70.4 points**: net repair 92.6% vs 22.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T02:38:28+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: macOS 27.2.1 (arm64)
- CPU: Apple M5
- RAM: 16 GB
- GPU: Apple M5 (unified memory)
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 22.2% | **92.6%** (+70.4) |
| Problems fixed | 43 / 81 | 75 / 81 |
| Clean cells broken | 25 | 0 |
| Cells exactly right (reference) | 76.2% | 97.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 4 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 69 |
| Request seconds (including failures) | 182.9 | 182.9 |
| Requests | 12 | 56 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 11.5 | 48.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 17.6%, amount 84.6%, category 53.6%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 88.2%, amount 100.0%, category 89.3%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 56 |
| Errors | 0 | 0 |
| Prompt tokens | 17576 | 104524 |
| Completion tokens | 6519 | 6624 |
| Avg gateway latency (ms) | 15115 | 3217 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| gate | qwen2.5:3b | 6 | 58 | 91.0 | 3 | 0 |
| junk | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| clean | qwen2.5:3b | 50 | 50 | 91.9 | 1 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| gate | 4123 | 3447 | 6.8% | 49.8% | ollama: 6 |
| junk | 0 | 0 | 0.0% | 0.0% | n/a |
| clean | 100401 | 3177 | 93.2% | 50.2% | ollama: 50 |

Most request time: **clean** (50.2%). Most tokens: **clean** (93.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4845
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `14502a437984`, stock `13571dac3037`.
