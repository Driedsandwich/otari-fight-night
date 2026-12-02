# Fight card: Otari Fight Night

**route-and-repair** beat the stock team by **+39.6 points**: net repair 95.3% vs 55.7% on 50 rows (56 messy, 106 problems), preset `medium`. Generated 2026-12-02T02:44:36+00:00.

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
| Net repair | 55.7% | **95.3%** (+39.6) |
| Problems fixed | 71 / 106 | 101 / 106 |
| Clean cells broken | 12 | 0 |
| Cells exactly right (reference) | 81.6% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 76 |
| Request seconds (including failures) | 179.9 | 176.9 |
| Requests | 12 | 56 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 28.9 | 49.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.2%, vendor 44.0%, amount 95.5%, category 45.8%, note 62.5%

Repair rate per column, yours: date 96.3%, vendor 96.0%, amount 100.0%, category 91.7%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 56 |
| Errors | 0 | 0 |
| Prompt tokens | 17464 | 104529 |
| Completion tokens | 6524 | 6661 |
| Avg gateway latency (ms) | 14880 | 3108 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| gate | qwen2.5:3b | 6 | 56 | 89.8 | 0 | 0 |
| junk | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| clean | qwen2.5:3b | 50 | 50 | 87.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| gate | 4085 | 3515 | 6.8% | 50.8% | ollama: 6 |
| junk | 0 | 0 | 0.0% | 0.0% | n/a |
| clean | 100444 | 3146 | 93.2% | 49.2% | ollama: 50 |

Most request time: **gate** (50.8%). Most tokens: **clean** (93.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4845
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=1470 PRESET=medium ROWS=50 make fight`. Messy file sha256 `614aad425523`. Team file sha256 `14502a437984`, stock `13571dac3037`.
