# Submission

## 1. Fight card

The scored config (`ROWS=50 PRESET=medium`) on seed 12345, then a second seed (1470) to show the delta holds. Both seeds were fixed before either fight ran. The card files and the per-request log of both fights are in [`card/`](card/).

[[CARD_SEED_12345_MD]]

### Second seed: 1470

[[CARD_SEED_1470_SUMMARY]]

## 2. Team

**route-and-repair**: one `qwen2.5:3b` (1.93 GB), four stages, and the referee's own drop rule.

**Why this split.** The stock team asks one model to clean ten rows at a time. In my first runs, the 3B model often handed a row back with its errors still in it (27 of 44 dirty rows on seed 777). So each stage gets only the job a small model does reliably:

- **gate** (10 rows per request) marks every row `"drop": true`. The referee removes only empty-id rows and extra copies of an id, and always keeps one copy of every real id, so this is a safe duplicate pass: the model never has to decide what a duplicate is.
- **split** (a route on `id`) sends empty-id rows to **junk**, which marks them for removal, and every real row to **clean**. Junk is a safety net: the gate's flags already remove empty-id rows, so junk only gets an empty-id row that came through the gate without its flag.
- **clean** (1 row per request) returns the whole row, cleaned with the generator's public knowledge: the 31 vendors and their categories, the category synonyms, the seven date formats and seven amount formats, the amount/category swap, note spacing and quotes, and a few case examples.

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

**Which stage made the difference.** I changed one thing at a time and kept every run. These runs use a small development harness that calls the referee's own dataset, pipeline and grader functions and sends the same requests to Ollama directly (CPU-only machine, so a 900 s request timeout instead of the official 120 s; same seeds for stock and team). The official numbers are the fight cards in section 1; every development run, with its team file and prompts, is in [`notes/`](notes/).

| Change (one at a time) | Seed | Delta vs stock before → after | Broken cells |
|---|---|---|---|
| Sparse answers, batch 5 → batch 1 | 777 | +8.2 → −29.5 | 6 → 2 |
| Full-row answers at batch 1 | 777 | −29.5 → +16.4 | 2 → 1 |
| Case examples in the clean prompt | 777 / 12345 | +16.4 → +21.1 / +22.3 → +28.4 | 1 → 0 / 15 → 15 |
| Route empty ids to junk | 12345 | +28.4 → +48.2 | 15 → 0 |
| Category synonym table and note phrases in the clean prompt | 2026 | +39.2 → +40.2 | 0 → 1 |

1. **One row per request, whole row back.** At batch 1, an answer format that listed only the changed fields (plus id, vendor and category) made the model hand rows back untouched: on seed 777, 27 of the 44 dirty rows came back with every error still in place (2 at batch 5). Asking for the whole row back cut that to 4.
2. **Case examples.** On seed 777, 7 of the 8 category misses and 2 of the 3 vendor misses left at that point were capital letters only (`Dining`, `RENT`). Two lines of case examples raised the category repair rate from 66.7% to 83.3% there, and from 67.9% to 82.1% on seed 12345.
3. **The junk route.** With the gate and clean alone, three empty-id rows on seed 12345 came through the gate without their drop flags and stayed, and each kept junk row costs five cells. With empty ids routed to a small junk stage whose only job is to mark them, those three rows went to junk and were removed: 15 broken cells became 0. In the ten runs of the final version junk got no rows and made no requests, so it costs nothing when it is not needed.

**Does the gap hold?** I tuned the prompts on five seeds (2026, 4242, 12345, 777, 101), where the final team scores +40.2, +30.1, +54.4, +30.5 and +23.2 over stock (mean +35.7). Then I froze the submitted team (the same stages and prompt files) and ran it on five seeds I had not used for tuning (1 to 5): +26.0, +21.1, +23.7, +34.3 and +45.0, a mean of +30.0 and a lowest of +21.1 (seeds 2 to 5 alone: mean +31.0; the kit's public 20-row sample, which both teams see, comes from seed 1). Across all ten seeds the team beats stock every time, with 90.3% net repair on average. Against the previous version (gate of 20 rows, no synonym table), on the four seeds both were run on, the mean went from +33.4 to +37.1 and the lowest from +21.1 to +23.2.

**What the gate is worth.** I also ran the submitted team with the gate stage taken out (the same split, junk and clean stages, batch sizes and prompt files), once on each of the same ten seeds. Without the gate, 1 to 5 extra copies of an id stayed in every run (29 in all, none with the gate), and the referee scores none of the repairs on an id that keeps an extra copy. Net repair was lower on eight seeds, level on one (777) and higher on one (101, by 2.4 points): 6.1 points lower on average. The gate did not lower broken cells (10 with it, 5 without, over the ten runs). Without the gate, junk received 1 to 5 empty-id rows per run and none of them stayed. The table is in [`notes/`](notes/README.md).

**What did not help:** splitting the clean step in two (dates and amounts, then vendors, categories and notes) broke 22 cells and fell from +23.5 to +1.3 on seed 12345; a separate vendor/category stage after clean broke 11 cells and took seed 777 from +16.4 to 0.0; `qwen2.5:1.5b` in place of the 3B model roughly halves the weights but fell from +23.5 to +3.7 on seed 12345 (categories at 17.9%).

**Where the remaining misses are.** Across the ten development seeds, 87 cells stay wrong; 39 are categories, most of them a synonym left in place. The next step I would take is a route on the exact vendor name to a stage that writes only the category: replaying that lookup on the saved outputs fixes 36 of the 39 and breaks none (a lookup check on saved outputs, not a model run).

**Pound for pound:** stock and my team run the same 1.93 GB model. On the seed-12345 card my team scores [CARD_NET_PER_GB] net repair per GB against stock's [STOCK_NET_PER_GB], and spends [CARD_SECONDS] request seconds over [CARD_REQUESTS] requests against stock's [STOCK_SECONDS] over [STOCK_REQUESTS]: the price of cleaning one row per request.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

[[ANSWER_Q1]]

**What did you look for in Otari (dashboard, logs, config) and not find?**

[[ANSWER_Q2]]

**Would you put Otari in front of your own local models after this? Why or why not?**

[[ANSWER_Q3]]

## 4. Video

[[VIDEO_URL]]
