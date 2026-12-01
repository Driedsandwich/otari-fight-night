# Development runs behind route-and-repair

These are the tuning runs behind the write-up in [SUBMISSION.md](../SUBMISSION.md). The official
numbers are the fight cards in [`../card/`](../card/); everything here is supporting evidence.

## How these runs were made

- [`harness.py`](harness.py) imports the kit's own `make_dataset`, `run_team` and `grade` from
  `fightnight/`, and sends the same chat requests straight to Ollama instead of through Otari, with a 900 s
  request timeout (the official fight uses 120 s).
  It ran on a small mini PC (Intel N100, 4 cores; Ollama reported CPU-only inference) so the
  laptop stayed free; that is why the seconds (wall time per run) are large. Stock and team always ran on the same seed, rows
  (50) and preset (medium).
- Run it from the root of a kit clone:
  `uv run python notes/harness.py --team team.yml --team notes/variants/teams/x_gate_full3_b1.yml --seeds 777,12345 --rows 50 --out results.jsonl`
- [`runs.jsonl`](runs.jsonl) has every run, including per-column and per-stage numbers. Its `file`
  field is the path on the machine that ran it: `final/team.yml` is the submitted
  [`team.yml`](../team.yml), and `final/ablation-no-gate.yml` is
  [`variants/teams/no_gate.yml`](variants/teams/no_gate.yml) (only its comment and prompt paths differ).
- [`variants/`](variants/) holds each team file and prompt in its last version. The submitted
  team is `x_gate10_route_full5_b1` under its final name: the same stages and batch sizes,
  and its three prompts are byte-identical to `gate.md`, `junk.md` and `clean.md`.

## The steps that mattered

| Change (one at a time) | Seed | Delta before → after | Broken cells |
|---|---|---|---|
| Sparse answers, batch 5 → batch 1 | 777 | +8.2 → −29.5 | 6 → 2 |
| Full-row answers at batch 1 | 777 | −29.5 → +16.4 | 2 → 1 |
| Case examples in the clean prompt | 777 / 12345 | +16.4 → +21.1 / +22.3 → +28.4 | 1 → 0 / 15 → 15 |
| Route empty ids to junk | 12345 | +28.4 → +48.2 | 15 → 0 |
| Category synonym table and note phrases | 2026 | +39.2 → +40.2 | 0 → 1 |

The final team on seeds it was tuned on (2026, 4242, 12345, 777, 101): +40.2, +30.1, +54.4,
+30.5, +23.2. With the team frozen, on seeds not used for tuning (1 to 5): +26.0, +21.1, +23.7, +34.3, +45.0
(seeds 2 to 5 alone: mean +31.0; seed 1 is the seed of the kit's public 20-row sample, which both
teams see).

## What the gate is worth

The submitted team with the gate stage taken out ([`no_gate`](variants/teams/no_gate.yml): the same
split, junk and clean stages, batch sizes and prompt files), one run on each of the same ten seeds
(runs 35 to 44). "With gate" is the final team's run on that seed (runs 25 to 34).

| Seed | With gate | Without gate | Gate minus no gate (points) | Extra copies kept (with / without) | Broken cells (with / without) |
|---|---|---|---|---|---|
| 12345 | 95.1% | 90.1% | +5.0 | 0 / 3 | 0 / 0 |
| 777 | 97.6% | 97.6% | +0.0 | 0 / 1 | 0 / 0 |
| 2026 | 89.2% | 77.5% | +11.7 | 0 / 4 | 1 / 1 |
| 4242 | 86.0% | 76.3% | +9.7 | 0 / 3 | 0 / 0 |
| 101 | 81.7% | 84.1% | −2.4 | 0 / 1 | 3 / 1 |
| 1 | 90.4% | 87.7% | +2.7 | 0 / 1 | 0 / 0 |
| 2 | 92.2% | 81.1% | +11.1 | 0 / 5 | 0 / 1 |
| 3 | 87.6% | 80.4% | +7.2 | 0 / 4 | 4 / 1 |
| 4 | 90.9% | 84.8% | +6.1 | 0 / 2 | 1 / 1 |
| 5 | 92.3% | 82.4% | +9.9 | 0 / 5 | 1 / 0 |
| Mean / total | 90.3% | 84.2% | +6.1 | 0 / 29 | 10 / 5 |

The gate was ahead on eight seeds, level on 777 and behind on 101. Without it, extra copies of an id
stayed in every run, and the referee scores none of the repairs on an id that keeps an extra copy.
The gate did not lower broken cells (10 with it, 5 without). Without the gate, junk received 1 to 5
empty-id rows per run and none of them stayed. One run per seed for each version; seconds are not
compared.

## Every run, in order

| # | Team | Stages | Seed | Stock | Team | Delta | Broken | Seconds | Requests |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [`x_full_b5`](variants/teams/x_full_b5.yml) | clean b5 `x_full.md` | 101 | 58.5% | 42.7% | -15.8 | 4 | 1629 | 12 |
| 2 | [`x_sparse_b5`](variants/teams/x_sparse_b5.yml) | clean b5 `x_sparse.md` | 101 | 58.5% | 58.5% | +0.0 | 4 | 616 | 12 |
| 3 | [`x_gate_sparse_b5`](variants/teams/x_gate_sparse_b5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse.md` | 101 | 58.5% | 65.9% | +7.4 | 4 | 2458 | 13 |
| 4 | [`x_gate_two_pass`](variants/teams/x_gate_two_pass.yml) | gate b20 `x_gate.md` → dates_amounts b5 `x_pass1.md` → vendor_category_note b5 `x_pass2.md` | 12345 | 40.7% | 42.0% | +1.3 | 22 | 1761 | 25 |
| 5 | [`x_gate_sparse_b5`](variants/teams/x_gate_sparse_b5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse.md` | 12345 | 40.7% | 64.2% | +23.5 | 2 | 955 | 14 |
| 6 | [`x_gate_sparse_b5_1p5`](variants/teams/x_gate_sparse_b5_1p5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse.md` | 12345 | 40.7% | 44.4% | +3.7 | 7 | 417 | 14 |
| 7 | [`x_gate_sparse_b5`](variants/teams/x_gate_sparse_b5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse.md` | 777 | 67.1% | 61.2% | -5.9 | 6 | 1185 | 13 |
| 8 | [`x_gate_sparse2_b5`](variants/teams/x_gate_sparse2_b5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse2.md` | 777 | 67.1% | 75.3% | +8.2 | 6 | 1059 | 13 |
| 9 | [`x_gate_sparse2_b5`](variants/teams/x_gate_sparse2_b5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse2.md` | 12345 | 40.7% | 58.0% | +17.3 | 9 | 1136 | 14 |
| 10 | [`x_gate_sparse2_b5`](variants/teams/x_gate_sparse2_b5.yml) | gate b20 `x_gate.md` → clean b5 `x_sparse2.md` | 101 | 58.5% | 75.6% | +17.1 | 8 | 1159 | 13 |
| 11 | [`x_gate_sparse2_b1`](variants/teams/x_gate_sparse2_b1.yml) | gate b20 `x_gate.md` → clean b1 `x_sparse2.md` | 777 | 67.1% | 37.6% | -29.5 | 2 | 935 | 53 |
| 12 | [`x_gate_sparse2_b3`](variants/teams/x_gate_sparse2_b3.yml) | gate b20 `x_gate.md` → clean b3 `x_sparse2.md` | 777 | 67.1% | 65.9% | -1.2 | 4 | 999 | 20 |
| 13 | [`x_gate_full2_b1`](variants/teams/x_gate_full2_b1.yml) | gate b20 `x_gate.md` → clean b1 `x_full2.md` | 777 | 67.1% | 83.5% | +16.4 | 1 | 1160 | 53 |
| 14 | [`x_gate_full2_b1`](variants/teams/x_gate_full2_b1.yml) | gate b20 `x_gate.md` → clean b1 `x_full2.md` | 12345 | 40.7% | 63.0% | +22.3 | 15 | 1331 | 56 |
| 15 | [`x_gate_sparse2_b3`](variants/teams/x_gate_sparse2_b3.yml) | gate b20 `x_gate.md` → clean b3 `x_sparse2.md` | 12345 | 40.7% | 71.6% | +30.9 | 2 | 1222 | 21 |
| 16 | [`x_gate_full3_b1`](variants/teams/x_gate_full3_b1.yml) | gate b20 `x_gate.md` → clean b1 `x_full3.md` | 777 | 67.1% | 88.2% | +21.1 | 0 | 1341 | 53 |
| 17 | [`x_gate_full2_b1_vc`](variants/teams/x_gate_full2_b1_vc.yml) | gate b20 `x_gate.md` → clean b1 `x_full2.md` → vendor_category b1 `x_vc.md` | 777 | 67.1% | 67.1% | +0.0 | 11 | 1739 | 103 |
| 18 | [`x_gate_full3_b1`](variants/teams/x_gate_full3_b1.yml) | gate b20 `x_gate.md` → clean b1 `x_full3.md` | 12345 | 40.7% | 69.1% | +28.4 | 15 | 1194 | 56 |
| 19 | [`x_gate_route_full3_b1`](variants/teams/x_gate_route_full3_b1.yml) | gate b20 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full3.md` | 12345 | 40.7% | 88.9% | +48.2 | 0 | 1323 | 54 |
| 20 | [`x_gate_route_full3_b1`](variants/teams/x_gate_route_full3_b1.yml) | gate b20 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full3.md` | 101 | 58.5% | 86.6% | +28.1 | 1 | 2440 | 53 |
| 21 | [`x_gate_route_full3_b1`](variants/teams/x_gate_route_full3_b1.yml) | gate b20 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full3.md` | 777 | 67.1% | 88.2% | +21.1 | 0 | 3334 | 58 |
| 22 | [`x_route_full4_b1`](variants/teams/x_route_full4_b1.yml) | split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full4.md` | 2026 | 49.0% | 78.4% | +29.4 | 0 | 846 | 59 |
| 23 | [`x_gate10_route_full3_b1`](variants/teams/x_gate10_route_full3_b1.yml) | gate b10 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full3.md` | 2026 | 49.0% | 88.2% | +39.2 | 0 | 1222 | 56 |
| 24 | [`x_gate_route_full3_b1`](variants/teams/x_gate_route_full3_b1.yml) | gate b20 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full3.md` | 2026 | 49.0% | 85.3% | +36.3 | 0 | 1215 | 53 |
| 25 | [`x_gate10_route_full5_b1`](variants/teams/x_gate10_route_full5_b1.yml) | gate b10 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full5.md` | 2026 | 49.0% | 89.2% | +40.2 | 1 | 1159 | 56 |
| 26 | [`x_gate10_route_full5_b1`](variants/teams/x_gate10_route_full5_b1.yml) | gate b10 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full5.md` | 4242 | 55.9% | 86.0% | +30.1 | 0 | 1192 | 56 |
| 27 | [`x_gate10_route_full5_b1`](variants/teams/x_gate10_route_full5_b1.yml) | gate b10 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full5.md` | 12345 | 40.7% | 95.1% | +54.4 | 0 | 1130 | 56 |
| 28 | [`x_gate10_route_full5_b1`](variants/teams/x_gate10_route_full5_b1.yml) | gate b10 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full5.md` | 777 | 67.1% | 97.6% | +30.5 | 0 | 1190 | 56 |
| 29 | [`x_gate10_route_full5_b1`](variants/teams/x_gate10_route_full5_b1.yml) | gate b10 `x_gate.md` → split (route on `id`) → junk b20 `x_junk.md` → clean b1 `x_full5.md` | 101 | 58.5% | 81.7% | +23.2 | 3 | 1209 | 56 |
| 30 | **route-and-repair** (`../team.yml`) | gate b10 `gate.md` → split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 1 | 64.4% | 90.4% | +26.0 | 0 | 1193 | 56 |
| 31 | **route-and-repair** (`../team.yml`) | gate b10 `gate.md` → split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 2 | 71.1% | 92.2% | +21.1 | 0 | 1212 | 57 |
| 32 | **route-and-repair** (`../team.yml`) | gate b10 `gate.md` → split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 3 | 63.9% | 87.6% | +23.7 | 4 | 1192 | 56 |
| 33 | **route-and-repair** (`../team.yml`) | gate b10 `gate.md` → split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 4 | 56.6% | 90.9% | +34.3 | 1 | 1195 | 56 |
| 34 | **route-and-repair** (`../team.yml`) | gate b10 `gate.md` → split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 5 | 47.3% | 92.3% | +45.0 | 1 | 1241 | 57 |
| 35 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 12345 | 40.7% | 90.1% | +49.4 | 0 | 1041 | 56 |
| 36 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 777 | 67.1% | 97.6% | +30.5 | 0 | 955 | 58 |
| 37 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 2026 | 49.0% | 77.5% | +28.5 | 1 | 3399 | 59 |
| 38 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 4242 | 55.9% | 76.3% | +20.4 | 0 | 741 | 56 |
| 39 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 101 | 58.5% | 84.1% | +25.6 | 1 | 732 | 57 |
| 40 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 1 | 64.4% | 87.7% | +23.3 | 0 | 697 | 55 |
| 41 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 2 | 71.1% | 81.1% | +10.0 | 1 | 746 | 59 |
| 42 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 3 | 63.9% | 80.4% | +16.5 | 1 | 751 | 57 |
| 43 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 4 | 56.6% | 84.8% | +28.2 | 1 | 697 | 55 |
| 44 | [`no_gate`](variants/teams/no_gate.yml) | split (route on `id`) → junk b20 `junk.md` → clean b1 `clean.md` | 5 | 47.3% | 82.4% | +35.1 | 0 | 769 | 60 |
