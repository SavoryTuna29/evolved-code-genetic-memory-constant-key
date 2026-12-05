# Batch 54: does a code evolve from scratch at low mutation load given 2000 generations? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b54_long_low_load.sha256; PIT clock, 2026-12-04. Part of queue
Q-ALIFE, run and scored by qalife_chain.py with no LLM in the loop.)

**Why.** Paper 13 v5 §7: lowering decoder mutation alone (batch 48) or encoder and decoder mutation together (batch
51) yields no code within 400 generations; lower mutation also slows the search, and longer runs from scratch are
untested. This batch runs batch 48's and batch 51's from-scratch frame arms for 2000 generations.

## G25
As batches 48 and 51 (paper 13 §8). No new literature claim.

## Simulator: e1n_ratchet.py (batch 51, frozen; unchanged)

## Design
- **Arms:** e8F (bits) and e8Fc (constant-key twin), k 8, frame F, static world, unseeded founders; plus k0.
- **Load levels (encoder SD, decoder SD):** L1 = (0.05, 0.02) anchor (batch 39); D05 = (0.05, 0.005) (batch 48's
  middle level); L2 = (0.025, 0.005) and L3 = (0.01, 0.002) (batch 51). Low levels: D05, L2, L3.
- **Run length:** 2000 generations. **Seeds:** fresh _b54s00..29, paired; 27 jobs (runs/b54_queue_nucbox.json).
- **Host:** nucbox only (amd-1). Not comparable row-for-row with msi batches; every scored contrast is within batch.
- **Windows (by generation number, the same runs):** late 1334–1999 (scored); early 266–399 (the 400-generation
  readout of batches 48/51). Columns R, sign_ok (SO), lt. Paired bootstrap over tags, B 10000, seed 12345.

## Predictions (b54_score.py, qalife_common.py)
A(lvl, w) = R(e8F) − R(e8Fc); CODE(lvl) = A(late) CI lower > 0 AND SO(e8F, late) ≥ 0.60 with CI lower > 0.55
(batch 41's bar). Holm: over the valid low levels, one-sided bootstrap p (share of resampled means ≤ 0), family α
0.025, mean > 0.

| ID | Prediction | Prior |
|---|---|---|
| VAL (validity, per level) | R(e8Fc) − R(k0) (late) CI upper < 0.25; an invalid level is excluded | 0.95 each |
| **P-1 (primary)** | A code evolves from scratch by 2000 generations at ≥ 1 low level (Holm on A(late) + SO condition) | 0.15 |
| P-2 (anchor) | CODE(L1) misses | 0.90 |
| **P-3 (primary)** | The bits gain grows with the longer run: Holm on A(late) − A(early), ≥ 1 low level | 0.45 |
| P-4 | The bits beat the key at 2000 generations: Holm on A(late), ≥ 1 low level | 0.60 |

## OUTCOME and readings (fixed now; the scorer writes OUTCOME to JSON and prints only "written")
- **"invalid"** (no low level valid): no reading.
- **"code from scratch in a longer run"** (P-1 HIT): with 2000 generations at low load a code evolves from scratch
  under the frame; paper 13's "no code from scratch" is a 400-generation limit.
- **"the gain grows, no code"** (P-1 miss, P-3 HIT): the bits gain grows with time but does not reach a code by 2000
  generations.
- **"no code and no growth by 2000 generations"** (otherwise): five times the run length neither yields a code nor
  detectably grows the bits gain at any low level.
- Scope: this simulator family, frame F, k 8, 30 paired seeds, one host class.

## Manipulation check (designs/mancheck_b54.json; strict, before scoring)
- Fields per cell: K, FRAME, REDRAW, MODE, SD_E, SD_D (52 fields); all 36 same-length cell pairs must differ.

## Smoke (on nucbox through the pool; unscored tags _smk54s00..29; 12 generations; all 27 job specs)
Done 12-04 before freezing, at commit 1ebc6bc: pool ACCOUNT 27/27 completed on nucbox, 0 failed, 0 missing. mancheck PASSED
(52 fields, 36 pairs, 0 byte-identical). The scorer ran end to end on the smoke runs (--tagfmt _smk54s{:02d}, output to a scratch
file) and wrote its JSON; no verdict, OUTCOME or value was read. qalife_results.py formatted that JSON (scratch copy).

## Automation and deviations policy
As batch 53 (qalife_chain.py; INVALID on any failed gate; account-2 drafts; nothing published before the lead's read).
