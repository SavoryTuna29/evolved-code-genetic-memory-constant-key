# Batch 51: does a code evolve from scratch under the frame once BOTH encoder and decoder mutation load are low? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b51_total_load.sha256; PIT clock, 2026-12-04)

**Why.** Batch 48 (paper 13 v3) lowered decoder mutation only, with encoder SD fixed at 0.05. It found "load helps,
no code": the bits beat the key a little, but decoded sign accuracy stayed at 0.52. The v3 red team noted that encoder
mutation drives about 70% of a seeded code's decay (batch 47), so batch 48 did not test low total load. The lead
(12-04, approved by the user) asked for this one batch, with paper 13 v4 readings fixed before running.

## G25
As batch 48 (paper 13 §8; mutation-selection balance). No new literature claim.

## Simulator: e1n_ratchet.py = e1l_ratchet.py (batch 48, frozen) + --sd-e
- --sd-e is the encoder mutation SD per birth. Its default is 0.05, e1c's SD_E.
- **Identity check (PIT, before freezing):** at the defaults, e1n's log.csv and transfer.csv are cmp-identical to
  e1l's (arms e8F, e8Fc and k0; tag _x0; 30 generations).

## Design
- **Arms:** batch 48's frame arms, unseeded: e8F (bits) and e8Fc (constant-key twin), k 8, static world. Plus k0.
- **Load levels (encoder SD, decoder SD):**
  - L1 = (0.05, 0.02), the anchor (batch 39's setting);
  - L2 = (0.025, 0.005);
  - L3 = (0.01, 0.002).
  - The lower levels both reduce load and slow the search, so this tests the net effect within 400 generations.
- **Seeds:** fresh _b51s00..29, paired. msi only (intel-1, as batches 39–48). 400 generations.
- **Jobs:** 6 cells + k0 = 7 × 3 = 21 (runs/b51_queue_msi.json).
- **Readouts (b51_score.py, as batch 48):** R and SO over generations 266–399. Paired bootstrap, B 10000, seed
  12345.
- **Definitions:**
  - A_bits = R(e8F) − R(e8Fc);
  - CODE = A_bits CI lower > 0 AND SO(e8F) ≥ 0.60 with CI lower > 0.55 (batches 41 and 48).

## Predictions
| ID | Prediction | Test | Prior |
|---|---|---|---|
| P-3 (validity, per level) | The frame still blocks the genetic prior | R(e8Fc) − R(k0) CI upper < 0.25; a level where it misses is "invalid" and excluded from P-1 and P-2 | 0.95 each |
| **P-1 (primary)** | A code evolves from scratch at low total load | CODE at ≥ 1 of L2, L3 (Holm over the valid low levels on the one-sided A_bits p, family α 0.025, plus the SO condition) | 0.20 |
| **P-2 (primary; monotonicity)** | Lower total load, larger bits gain | OLS slope of mean A_bits on log2(decoder SD) over the valid levels < 0, CI upper < 0 | 0.50 |
| P-4 (anchor) | No code at L1 | CODE(L1) misses | 0.90 |

- **Reported:** the SO slope; e8F − k0 per level; the trust gene lt.

## OUTCOME and paper 13 v4 readings (fixed now; the scorer prints OUTCOME only)
- **"code from scratch at low total load"** (P-1 HIT): paper 13 v4 says a code does evolve from scratch under the
  frame once BOTH encoder and decoder mutation load are low enough. The negative of batches 39, 41 and 48 was then a
  total-load threshold of this architecture: maintenance, not discovery.
- **"total load helps, no code"** (P-1 miss, P-2 HIT): paper 13 v4 says lowering total load increases what the bits
  carry, but no code reaching the CODE bar evolves within 400 generations. Load is part of the obstacle, and
  discovery is limited too, now with encoder load lowered as well.
- **"load is not the lever"** (P-1 miss, P-2 miss): paper 13 v4 says lowering total mutation load does not help a
  code evolve from scratch. Load explains why a seeded code decays (batch 47), but not why none evolves.
- **"invalid"** (P-3 misses at every level): no reading.

## Manipulation check (designs/mancheck_b51.json; strict, before scoring)
- **Fields:** SD_E, SD_D, FRAME, MODE, K, REDRAW per cell (37 fields).
- **Pairs that must differ** (0 byte-identical):
  - e8F vs e8Fc at each level;
  - e8F across L1/L2 and L2/L3;
  - e8Fc at L1 vs k0.

## Smoke (PIT; unscored tags _smk51_0..9, 20 generations, all 21 job specs)
- mancheck PASSED: 37 fields, 6 pairs, 0 identical.
- The scorer ran end to end on a copy with the smoke tags. No verdict, OUTCOME or value was read.

## Deviations policy
Any deviation is recorded in b51_RESULTS.md, including the run commits.
