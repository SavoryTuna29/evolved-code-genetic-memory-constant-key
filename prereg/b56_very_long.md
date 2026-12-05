# Batch 56: 10000 generations from scratch at low load. PRE-REGISTRATION
(freeze time = the git commit that adds designs/b56_very_long.sha256; PIT clock, 2026-12-04. Part of queue Q-ALIFE,
run and scored by qalife_chain.py with no LLM in the loop; it starts on msi after batch 53.)

**Why.** Batch 54 extends the from-scratch arms to 2000 generations. This batch asks the patience question once,
cheaply: at batch 51's L2 load (and the L1 anchor), does anything change by 10000 generations, 25 times paper 13's
run length? It is registered now, independent of batch 54's result.

## G25
As batches 48, 51 and 54. No new literature claim.

## Simulator: e1n_ratchet.py (batch 51, frozen; unchanged)

## Design
- **Arms:** e8F, e8Fc at L1 = (0.05, 0.02) and L2 = (0.025, 0.005); k0. k 8, frame F, static world, unseeded.
- **Run length:** 10000 generations. **Seeds:** fresh _b56s00..29, paired; 15 jobs (runs/b56_queue_msi.json).
  **Host:** msi only (intel-1).
- **Windows (by generation number, same runs):** late 6667–9999 (scored), mid 1334–1999, early 266–399. Columns R,
  sign_ok (SO), lt. Paired bootstrap over tags, B 10000, seed 12345. Scorer b56_score.py (uses b54_score.score).

## Predictions
A(lvl, w) = R(e8F) − R(e8Fc); CODE(lvl) = A(late) CI lower > 0 AND SO(e8F, late) ≥ 0.60 with CI lower > 0.55.

| ID | Prediction | Prior |
|---|---|---|
| VAL (validity, per level) | R(e8Fc) − R(k0) (late) CI upper < 0.25 | 0.95 each |
| **P-1 (primary)** | CODE(L2) by 10000 generations | 0.15 |
| P-2 (anchor) | CODE(L1) misses | 0.85 |
| P-3 | GROW(L2, early) = A(late) − A(early) CI lower > 0 | 0.50 |
| **P-4 (primary)** | The gain still grows after 2000 generations: GROW(L2, mid) = A(late) − A(mid) CI lower > 0 | 0.30 |

## OUTCOME and readings (fixed now; the scorer prints only "written")
- **"invalid"** (VAL(L2) misses): no reading.
- **"code from scratch by 10000 generations"** (P-1 HIT).
- **"the gain still grows after 2000 generations, no code"** (P-1 miss, P-4 HIT).
- **"the gain grows then stalls, no code"** (P-1, P-4 miss; P-3 HIT).
- **"no code and no growth by 10000 generations"** (otherwise).
- Scope: this simulator family, frame F, k 8, 30 paired seeds, one host class.

## Manipulation check (designs/mancheck_b56.json; strict, before scoring)
- Fields per cell: K, FRAME, REDRAW, MODE, SD_E, SD_D (28 fields); all 10 pairs must differ.

## Smoke (on msi through the pool; unscored tags _smk56s00..29; 12 generations; all 15 job specs)
Done 12-04 before freezing, at commit 1ebc6bc: pool ACCOUNT 15/15 completed on msi, 0 failed, 0 missing. mancheck PASSED
(28 fields, 10 pairs, 0 byte-identical). The scorer ran end to end on the smoke runs (--tagfmt _smk56s{:02d}, output to a scratch
file) and wrote its JSON; no verdict, OUTCOME or value was read.

## Automation and deviations policy
As batch 53.
