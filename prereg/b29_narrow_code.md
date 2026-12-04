# Batch 29: do evolved message codes beat the fixed code through a narrow channel? PRE-REGISTRATION
(written from 08:43:17 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b29_narrow_code.sha256)

**Origin.** Batch 25 (designs/b25_RESULTS.md) found, unregistered, that at very narrow channels (k 4 and 8) the
evolved code beat paper 6's fixed code on both training and transfer reward. This batch is the confirmatory test on
fresh seeds. Disclosure: the priors below were set after seeing batch 25's paired transfer differences (exploratory):
e4 − k4 +0.18 (29/30 seeds positive) and e8 − k8 +0.12 (27/30). The lead's standing OK (12-03) covers running an
independent item while PIT would otherwise idle.

**G25.** As batch 25: Kirby, Cornish & Smith 2008; Ren et al. 2020; Chaabouni et al. 2020; Kharitonov & Baroni 2020;
Resnick et al. 2019 (capacity limits and compositionality). No new literature claim.

## Runs
- e1c_ratchet.py unchanged (frozen in batch 25).
- **Arms:** e4, k4, e8, k8 and k0; 40 FRESH seeds (_b29s00.._b29s39); 400 generations; 4 blocks of 10 per arm;
  20 jobs.
- **Host:** PIT only, pinned. e1b/e1c results are host-class sensitive (batch 25 ran on intel-1 msi), so every
  arm here runs on one host and the within-batch comparisons are paired by seed.
- Batch 25's absolute values are not expected to match exactly on this host class. Only the registered contrasts
  are tested.

## Readouts (b29_score.py; definitions as batch 25)
- R_late = mean training reward over the last third of generations.
- TR_late = mean transfer reward over transfer rows in the last third.

## Predictions (paired bootstrap over seeds, B 10000, seed 12345; HIT = registered direction with the 95% CI
excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | TR_late(e8) − TR_late(k8) > 0 | 0.80 |
| **P-2 (primary)** | TR_late(e4) − TR_late(k4) > 0 | 0.85 |
| P-3 | R_late(e8) − R_late(k8) > 0 | 0.80 |
| P-4 | R_late(e4) − R_late(k0) > 0 (the evolved code works at k 4) | 0.90 |

## Manipulation check (designs/mancheck_b29.json)
- **Fields:** EVOLVED and K per arm.
- **Differ pairs:** e4 vs k4, e8 vs k8, e4 vs e8, k4 vs k0.
- **Smoke:** all 20 jobs at 3 generations, before freezing. Gate on the scored runs, strict.

## Smoke result (before freezing)
mancheck_b29.json on all 20 jobs at 3 generations: PASSED (10 field checks; 4 differ pairs, 0 identical).
