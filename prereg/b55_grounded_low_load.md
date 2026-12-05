# Batch 55: a grounded bit at low mutation load. PRE-REGISTRATION
(freeze time = the git commit that adds designs/b55_grounded_low_load.sha256; PIT clock, 2026-12-04. Part of queue
Q-ALIFE, run and scored by qalife_chain.py with no LLM in the loop.)

**Why.** Batch 52's reading is scoped to the standard mutation load: free mutating bits erode a grounded bit and the
outcome is "partial extension". Batch 51 found that lowering total load raises what the bits carry. This batch runs
batch 52's design at batch 51's L2 load: does a code build on a grounded bit when mutation load is low, and does the
erosion persist?

## G25
As batch 52 (paper 13 §8). No new literature claim.

## Simulator: e1p_ratchet.py (see batch 53's prereg; frozen with this batch too), without S, --sd-e 0.025 --sd-d 0.005

## Design
- **Arms:** batch 52's: e8FG, e8FGc (constant-key twin), e8FG1 (grounded bit only) at 400 AND 2000 generations, all
  at L2 = (enc 0.025, dec 0.005); k0 at 400. k 8, frame F, static world.
- **Seeds:** fresh _b55s00..29, paired; 21 jobs (runs/b55_queue_laptop.json). **Host:** laptop only. Not comparable
  row-for-row with batch 52 (msi); every scored contrast is within batch.
- **Readout (b55_score.py):** batch 52's (last third by generation number; R, SO0, SOR, lt; paired bootstrap, B 10000,
  seed 12345).

## Predictions (batch 52's rules, plus P-6)
| ID | Prediction | Prior |
|---|---|---|
| V-G (validity) | R(e8FG1) − R(e8FGc) CI lower > 0 AND SO0(e8FG1) ≥ 0.75 (400) | 0.95 |
| V-K (reported validity) | R(e8FGc) − R(k0) CI upper < 0.25 (400) | 0.95 |
| **P-1 (primary)** | ONTOP(400): R(e8FG) − R(e8FG1) CI lower > 0 AND SOR(e8FG) ≥ 0.60 with CI lower > 0.55 | 0.10 |
| P-2 | R(e8FG) − R(e8FG1) CI lower > 0 (400) | 0.20 |
| P-3 | SOR(e8FG) − SOR(e8FG1) CI lower > 0 (400) | 0.40 |
| **P-4 (primary)** | ONTOP(2000) | 0.15 |
| P-5 | SOR(e8FG) − SOR(e8FG1) CI lower > 0 (2000) | 0.45 |
| P-6 | The erosion persists at low load: SO0(e8FG1) − SO0(e8FG) CI lower > 0 (400) | 0.75 |

- **Reported:** R(e8FG) − R(e8FG1) and SO0 erosion at 2000; R of e8FG and e8FG1 against k0.

## OUTCOME and readings (batch 52's, fixed now; the scorer prints only "written")
- **"invalid"** (V-G misses): no reading.
- **"code builds on a grounded bit"** (P-1 or P-4 HIT): at low load, evolution extends the code beyond the foothold.
- **"partial extension"** (P-1, P-4 miss; any of P-2, P-3, P-5 HIT): the free bits add something but do not clear the bar.
- **"no extension"** (otherwise).
- P-6 is a registered secondary test; it does not change the OUTCOME.

## Manipulation check (designs/mancheck_b55.json; strict, before scoring)
- Fields per cell: K, FRAME, REDRAW, MODE, SD_E, SD_D, GROUND, SHIELD (54 fields); all 9 same-length pairs differ.

## Smoke (on laptop through the pool; unscored tags _smk55s00..29; 12 generations; all 21 job specs)
Done 12-04 before freezing, at commit 1ebc6bc: pool ACCOUNT 21/21 completed on laptop, 0 failed, 0 missing. mancheck PASSED
(54 fields, 9 pairs, 0 byte-identical). The scorer ran end to end on the smoke runs (--tagfmt _smk55s{:02d}, output to a scratch
file) and wrote its JSON; no verdict, OUTCOME or value was read. qalife_results.py formatted that JSON (scratch copy).

## Automation and deviations policy
As batch 53.
