# Batch 38 RESULTS: the evolved bits never beat the genetic prior at any rate of change; fixed-code culture helps at every rate
**Note (12-03, paper 13 red-team 2b):** "never beat" reads "did not detectably beat" (paper 13 §4.1, red-team 1b m4), and reading 3's trust-collapse cost story is superseded by paper 13 §5 (batch 41 P-6); numbers unchanged. R_late = generations 266–399.
(scored 14:54:48 PIT clock, 2026-12-03; prereg designs/b38_rate_sweep.md, frozen 4e0a277 at 12:31:43)

**Gates.**
- Hashes OK.
- Strict mancheck PASSED: all fields, 39 differ pairs, 0 identical.
- Registered reuse check: e1e_e8R_g10_b38chk_0 is cmp-identical to e1d_e8R_b37_0, so batch 37's G 10 cells are valid.
- 76/76 jobs on msi; 30 paired seeds.
- Deviation (added 12-03 after paper 13 red-team review 1b): the jobs ran at later commits than the freeze commit (runner log). The freeze commit is an ancestor of every run commit, and `git diff` from it is empty for every simulator and scorer file this batch uses.

## Verdicts
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-1 (primary) | slope of A_gene on log2 G > 0 | +0.044 [+0.041, +0.047] | **HIT** |
| P-2 (primary) | A_code(G 2) < 0 AND A_code(G 200) > 0 | G 2: −0.149 [−0.153, −0.144]; G 200: +0.012 [−0.027, +0.051] | **miss** (only the first half holds) |
| P-3 | A_bits > 0 at ≥ 1 G (Holm) | no G passes; the best is G 50, +0.033 [−0.003, +0.069] | **miss** |
| P-4 | slope of A_cult > 0 | +0.026 (erratum: was +0.027) [+0.023, +0.029] | HIT |
| P-5 | A_gene(G 2) < 0 | −0.115 [−0.121, −0.108] | HIT |

## Contrasts by rate (mean, 95% CI, seeds positive of 30)
| G | A_gene = e8Rc − k0R | A_cult = k8R − k0R | A_bits = e8R − e8Rc | A_code = e8R − k8R |
|---|---|---|---|---|
| 2 | −0.115 [−0.121, −0.108] 0 | +0.018 [+0.014, +0.021] 30 | −0.016 [−0.023, −0.009] 6 | −0.149 [−0.153, −0.144] 0 |
| 5 | −0.106 [−0.115, −0.097] 0 | +0.098 [+0.090, +0.104] 30 | −0.015 [−0.024, −0.005] 9 | −0.218 [−0.227, −0.209] 0 |
| 10 | −0.100 [−0.110, −0.091] 0 | +0.134 [+0.124, +0.142] 30 | −0.014 [−0.025, −0.002] 10 | −0.248 [−0.258, −0.238] 0 |
| 25 | −0.076 [−0.096, −0.057] 3 | +0.176 [+0.169, +0.183] 30 | −0.017 [−0.038, +0.005] 11 | −0.269 [−0.283, −0.255] 0 |
| 50 | −0.068 [−0.099, −0.037] 6 | +0.179 [+0.170, +0.187] 30 | +0.033 [−0.003, +0.069] 16 | −0.214 [−0.239, −0.190] 0 |
| 100 | +0.043 [+0.014, +0.070] 21 | +0.184 [+0.147, +0.208] 29 | −0.004 [−0.043, +0.038] 13 | −0.145 [−0.182, −0.100] 1 |
| 200 | +0.244 [+0.210, +0.278] 30 | +0.214 [+0.189, +0.237] 29 | −0.018 [−0.057, +0.019] 13 | +0.012 [−0.027, +0.051] 16 |

- Static world (batch 37): e8c − k0 = +0.503 and k8 − k0 = +0.222.
- Reported slopes: A_bits +0.002 [−0.002, +0.006]; A_code +0.020 [+0.015, +0.025].
- The interpolated A_code crossover is at G ≈ 190, but A_code at G 200 is not different from 0.

## Cells: R_late (trust gene lt, late)
| G | e8R | e8Rc | k8R | k0R |
|---|---|---|---|---|
| 2 | 0.644 (−1.90) | 0.660 (−1.83) | 0.793 (1.19) | 0.775 (2.16) |
| 5 | 0.642 (−1.82) | 0.657 (−1.82) | 0.860 (0.42) | 0.763 (2.14) |
| 10 | 0.649 (−1.63) | 0.663 (−1.51) | 0.898 (0.77) | 0.763 (2.65) |
| 25 | 0.654 (−1.27) | 0.671 (−1.10) | 0.923 (0.73) | 0.747 (1.96) |
| 50 | 0.690 (−0.39) | 0.657 (−0.75) | 0.904 (1.09) | 0.725 (2.62) |
| 100 | 0.853 (0.24) | 0.857 (0.19) | 0.998 (1.44) | 0.814 (2.82) |
| 200 | 1.024 (1.82) | 1.042 (1.67) | 1.012 (2.04) | 0.798 (2.67) |

Static (batch 37): e8 1.200 (2.79), e8c 1.240 (3.23), k8 0.959 (2.42), k0 0.737 (2.61). lt is not used by k0.

## Reading
1. **The genes-versus-culture pattern of classic theory appears, but the evolved code is on the genes side.**
   - The genetic prior (e8Rc) is harmful at G ≤ 50, helpful at G ≥ 100, and the best arm in a static world.
   - Fixed-code culture (k8R) helps at every rate, even at G 2 (+0.018, 30/30), and more as change slows (P-4).
   - Fixed culture beats the genetic prior up to G 100. They are about level at G 200 (1.012 vs 1.042), and genes
     win in the static world.
2. **The evolved bits carry nothing beyond the genetic prior at any rate (P-3 miss; the A_bits slope is ~0).**
   - The evolved code never beats the fixed code (A_code ≤ 0 at every G; it ties only at G 200).
   - So at no tested rate does this evolved encoder/decoder become a code. It behaves as a genetic prior
     everywhere, and as one that is slow to track the world.
3. **Why the evolved arms fall below no culture under fast change (observation; not tested).**
   - Their trust gene collapses: lt −1.9 at G 2, versus a default prior of log precision 0 in k0.
   - The e1c decoder applies exp(lt) as the prior precision on EVERY feature (mm = 1 always). Evolution discounts a
     wrong inherited prior by lowering lt, and that leaves a WEAKER prior than the no-culture default.
   - This is an architectural cost of the evolved decoder, not of culture. Paper 13 should state it.
4. **Implication for paper 13's general half.** In this model, culture pays at every rate only through a shared
   fixed code. The evolved code is genetic memory at every rate. Batch 39 (frozen 3482329, now running on msi)
   tests whether a code evolves once genetic memory is impossible.
