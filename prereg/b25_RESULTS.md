# Batch 25 results (scored 2026-12-03 08:35:52 PIT clock): an evolved code is more rule-like through a narrow channel, but it does not transfer better at k 16

- **Gates:**
  - All 8 registered hashes OK.
  - Pilot gate PASSED: R_late(e16) − R_late(k0) = +0.43 [+0.39, +0.46], n 6.
  - 27 of 27 main jobs done on msi. The manipulation gate PASSED: 4 differ pairs, 0 identical.
  - The pool's checkout commit changed mid-batch (aad7cc35 → e23864e1) because unrelated files were committed. All
    registered files are hash-identical.
- **P-1 HIT (narrow channel → more rule-like code):** RL(e8) − RL(e64) = +0.27 [+0.12, +0.47], 24/28 positive.
  - Cells: RL e4 0.36, e8 0.35, e16 0.28, e64 0.09.
  - 2 e64 seeds have undefined RL (_b25s03, _b25s14, registered undefined state), so P-1 has n = 28.
- **P-2 REVERSED (registered miss):** TR_late(e16) − TR_late(k16) = −0.059 [−0.094, −0.027], 10/30 positive. At
  k 16 the fixed code of paper 6 transfers better than the evolved code.
- **P-3 HIT (wide channel → evolved code trains worse):** R_late(e64) − R_late(k64) = −0.25 [−0.28, −0.22], 0/30
  positive.
- **Cells (R / TR):**

  | k | evolved | fixed |
  |---|---|---|
  | 4 | 1.20 / 1.10 | 0.87 / 0.92 |
  | 8 | 1.19 / 1.10 | 0.95 / 0.97 |
  | 16 | 1.16 / 1.02 | 1.09 / 1.08 |
  | 64 | 0.96 / 0.88 | 1.21 / 1.17 |
  | k0 (no culture) | 0.74 / 0.83 | |

- **Reading:**
  - Evolved codes beat the fixed code at very narrow channels (k 4, 8) on both training and transfer.
  - The advantage fades by k 16 and reverses at k 64, where the evolved code has 64 × 80 × 2 genes to tune.
  - Narrowing the channel pushes evolved codes towards rule content (P-1).
- **Exploratory, not tested:** the k 4 / k 8 transfer advantage of evolved codes was not a registered contrast.
  It needs its own prereg before any claim.
