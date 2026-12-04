# Batch 48: does a code evolve from scratch under the frame once decoder mutation load is low? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b48_decoder_sd.sha256; PIT clock, 2026-12-04)

**Why.** Paper 13 v2 (published 2026-12-03, c8fd87e) reads its negative as "plausibly a maintenance/load problem in
this architecture, not an absence of value". The reason: a seeded code pays at first but erodes under mutation
load, and with decoder mutation off it decays less and still beats the key (batch 47). That reading is about
maintenance. This batch tests it as a claim about evolution from scratch. The lead (12-04) called it the decisive
test for paper 13's load reading and asked for:
- paper 13 v3 readings fixed before the runs;
- a validity check that the frame still blocks the genetic prior at every decoder SD;
- a monotonicity prediction.

## G25
As paper 13 §8 (evolved signalling with heritable senders and receivers; mutation-selection balance as the classic
reason adaptive structure is or is not maintained). Within our reading: no sweep of decoder mutation rate with a
constant-key control for an evolved code. No new literature claim.

## Simulator: e1l_ratchet.py = e1f_ratchet.py (batch 39, frozen) + --sd-d
- --sd-d is the decoder mutation SD per birth. Its default is 0.02, e1c's SD_D.
- **Identity check (PIT, before freezing):** at the default, e1l's log.csv and transfer.csv are cmp-identical to
  e1f's (arms e8F and e8Fc, tag _x0, 30 generations).

## Design
- **Arms (static world, shared frame F, k 8, unseeded founders as batch 39):** e8F (bits) and e8Fc (constant key) at
  decoder SD 0.02, 0.01, 0.005 and 0.002, plus k0 (no culture).
  - Encoder mutation SD stays 0.05 and the trust-gene SD stays as before.
  - The lower SDs both reduce load and slow the search, so this is a test of the net effect within 400
    generations.
- **Seeds:** fresh _b48s00..29, paired. msi only (intel-1, as batches 39–47). 400 generations.
- **Jobs:** 8 cells + k0 = 9 × 3 = 27 (runs/b48_queue_msi.json).
- **Readouts (b48_score.py):** over generations 266–399.
  - R: training reward.
  - SO: decoded rule-sign accuracy over all 16 features, read on what the children receive, as batches 39 and 41.
- **Bootstrap:** paired over tags, B 10000, seed 12345.
- **Definitions:**
  - A_bits(SD) = R(e8F) − R(e8Fc);
  - CODE(SD) = A_bits CI lower > 0 AND SO(e8F) ≥ 0.60 with CI lower > 0.55 (batch 41's rule).

## Predictions
| ID | Prediction | Test | Prior |
|---|---|---|---|
| P-3 (validity, per SD) | The frame still blocks the genetic prior | R(e8Fc) − R(k0) CI upper < 0.25 (batch 39 P-3). An SD where this misses is "invalid" and excluded from P-1 and P-2 | 0.95 each |
| **P-1 (primary)** | A code evolves from scratch at low decoder load | CODE at ≥ 1 of SD 0.01 / 0.005 / 0.002 (Holm over the valid SDs on the one-sided A_bits p, family α 0.025, plus the SO condition at that SD) | 0.20 |
| **P-2 (primary; monotonicity)** | Lower decoder load, larger bits gain | OLS slope of mean A_bits on log2(SD) over the valid SDs < 0, CI upper < 0 | 0.45 |
| P-4 (anchor) | No code at SD 0.02 (replicates batch 39) | CODE(0.02) misses | 0.90 |

- **Reported:** SO slope on log2(SD); e8F − k0 per SD; trust gene lt per arm.

## OUTCOME and paper 13 v3 readings (fixed now; the scorer prints OUTCOME only)
- **"code from scratch at low load"** (P-1 HIT): paper 13 v3 says a code does evolve from scratch under the frame
  once decoder mutation load is low enough. The negative of batches 39 and 41 was then a mutation-load threshold of
  this architecture, not a limit on discovery.
- **"load helps, no code"** (P-1 miss, P-2 HIT): paper 13 v3 says lower decoder load increases what the bits carry,
  but no code reaching the CODE bar evolves within 400 generations. Load is part of the obstacle, and discovery is
  limited too.
- **"load is not the lever"** (P-1 miss, P-2 miss): paper 13 v3 says lowering decoder load does not help a code
  evolve from scratch. The "maintenance/load" reading then explains only why a seeded code decays (batch 47), not why
  none evolves, and the v3 text weakens it accordingly.
- **"invalid"** (P-3 misses at every SD): no reading.

## Manipulation check (designs/mancheck_b48.json; strict, before scoring)
- **Fields:** SD_D, FRAME, MODE, K, REDRAW per cell (41 fields).
- **Pairs that must differ** (0 byte-identical):
  - e8F vs e8Fc at each SD;
  - e8F across adjacent SDs;
  - e8Fc at SD 0.02 vs k0.

## Smoke (PIT; unscored tags _smk48_0..9, 20 generations, all 27 job specs)
- mancheck PASSED: 41 fields, 8 pairs, 0 identical.
- The scorer ran end to end on a copy with the smoke tags. No verdict, OUTCOME or value was read.

## Deviations policy
Any deviation is recorded in b48_RESULTS.md, including the run commits.
