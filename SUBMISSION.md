# Submission

## 1. Fight card

The scored config (`ROWS=50 PRESET=medium`) on seed 12345, then a second seed (1470) to show the delta holds. Both seeds were fixed before either fight ran. The card files and the per-request log of both fights are in [`card/`](card/).

[[CARD_SEED_12345_MD]]

### Second seed: 1470

[[CARD_SEED_1470_SUMMARY]]

## 2. Team

**route-and-repair**: one `qwen2.5:3b` (1.93 GB), four stages, and the referee's own drop rule.

**Why this split.** The stock team asks one model to clean ten rows at a time. In my runs, a 3B model's misses were rows handed back unchanged and, now and then, a value carried from one row into the next. So each stage gets only the job a small model does reliably:

- **gate** (10 rows per request) marks every row `"drop": true`. The referee removes only empty-id rows and extra copies of an id, and always keeps the last copy, so this is a safe duplicate pass: the model never has to decide what a duplicate is.
- **split** (a route on `id`) sends empty-id rows to **junk**, which marks them for removal, and every real row to **clean**.
- **clean** (1 row per request) returns the whole row, cleaned with the generator's public knowledge: the 31 vendors and their categories, the category synonyms, the seven date formats and seven amount formats, the amount/category swap, note spacing and quotes, and a few case examples.

```mermaid
flowchart LR
  gate["gate<br/>10 rows per request<br/>marks every row drop"] --> split{"split<br/>route on id"}
  split -- "empty id" --> junk["junk<br/>20 rows per request<br/>marks junk for removal"]
  split -- "every other row" --> clean["clean<br/>1 row per request<br/>returns the whole row"]
  junk --> out["cleaned CSV"]
  clean --> out
  rule["referee drop rule, after every stage:<br/>removes flagged junk and extra copies,<br/>keeps the last copy of each id"] -.- out
```

**Which stage made the difference.** I changed one thing at a time and kept every run. These runs use a small development harness that calls the referee's own dataset, pipeline and grader functions and sends the same requests to Ollama directly (CPU-only machine, same seeds for stock and team). The official numbers are the fight cards in section 1; every development run, with its team file and prompts, is in [`notes/`](notes/).

| Change (one at a time) | Seed | Delta vs stock before → after | Broken cells |
|---|---|---|---|
| Sparse answers, batch 5 → batch 1 | 777 | +8.2 → −29.5 | 6 → 2 |
| Full-row answers at batch 1 | 777 | −29.5 → +16.4 | 2 → 1 |
| Case examples in the clean prompt | 777 / 12345 | +16.4 → +21.1 / +22.3 → +28.4 | 1 → 0 / 15 → 15 |
| Route empty ids to junk | 12345 | +28.4 → +48.2 | 15 → 0 |
| Category synonym table and note phrases in the clean prompt | 2026 | +39.2 → +40.2 | 0 → 1 |

1. **One row per request, whole row back.** At batch 1, a "return only what you changed" format made the model echo rows untouched (dates, vendors and categories left as they were); asking for the whole row fixed it.
2. **Case examples.** The remaining misses were capitalised categories (`Dining`, `RENT`) and all-caps vendors; two lines of examples closed most of them.
3. **The junk route.** With the gate and clean alone, the junk rows (empty ids) still came through on seed 12345, and each one costs five cells. Sending empty ids to a small junk stage whose only job is to mark them removed every one: 15 broken cells became 0.

**Does the gap hold?** I tuned the prompts on five seeds (2026, 4242, 12345, 777, 101), where the final team scores +40.2, +30.1, +54.4, +30.5 and +23.2 over stock (mean +35.7). Then I ran the exact submitted files on five seeds I had never used (1 to 5): +26.0, +21.1, +23.7, +34.3 and +45.0, a mean of +30.0 and a lowest of +21.1. Across all ten seeds the team beats stock every time, with 90.3% net repair on average. Against the previous version (gate of 20 rows, no synonym table), on the four seeds both were run on, the mean went from +33.4 to +37.1 and the lowest from +21.1 to +23.2, in 56% of the run time (1,172 s against 2,078 s per fight).

**What did not help:** splitting the clean step in two (dates and amounts, then vendors, categories and notes) broke 22 cells and fell from +23.5 to +1.3 on seed 12345; a separate vendor/category stage after clean broke 11 cells and took seed 777 from +16.4 to 0.0; `qwen2.5:1.5b` in place of the 3B model roughly halves the weights but fell from +23.5 to +3.7 on seed 12345 (categories at 17.9%).

**Pound for pound:** one model, 1.93 GB, [CARD_REQUESTS] requests, [CARD_SECONDS] s on the card ([CARD_NET_PER_GB] net repair per GB).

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
