# Batch 51 RESULTS: lowering encoder AND decoder mutation together does not let a code evolve from scratch. OUTCOME "total load helps, no code"
**Note (2026-12-04, paper 13 v4 red-team pass):** L1's SO is 0.519 (printed 0.520 below). The P-2 HIT is carried by the L1 → L2 step: A_bits falls from L2 to L3 (−0.009 [−0.016, −0.003]), so the gain is not monotone in total load (paper 13 §4.7, Q labels). The scorer prints "written" and writes OUTCOME to JSON, as batch 48. Numbers otherwise unchanged.
(scored 14:55 PIT clock, 2026-12-04; prereg designs/b51_total_load.md, frozen 73a600d at 14:22:43)

**Gates.**
- Hashes OK (10 files).
- Strict mancheck PASSED: 37 fields, 6 pairs, 0 byte-identical.
- 21/21 jobs on msi, 0 failed, all at the freeze commit 73a600d3 (no deviation).

## Verdicts (fresh tags _b51s00..29; paired bootstrap, B 10000, seed 12345; generations 266–399)
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-3 (validity, per level) | e8Fc − k0 CI upper < 0.25 | L1 −0.078; L2 −0.015; L3 +0.002 [−0.001, +0.004] | HIT at every level |
| **P-1 (primary)** | CODE at L2 or L3 | A_bits passes Holm at both, but SO is 0.522 (L2) and 0.518 (L3); the bar is 0.60 | **miss** |
| **P-2 (primary; monotonicity)** | slope of A_bits on log2(decoder SD) < 0 | −0.0090 [−0.0119, −0.0061] | **HIT** |
| P-4 (anchor) | no code at L1 | A_bits −0.020 [−0.029, −0.011], SO 0.520 | HIT |

**OUTCOME (pre-registered rule): "total load helps, no code".**

| Level (encoder SD, decoder SD) | A_bits = R(e8F) − R(e8Fc) | SO(e8F) | e8F − k0 | lt(e8F) |
|---|---|---|---|---|
| L1 (0.05, 0.02) | −0.020 [−0.029, −0.011], 6/30 | 0.520 | −0.098 | −1.73 |
| L2 (0.025, 0.005) | +0.017 [+0.011, +0.023], 26/30 | 0.522 | +0.002 [−0.003, +0.008] | −0.61 |
| L3 (0.01, 0.002) | +0.007 [+0.003, +0.011], 21/30 | 0.518 | +0.009 [+0.004, +0.014] | −0.18 |

- k0 R = 0.708.
- SO slope on log2(decoder SD) (reported): +0.0004 [−0.0011, +0.0020].

## Reading (verbatim from the prereg, for paper 13 v4)
"Lowering total load increases what the bits carry, but no code reaching the CODE bar evolves within 400 generations.
Load is part of the obstacle, and discovery is limited too, now with encoder load lowered as well."

## Reported, not registered
- The pattern is almost the same as batch 48's, where only decoder mutation was lowered: A_bits +0.017 / +0.009 and
  SO 0.52 there. Lowering encoder mutation as well adds nothing detectable within 400 generations. This is a
  cross-batch comparison, on the same host class.
- Decoded accuracy does not rise as total load falls.
