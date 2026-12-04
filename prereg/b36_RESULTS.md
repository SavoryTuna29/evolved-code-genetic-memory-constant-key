# Batch 36 results (scored 2026-12-03 11:04:57 PIT clock): the narrow-channel advantage replicates in a 32-feature world, with the same static-world caveat

- **Gates:** all registered hashes OK; 15 of 15 jobs done on msi. Manipulation gate PASSED (4 differ pairs, 0
  identical).
- **Verdicts:** all four registered predictions HIT.

| ID | Contrast (F 32) | Result [95% CI], seeds > 0 | Verdict |
|---|---|---|---|
| P-1 | TR(e8) − TR(k8) | +0.078 [+0.030, +0.127], 25/30 | HIT |
| P-2 | TR(e4) − TR(k4) | +0.175 [+0.131, +0.221], 29/30 | HIT |
| P-3 | R(e8) − R(k8) | +0.323 [+0.302, +0.344], 30/30 | HIT |
| P-4 | R(e4) − R(k0) | +0.546 [+0.524, +0.567], 30/30 | HIT |

- **Cells (R / TR):**

  | Arm | R | TR |
  |---|---|---|
  | e4 | 1.27 | 0.89 |
  | k4 | 0.86 | 0.72 |
  | e8 | 1.25 | 0.83 |
  | k8 | 0.93 | 0.75 |
  | k0 | 0.72 | 0.68 |

- **CAVEAT (paper 13 red-team review 1, M1):** this world is also static across generations, and the evolved
  arms inherit an 80 × k decoder. The replication therefore carries the same genetic-memory confound as batches
  25, 29 and 30.
- **Whether the advantage is cultural** is decided by batch 37: a redrawn world, a constant key and a winner
  shuffle.
