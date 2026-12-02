# Fight cards

The two official fights, run on an Apple M5 Mac with 16 GB (`ROWS=50 PRESET=medium`, referee at upstream `main`, Otari 0.54.0, Ollama 0.40.19). Both seeds were fixed before either fight ran.

| Seed | Net repair, stock | Net repair, route-and-repair | Delta | Broken cells (stock / mine) | Requests served locally |
|---|---:|---:|---:|---|---|
| 12345 (scored) | 22.2% | 92.6% | +70.4 | 25 / 0 | 100% / 100% |
| 1470 | 55.7% | 95.3% | +39.6 | 12 / 0 | 100% / 100% |

Each folder holds the card the kit wrote (`card.md` and `card.json`, written by the kit as `fight-card.md` and `fight-card.json`), the per-request log (`requests.jsonl`, written as `fight-log.jsonl`) and the run's `run.json`. The files are renamed because the kit's `.gitignore` excludes the original names. `make check-card` passed on both `card.json` files before they were copied here.

`run.json` says `"working_tree_dirty": true` because the fights ran in a clone of the kit with my `team.yml` and `prompts/` copied in. The referee (`fightnight/`) was not changed, which is what `check-card` checks.
