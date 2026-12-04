# Batch 39: does a real message code evolve once genetic memory is blocked by design? PRE-REGISTRATION
(written from 12:35:10 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b39_frame_block.sha256.
Frozen BEFORE any batch 38 result exists: batch 38 is still running on msi, and none of its runs has been read.)

**Why.** Batch 37 showed that the evolved code's gain was a genetic prior: a constant key did as well as the bits.
The lead (12-03) asked for candidate 3: block genetic memory by design, so that only the bits can carry the world.
This is paper 13's general half, with batch 38.

## G25
- As in designs/b38_rate_sweep.md (Rogers 1988; Boyd & Richerson; Feldman, Aoki & Kumm 1996).
- Our closest analogue to a shared random frame: in referential games, held-out or permuted object identities are
  used to stop memorisation (Lowe et al. 2019, already in prereg/G25_paper13.md).
- No precedent found for a per-transmission shared random frame as a control on genetic memory in an evolved code.
  This is novelty within our reading only.

## Simulator: e1f_ratchet.py (new; a copy of the frozen e1d with flag F; e1b and e1c unchanged)
- **Flag F (evolved arms only):** for every birth i, a fresh sign vector s_i in {-1,+1}^80 is drawn (stream
  seed + 6060).
  - Parent par[i] encodes sign(E · (s_i * z_par)).
  - Child i decodes u = D_i · bits and receives the prior s_i * u.
  - **Why this blocks genetic memory:** a sign-equivariant code (for example bit j = the sign of one feature,
    decoded back to that feature) still delivers z. A genetic prior that ignores the bits (a constant key, or a D
    that ignores its input) is multiplied by a fresh random sign per feature, so its mean over births is zero.
  - With the constant key (c), the arm is the pure genetic prior under the frame.
- **Option --redraw G** sets the redraw interval (default 10, as e1d).
- **Identity checks before freezing (PIT, tag _b37s00):**
  - Without F, e1f is cmp-identical to e1d for e8, e8R, e8c and k8R (25 generations, log.csv and transfer.csv).
  - e1f with --redraw 25 is identical to e1e (60 generations).
  - k8F is rejected.
- **sign_ok** in frame arms is read on what the children receive. It is logged, not scored.

## Design (30 seeds _b37s00..29, paired; 400 generations; msi only, after batch 38)
| World | New arms (36 jobs) | Reused comparators |
|---|---|---|
| Static | e8F, e8Fc, e16F, e16Fc | batch 37: e8, e8c, k8, k0 |
| G 10 | e8RF, e8RFc, e16RF, e16RFc | batch 37: e8R, k8R, k0R |
| G 50 | e8RF, e8RFc, e16RF, e16RFc | batch 38: e8R, e8Rc, k8R, k0R |

- k 16 is included because a sign-equivariant code for the 16 rule features needs at least 16 bits. With k 8 a code
  can carry at most half of the rule's signs.

## Predictions (b39_score.py; paired bootstrap B 10000, seed 12345; R_late = generations 267–399)
| ID | Prediction | Test | Prior |
|---|---|---|---|
| **P-1 (primary)** | A code evolves in a static world once genes can't memorise it. | R(e8F) − R(e8Fc) > 0, CI excludes 0 | 0.35 |
| **P-2 (primary)** | A code evolves in a changing world. | R(e8RF) − R(e8RFc) > 0 at G 10 or G 50; Holm over 2, one-sided, family α 0.025 | 0.25 |
| P-3 (validity) | The frame blocks the genetic prior. | R(e8Fc) − R(k0), upper CI < 0.25 (half of batch 37's e8c − k0 = +0.50) | 0.90 |
| P-4 | The same as P-1 at k 16. | R(e16F) − R(e16Fc) > 0 | 0.40 |
| P-5 | Without genetic memory, an evolved code beats the fixed code. | R(e8F) − R(k8) > 0 | 0.10 |

- **Reported, not predicted:**
  - static: e8F − e8 (the frame's cost), e8c − k0, e16F − e8F, e8F − k0;
  - G 10 and G 50: e8RF − k8R, e8RF − k0R, e8RF − e8R, e16RF − e16RFc;
  - G 50 only: e8RFc − e8Rc;
  - all cells.

**Interpretation, fixed now:**
- **P-3 miss:** the frame did not block the genetic prior, and P-1, P-2 and P-4 are not interpreted.
- **P-1, P-2 or P-4 HIT (with P-3 HIT):** a genuine evolved code arises in this model once memorisation is
  impossible. This is the general half's positive result.
- **All miss:** in this model, evolution does not find a message code within 400 generations even when it is the
  only route. Paper 13 then reports "evolved codes here are genetic memory, and nothing else evolves", with the
  fixed code as the only working culture.

## Manipulation check (designs/mancheck_b39.json)
- **Fields:** FRAME = 1, MODE, K, REDRAW, and REDRAW_G (G arms).
- **Differ pairs:** F vs Fc within each world; e8 vs e16; G 10 vs G 50; e8F vs batch 37's e8; e8RF vs e8R.
- **Smoke (1 seed, 60 generations, PIT, all 36 jobs plus the comparators): PASSED** (56 field checks, 12 pairs,
  0 identical).
- **Scorer smoke:** ran on the smoke data with TAGS set to one tag. It prints only "written", and the output file's
  verdicts and values were not read; only the keys and counts were (4 keys, 19 contrasts, 23 cells).
