# Submission

## 1. Fight card

The scored config (`ROWS=50 PRESET=medium`) on seed 12345, then a second seed (1470) to show the delta holds. I chose both seeds before either fight ran. The card files and the per-request log of both fights are in [`card/`](card/).

### Seed 12345: the card I submit

**route-and-repair** beat the stock team by **+70.4 points**: net repair 92.6% vs 22.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T02:38:28+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

#### Machine

- OS: macOS 27.2.1 (arm64)
- CPU: Apple M5
- RAM: 16 GB
- GPU: Apple M5 (unified memory)
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

#### Stock vs your team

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

#### Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 56 |
| Errors | 0 | 0 |
| Prompt tokens | 17576 | 104524 |
| Completion tokens | 6519 | 6624 |
| Avg gateway latency (ms) | 15115 | 3217 |
| Cost | $0.00 | $0.00 |

#### Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| gate | qwen2.5:3b | 6 | 58 | 91.0 | 3 | 0 |
| junk | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| clean | qwen2.5:3b | 50 | 50 | 91.9 | 1 | 0 |

##### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| gate | 4123 | 3447 | 6.8% | 49.8% | ollama: 6 |
| junk | 0 | 0 | 0.0% | 0.0% | n/a |
| clean | 100401 | 3177 | 93.2% | 50.2% | ollama: 50 |

Most request time: **clean** (50.2%). Most tokens: **clean** (93.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

#### Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4845
- Answer-key check: no dataset ids or golden rows found in prompts

#### Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `14502a437984`, stock `13571dac3037`.


### Second seed: 1470

| Metric | Stock | route-and-repair |
|---|---:|---:|
| Net repair | 55.7% | 95.3% |
| Delta vs stock (points) | — | +39.6 |
| Clean cells broken | 12 | 0 |
| Requests | 12 | 56 |
| Request seconds | 179.9 | 176.9 |
| Requests served locally | 100% | 100% |

**Why the seed-12345 gap is wider than in development.** My team's net repair on the card (92.6%) is close to its development run on the same seed (95.1%). Stock is what moved: 22.2% on this Mac, with 25 clean cells broken, against 40.7% on the CPU-only development machine. An earlier stock run on this Mac through the development harness, on the same seed, also gave 22.2% and 25 broken cells. So most of the difference between +70.4 here and +54.4 in development is on stock's side. Seed 1470 was never used in development, and there the team leads by +39.6.

## 2. Team

**route-and-repair**: one `qwen2.5:3b` (1.93 GB), four stages (three model stages and one route, so the card's stage table lists gate, junk and clean), and the referee's own drop rule.

**Why this split.** The stock team (`teams/stock.yml`) asks one model to clean ten rows at a time and a second pass to check them; on the seed-12345 card it broke 25 clean cells. Smaller batches alone did not fix this in my development runs: with one row per request and an answer that listed only the changed fields, 27 of the 44 dirty rows on seed 777 came back with every error still in place (item 1 below). So each stage gets only the job a small model does reliably:

- **gate** (10 rows per request) marks every row `"drop": true`. The referee removes only empty-id rows and extra copies of an id, and always keeps one copy of every real id, so this is a safe duplicate pass: the model never has to decide what a duplicate is.
- **split** (a route on `id`) sends empty-id rows to **junk**, which marks them for removal, and every real row to **clean**. Junk is a safety net: the gate's flags already remove empty-id rows, so junk only gets an empty-id row that came through the gate without its flag.
- **clean** (1 row per request) returns the whole row, cleaned with what the kit's public data generator (`fightnight/corrupt.py`) shows: the 31 vendors and their categories, the category synonyms, the seven date formats and seven amount formats, the amount/category swap, note spacing and quotes, and a few case examples.

```mermaid
%%{init: {"flowchart": {"htmlLabels": false}}}%%
flowchart LR
  gate["gate
  10 rows each
  every row: drop"] --> split{"split
  route on id"}
  split -- "empty id" --> junk["junk
  20 rows each
  marks junk"]
  split -- "every other row" --> clean["clean
  1 row each
  whole row back"]
  junk --> out["cleaned CSV"]
  clean --> out
  rule["referee rule
  drops junk and
  extra copies,
  keeps one copy"] -.- out
```

**Reading the card.** The line "Real rows a model tried to delete (refused)" is large for my team by design: the gate flags every row, and the referee refuses the flag on each unique row and keeps it. Some clean answers carry a drop flag too (21 to 30 in each development run of the final team, against 36 to 47 from the gate), and the referee refuses those as well. A refused flag costs no cell.

**Which stage made the difference.** I changed one thing at a time and kept every run. These runs use a small development harness that calls the referee's own dataset, pipeline and grader functions and sends the same requests to Ollama directly (CPU-only machine, so a 900 s request timeout instead of the official 120 s; same seeds for stock and team). The fight cards in section 1 come from the kit's own `make fight`; every development run, with its team file and prompts, is in [`notes/`](notes/).

| Change (one at a time) | Seed | Delta vs stock before → after | Broken cells |
|---|---|---|---|
| Sparse answers, batch 5 → batch 1 | 777 | +8.2 → −29.5 | 6 → 2 |
| Full-row answers at batch 1 | 777 | −29.5 → +16.4 | 2 → 1 |
| Case examples in the clean prompt | 777 / 12345 | +16.4 → +21.1 / +22.3 → +28.4 | 1 → 0 / 15 → 15 |
| Route empty ids to junk | 12345 | +28.4 → +48.2 | 15 → 0 |
| Category synonym table and note phrases in the clean prompt | 2026 | +39.2 → +40.2 | 0 → 1 |

1. **One row per request, whole row back.** At batch 1, an answer format that listed only the changed fields (plus id, vendor and category) made the model hand rows back untouched: on seed 777, 27 of the 44 dirty rows came back with every error still in place (2 at batch 5). Asking for the whole row back cut that to 4.
2. **Case examples.** On seed 777, 7 of the 8 category misses and 2 of the 3 vendor misses left at that point were capital letters only (`Dining`, `RENT`). Two lines of case examples raised the category repair rate from 66.7% to 83.3% there, and from 67.9% to 82.1% on seed 12345.
3. **The junk route.** With the gate and clean alone, three empty-id rows on seed 12345 came through the gate without their drop flags and stayed, and each kept junk row costs five cells. With empty ids routed to a small junk stage whose only job is to mark them, those three rows went to junk and were removed: 15 broken cells became 0. In the ten development runs of the final version junk got no rows and made no model calls.

**Does the gap hold?** These are development runs (the official cards are in section 1). I tuned the prompts on five seeds (2026, 4242, 12345, 777, 101), where the final team scores +40.2, +30.1, +54.4, +30.5 and +23.2 over stock (mean +35.7). Then I froze the submitted team (the same stages and prompt files) and ran it on five seeds I had not used for tuning (1 to 5): +26.0, +21.1, +23.7, +34.3 and +45.0, a mean of +30.0 and a lowest of +21.1 (seeds 2 to 5 alone: mean +31.0; the kit's public 20-row sample, which both teams see, comes from seed 1). Across all ten seeds the team beats stock every time, with 90.3% net repair on average. Against the previous version (gate of 20 rows, no synonym table), on the four seeds both were run on (2026, 12345, 777, 101), the mean went from +33.4 to +37.1 and the lowest from +21.1 to +23.2.

**What the gate is worth.** I also ran the submitted team with the gate stage taken out (the same split, junk and clean stages, batch sizes and prompt files), once on each of the same ten seeds. Without the gate, 1 to 5 extra copies of an id stayed in every run (29 in all, none with the gate), and the referee scores none of the repairs on an id that keeps an extra copy. Net repair was lower on eight seeds, level on one (777) and higher on one (101, by 2.4 points): 6.1 points lower on average. With the gate, broken cells were higher, not lower: 10 over the ten runs, against 5 without it. Without the gate, junk received 1 to 5 empty-id rows per run and none of them stayed. The table is in [`notes/`](notes/README.md).

**What did not help:** splitting the clean step in two (dates and amounts, then vendors, categories and notes) broke 22 cells and fell from +23.5 (the same gate with one batch-5 clean stage, run 5 in `notes/`) to +1.3 on seed 12345; a separate vendor/category stage after clean broke 11 cells and took seed 777 from +16.4 to 0.0; `qwen2.5:1.5b` in place of the 3B model roughly halves the weights but fell from +23.5 to +3.7 on seed 12345 (categories at 17.9%).

**Where the remaining misses are.** Across the ten development seeds, 87 cells stay wrong; 39 are categories, most of them a synonym left in place. The next step I would take is a route on the exact vendor name to a stage that writes only the category, and only when the current category is not already one of the kit's own category names: replaying that lookup on the saved outputs fixes 36 of the 39 and breaks none. Without that guard it fixes 37 but turns 3 correct categories wrong (a lookup check on saved outputs, not a model run).

**Pound for pound:** stock and my team run the same 1.93 GB model. On the seed-12345 card my team scores 48.0 net repair per GB against stock's 11.5. The price of cleaning one row per request is the number of requests and the prompt tokens: 56 requests against stock's 12, and 104,524 prompt tokens against 17,576 in Otari's usage table. Request seconds were the same on this card, 182.9 for each team: in mine the gate's 6 requests took 91.0 s and the clean stage's 50 one-row requests took 91.9 s, while stock's 12 requests of up to ten rows took 182.9 s. So for the same request seconds and the same weights, my team gets about four times stock's net repair per GB.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

**My answer:** The only wait on my side was the machine. My Mac was busy with other work, so I restarted it before the scored fights; after the restart both fights ran cleanly. The team itself is one 1.93 GB model. Everything else went through without me stepping in, because an AI coding agent did the setup and ran the fights.

*Notes from the AI agent's run log:*

1. **A repo made with "Use this template" fails the card check, though the referee code is identical.** Create a repo from the template, clone it, and run `git log -1 --format=%h -- fightnight`: it returns the template's new root commit, and the card records that as the referee commit. In a clone of upstream, `git merge-base --is-ancestor <that commit> origin/main` exits 1, so the check reports "referee commit … is not on origin/main". The `fightnight/` files do not differ from upstream. Workaround used here: run the fights in a plain clone of upstream and copy only `team.yml`, the prompts and `SUBMISSION.md` into the entry repo.
2. **Docker without Docker Desktop on macOS.** colima with Homebrew's `docker` and `docker-compose` works, but with `DOCKER_CONFIG` pointing at a separate folder (to find the compose plugin), `docker compose up -d` failed with "failed to connect to the docker API at unix:///var/run/docker.sock". `DOCKER_HOST=unix://$HOME/.colima/default/docker.sock` fixed it. One line about colima in the README would save that step.
3. **Memory on a shared 16 GB machine.** A `ROWS=20` development fight on the same Mac, with other work open, took swap from 13.4 to 18.2 GB and free disk from 6.8 to 0.5 GB (colima VM plus the model). The README's "16 GB: two 3B" reads as a machine doing nothing else; a note on closing other work first would help.
4. **The 120 s request timeout on CPU-only machines.** On an Intel N100 with CPU-only inference, one stock request of 10 rows took about 2 min 20 s, so stock would time out under the default. One failed stock request fails the card check, and the card does not record the timeout that was used.
5. **Without `SEED`, every run draws a new seed** (`random.SystemRandom()`). Comparing teams needs a fixed `SEED`, which is easy to miss from the README's first example.

**What did you look for in Otari (dashboard, logs, config) and not find?**

**My answer:** A way to jump from a failed request in the fight log straight to that request in Otari. I worked through an AI coding agent and did not open the dashboard myself, so this is the one gap I would close first.

*Notes from the AI agent's run log:*

1. **A link from a logged request to Otari.** Otari returns an `Otari-Request-ID` header, and the dashboard can open one request by that ID, but the kit does not write the ID into `fight-log.jsonl`. A bad row in the log cannot be followed to its request in Otari.
2. **Usage per stage.** The card's Otari table is per team key only (requests, errors, tokens, latency, cost). The per-stage table (gate, junk, clean) comes from the referee's own counters. Otari 0.54.0 supports request tags, but the kit does not tag requests by stage, so Otari cannot show what the gate cost against the clean stage. Tagging each request with team and stage would make Otari the one source for both tables.
3. **The timeout on the card.** The card's reproduce line has no `TIMEOUT_SECONDS`, so when a stock timeout decides whether the card passes, the card alone does not say under what timeout it ran.
4. The agent did not open the dashboard either: it needs the master key, and this setup was run without reading any keys.

**Would you put Otari in front of your own local models after this? Why or why not?**

**My answer:** Yes. Otari counts usage per key, and its answers say which provider served each request, so there is a record that everything ran locally.

*Notes from the AI agent's run log:*

1. **Accounting with no extra code.** Two keys behind one gateway counted stock and the team separately. The `Otari-Provider` header on each answer is what proves "100% local" on the card, which is stronger evidence than the team's own logging.
2. **Features the kit does not use yet.** Per the Otari 0.54.0 docs, token and request caps apply even to zero-priced local models, and a routing policy can fall back to another candidate when one fails. Both matter once more than one machine serves the models.
3. **What this entry would change next time.** The 44 development runs called Ollama directly, because the development harness needed a much longer timeout on a CPU-only machine; only the scored fights went through Otari. Routing development through Otari too would give every run the same usage numbers.

*Under each question, the first answer is mine. The notes under it were written by the AI coding agent that ran my setup and fights, from its run log and from reading the kit and the Otari 0.54.0 source and docs.*

## 4. Video

Demo video (1 min 35 s, screen recording with my own voice and English captions): https://youtu.be/aYHWC8xDP2U

The same file as an MP4: https://github.com/Driedsandwich/otari-fight-night/releases/download/demo-video/route-and-repair-demo.mp4

It shows `make fight` running (recorded earlier, played back at 3x), the fight card for seed 12345, and what I changed in `team.yml` and why.
