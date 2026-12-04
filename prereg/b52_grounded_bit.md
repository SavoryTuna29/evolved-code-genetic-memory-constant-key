# Batch 52: does evolution build a richer code on top of a grounded bit? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b52_grounded_bit.sha256; PIT clock, 2026-12-04)

**Why.** Paper 13 (v4) found that no code evolves from scratch under the shared frame, even at low mutation load
(batches 48, 51). A seeded full code pays but erodes (batch 47). The user approved one more test (via the lead,
12-04). Give the code a grounded foothold — one bit that reliably carries one world feature from the start — and
ask whether evolution builds on it, using the other bits to carry more of the world. If the code grows, a first
convention is hard to DISCOVER; if it stays at one bit's worth, a code is hard to EXTEND or HOLD.

## G25
As paper 13 §8 and batch 48 (evolved signalling; seeded vs discovered conventions; Skyrms 2010 on the evolution of
signalling systems from partial ones). Within our reading: no test of code growth from a grounded, mutation-free bit
with a grounded-only ceiling and a constant-key twin. No new literature claim.

## Simulator: e1o_ratchet.py = e1f_ratchet.py (batch 39, frozen) + flags G, G1
- **G (grounded bit):** bit 0 is fixed from the start and never mutates. Encoder row 0 is the unit vector on rule
  feature 0; decoder column 0 has a single entry D[0, 0] = 0.674 (the fixed code's sign-only magnitude). Through the
  frame it delivers the sign of the parent's estimate of rule feature 0. Bits 1..7 are free (founders N(0, 1) encoder,
  zero decoder, mutation SD 0.05 / 0.02, as e1f).
- **G1 (grounded bit only):** as G, but decoder columns 1..7 are held at 0 for ever, so only bit 0 reaches the child:
  the ceiling the free bits must beat.
- Random draws are made exactly as in e1f (overwritten values discarded). Extra log columns: so0 (decoded sign
  accuracy on rule feature 0) and sor (over rule features 1..15; an exactly-zero decoded mean counts 0.5).
- **Identity check (PIT, before freezing):** without G/G1, e1o equals e1f in every e1f log column and in
  transfer.csv (arms e8F, e8Fc, k0; tag _x0; 30 generations).

## Design
- **Arms (k 8, shared frame F, static world, batch 39's mutation SDs):** e8FG (grounded bit + 7 free bits), e8FGc
  (constant-key twin), e8FG1 (grounded bit only), plus k0 (no channel).
- **Run lengths:** 400 generations (all arms) and 2000 generations (e8FG, e8FGc, e8FG1) — the "longer run" the
  paper names as untested. Readouts over the last third of each run.
- **Seeds:** fresh _b52s00..29, paired. msi only (intel-1, as batches 39–51).
- **Jobs:** 21 (runs/b52_queue_msi.json).
- **Readouts (b52_score.py):** R; SO0; SOR. Paired bootstrap, B 10000, seed 12345.
- **CODE-on-top bar (relative to the grounded-bit-only arm):** ONTOP = R(e8FG) − R(e8FG1) CI lower > 0 AND SOR(e8FG)
  ≥ 0.60 with CI lower > 0.55 (batch 41's 0.60 bar, applied to the 15 non-grounded features).

## Dev check (PIT; unscored tags _gv0, _gv1; 60 generations; seen before the priors were written)
e8FG R 0.417, SO0 0.956, SOR 0.502; e8FGc R 0.337; e8FG1 R 0.561, SO0 0.998; k0 R 0.476. (Early generations only.)

## Predictions
| ID | Prediction | Prior |
|---|---|---|
| V-G (validity) | The grounded bit works and pays: R(e8FG1) − R(e8FGc) CI lower > 0 AND SO0(e8FG1) ≥ 0.75, 400 gens | 0.95 |
| V-K (validity) | The frame blocks the genetic prior: R(e8FGc) − R(k0) CI upper < 0.25, 400 gens | 0.95 |
| **P-1 (primary)** | Code builds on the grounded bit within 400 generations: ONTOP(400) | 0.10 |
| P-2 | The free bits add reward: R(e8FG) − R(e8FG1) CI lower > 0, 400 gens | 0.20 |
| P-3 | The free bits add rule information: SOR(e8FG) − SOR(e8FG1) CI lower > 0, 400 gens | 0.35 |
| **P-4 (primary)** | Code builds on the grounded bit within 2000 generations: ONTOP(2000) | 0.15 |
| P-5 | The free bits add rule information by 2000 generations: SOR(e8FG) − SOR(e8FG1) CI lower > 0 | 0.40 |

- **Reported:** SOR(e8FG) at 2000 − 400 (paired by tag); R of e8FG and e8FG1 against k0; R(e8FG) − R(e8FG1) at
  2000; the trust gene lt.

## OUTCOME and readings (fixed now; the scorer prints OUTCOME only)
- **"invalid"** (V-G misses): the grounded bit did not work; no reading.
- **"code builds on a grounded bit"** (P-1 or P-4 HIT): with a foothold, evolution extends the code to carry more of
  the world and it pays beyond the foothold. The obstacle in paper 13 is DISCOVERY of a first convention.
- **"partial extension"** (P-1 and P-4 miss; any of P-2, P-3, P-5 HIT): the free bits add something (reward or rule
  information) beyond the grounded bit, but not enough to clear the bar. Discovery is part of the obstacle; extending
  or holding a richer code is limited too.
- **"no extension"** (otherwise): even with a reliable foothold, the free bits add nothing detectable. The code stays at
  one bit's worth: the obstacle is EXTENDING/HOLDING a code under this mutation regime, not only discovering one.

## Manipulation check (designs/mancheck_b52.json; strict, before scoring)
- Fields per cell: GROUND, FRAME, MODE, K, REDRAW (31 fields).
- Pairs that must differ (0 byte-identical): e8FG vs e8FGc; e8FG vs e8FG1; e8FG1 vs e8FGc (400 gens); e8FG vs e8FG1
  (2000 gens); e8FGc vs k0.

## Smoke (PIT; unscored tags _smk52_0..9; 12 generations; all 21 job specs)
mancheck PASSED (31 fields, 5 pairs, 0 identical); the scorer ran end to end on a copy with the smoke tags. No
verdict, OUTCOME or value was read.

## Deviations policy
Any deviation is recorded in b52_RESULTS.md, including the run commits.
