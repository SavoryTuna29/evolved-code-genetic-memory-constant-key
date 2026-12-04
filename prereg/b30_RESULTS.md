# Batch 30 results (scored 2026-12-03 09:54:27 PIT clock): the evolved code's gain needs lineage-matched messages

- **Gates:** all registered hashes OK; 21 of 21 jobs rc 0 on PIT. Manipulation gate PASSED (3 differ pairs, 0
  identical).
- **Verdicts:** all four registered predictions HIT, each with 30/30 seeds positive.

| ID | Contrast | Result [95% CI] | Verdict |
|---|---|---|---|
| P-1 | R(e8) − R(e8s) | +0.402 [+0.362, +0.439] | HIT |
| P-2 | R(e4) − R(e4s) | +0.393 [+0.355, +0.431] | HIT |
| P-3 | TR(e8) − TR(e8s) | +0.246 [+0.215, +0.276] | HIT |
| P-4 | TR(e4) − TR(e4s) | +0.223 [+0.194, +0.252] | HIT |

- **Reported:**

  | Arm | R | TR |
  |---|---|---|
  | e4 | 1.14 | 1.05 |
  | e4s | 0.75 | 0.83 |
  | e8 | 1.12 | 1.05 |
  | e8s | 0.72 | 0.81 |
  | e64 | 0.91 | 0.86 |
  | e64s | 0.50 | 0.68 |
  | k0 | 0.69 | 0.79 |

  Shuffled messages against no culture (k0):
  - e4s − k0: R +0.06 [+0.03, +0.10], TR +0.03 [+0.01, +0.06];
  - e8s − k0: R +0.03 [−0.01, +0.08], TR +0.01 [−0.02, +0.04];
  - e64s − k0: R −0.18, TR −0.12 (random messages actively mislead).
- **Reading:**
  - Almost the whole gain of the evolved code at narrow channels needs the message to come from the child's own
    lineage: about 90% of the e − k0 training gain is lost when the sender is random.
  - A decoder fed random bits recovers at most a small population-average prior (k 4: R +0.06).
  - So the evolved code carries lineage-specific information, not just a learned prior.
