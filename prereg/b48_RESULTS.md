# Batch 48 RESULTS: lower decoder mutation lets the bits carry a little, but no code evolves from scratch. OUTCOME "load helps, no code"
**Note (2026-12-04, paper 13 v3 red-team pass):** the reported line "the reward gain is not carried by better rule-sign decoding" is too strong. Within each SD, seeds with higher SO have larger A_bits (r 0.56–0.75), and SO exceeds the key's 0.500 at every SD, so the bits plausibly carry the same weak sign signal with less decoder noise at low load (paper 13 §4.6, R labels). Numbers unchanged.
(scored 01:22 PIT clock, 2026-12-04; prereg designs/b48_decoder_sd.md, frozen f67e79d at 00:40:21)

**Gates.**
- Hashes OK (9 files).
- Strict mancheck PASSED: 41 fields, 8 pairs, 0 byte-identical.
- 27/27 jobs on msi, 0 failed.
- **Deviation (disclosed):** 2 jobs ran at the freeze commit f67e79d8 and 25 at 2 later descendant commits:
  0b1b5408 ×19 and 851e6030 ×6. `git diff` from f67e79d is empty at each for e1l, e1f, e1c, e1b, b48_score and
  mancheck.

## Verdicts (fresh tags _b48s00..29; paired bootstrap, B 10000, seed 12345; generations 266–399)
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-3 (validity, per SD) | R(e8Fc) − R(k0) CI upper < 0.25 | 0.02: −0.072; 0.01: −0.036; 0.005: −0.010; 0.002: +0.002 [−0.001, +0.006] | HIT at every SD |
| **P-1 (primary)** | CODE at ≥ 1 of SD 0.01 / 0.005 / 0.002 | A_bits passes Holm at all three, but SO is 0.523, 0.523 and 0.517 (bar 0.60) | **miss** |
| **P-2 (primary; monotonicity)** | slope of A_bits on log2(SD) < 0 | −0.0082 [−0.0112, −0.0053] per doubling | **HIT** |
| P-4 (anchor) | no code at SD 0.02 | A_bits −0.021 [−0.031, −0.011], SO 0.519 | HIT (replicates batch 39) |

**OUTCOME (pre-registered rule): "load helps, no code".**

| Decoder SD | A_bits = R(e8F) − R(e8Fc) | SO(e8F) | e8F − k0 | e8Fc − k0 | lt(e8F) |
|---|---|---|---|---|---|
| 0.02 | −0.021 [−0.031, −0.011], 7/30 | 0.519 | −0.093 | −0.072 | −1.65 |
| 0.01 | +0.010 [+0.004, +0.017], 21/30 | 0.523 | −0.026 | −0.036 | −1.10 |
| 0.005 | +0.017 [+0.010, +0.023], 26/30 | 0.523 | +0.007 [−0.000, +0.014] | −0.010 | −0.65 |
| 0.002 | +0.009 [+0.005, +0.013], 23/30 | 0.517 | +0.011 [+0.008, +0.015], 26/30 | +0.002 | −0.38 |

- k0 R = 0.712.
- SO slope on log2(SD) (reported): +0.0008 [−0.0006, +0.0022]. Decoded accuracy does not rise as load falls.

## Reading (as fixed in the prereg, for paper 13 v3)
- **"Load helps, no code":** lower decoder load increases what the bits carry. At SD ≤ 0.01 the bits beat the constant
  key in reward, and at 0.002 the evolved arm is slightly above no culture. But no code reaching the CODE bar evolves
  within 400 generations: decoded sign accuracy stays at 0.52 at every SD. Load is part of the obstacle, and
  discovery is limited too.
- **Reported, not registered:**
  - The bits' gain is not monotone in detail (largest at 0.005), and decoded accuracy does not rise with lower load.
    So the reward gain is not carried by better rule-sign decoding.
  - The constant-key arm's cost relative to no culture shrinks as decoder load falls (−0.072 → +0.002). This is the
    same load story as batch 47: less decoder noise.
  - The trust gene collapses less at lower load (−1.65 → −0.38).
