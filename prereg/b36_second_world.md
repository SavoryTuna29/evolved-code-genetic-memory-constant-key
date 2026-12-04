# Batch 36: does the evolved code's narrow-channel advantage hold in a second world family (32 rule features)? PRE-REGISTRATION
(written from 10:31:01 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b36_second_world.sha256)

**Why.** For paper 13 (candidate). Batches 29 and 30 showed that, in paper 6's world (16 rule features, 64 items), an
evolved code beats paper 6's fixed code through a 4- or 8-bit channel, and that this needs lineage-matched messages.
The lead (12-03) asked for a test in a second world family, so that the claim is not one-world-only.

**G25.** As batches 25 and 30 (prereg/G25_paper13.md). No new literature claim.

## Model change: e1c_ratchet.py + --world (default "base" = unchanged)
- **"F32":** e1b's rule has 32 features instead of 16, set before the run. The rule is harder to learn in a life
  and to transmit.
  - The fixed code's rule bit-planes scale to F × Q = 128 bits.
  - The evolved code's input is Z = 32 + 64 = 96.
  - Nothing else changes.
- **Verified before freezing:** e8, k8 and e8s on _b25s00 for 60 generations, old vs new file on PIT: log.csv and
  transfer.csv are cmp-identical.
- **Disclosure (smoke _x, F32, 30 generations; the only F32 output seen):** R was e8 0.38, k8 0.28 and k0 0.21.

## Runs
- **Arms:** e4, k4, e8, k8 and k0 with --world F32.
- **Seeds:** 30 FRESH seeds (_b36s00..29); 400 generations; 3 blocks of 10 per arm; 15 jobs.
- **Host:** msi only (intel-1, pinned). Batch 25 also ran on msi; batch 29 replicated across classes.

## Readouts (b36_score.py; as batch 29)
- R_late: mean training reward over the last third of generations.
- TR_late: mean transfer reward over transfer rows in the last third.
- Contrasts are paired by seed.

## Predictions (paired bootstrap, B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | TR(e8) − TR(k8) > 0 | 0.60 |
| **P-2 (primary)** | TR(e4) − TR(k4) > 0 | 0.65 |
| P-3 | R(e8) − R(k8) > 0 | 0.70 |
| P-4 | R(e4) − R(k0) > 0 (the evolved code works in this world) | 0.85 |

**Interpretation, fixed now:**
- **P-1 and P-2 HIT:** paper 13's narrow-channel claim holds in two world families.
- **Either misses:** paper 13 restricts the claim to paper 6's world, and reports this batch.

## Manipulation check (designs/mancheck_b36.json)
- **Fields:** EVOLVED, K, F 32 and WORLD F32 per arm.
- **Differ pairs:** e4 vs k4, e8 vs k8, e4 vs e8, k4 vs k0.
- **Smoke:** all 15 jobs at 3 generations, PASSED (20 field checks, 0 identical pairs).
- The gate is repeated, strict, on the scored runs.
