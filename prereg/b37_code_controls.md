# Batch 37: does the evolved code's advantage survive a changing world, and what do the bits carry? PRE-REGISTRATION
(written from 10:47:35 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b37_code_controls.sha256)

**Why.** Paper 13 red-team review 1, M1/M2: in the evolved arms the child inherits an 80 × k decoder from the same
parent that sends the bits, and the world (the rule w, the training map) is STATIC for all 400 generations. So the
decoder genes can memorise the world as a genetic prior, and the k bits may only act as a lineage key. The batch 30
shuffle also removed the sender's tournament selection. The lead (12-03) approved all three controls and set the
redrawn world as the registered primary. Paper 13 holds until this batch reports.

**G25.** As prereg/G25_paper13.md (Lowe et al. 2019: ablation and counterfactual message controls). No new
literature claim.

## Simulator: e1d_ratchet.py (new file; imports e1b and e1c unchanged; e1c's files are untouched while batch 36 runs)
- **R (redrawn world):** every 10 generations (g > 0, g % 10 = 0), w, the training map, the 3 transfer maps and the
  ceiling are redrawn, from a separate stream (seed + 5555).
- **c (constant key):** the child decodes an all-(+1) bit vector with its own inherited decoder. This is a pure
  genetic prior.
- **w (winner shuffle):** the child decodes the bits of ANOTHER child's tournament parent (a permutation of the
  parent list, stream seed + 4243). Sender quality is kept and the lineage match is broken.
- **s:** random-adult shuffle, as in batch 30.
- **Verified before freezing:** with none of R/c/w, and with s, e1d reproduces e1c_ratchet.py (e8, k8 and e8s on
  _b25s00, 60 generations, PIT): log.csv and transfer.csv are cmp-identical.
- **Smoke (12 generations, all jobs, scored tags; disclosed):** only the mancheck was read. No readout was inspected.
  Generation 12 is far before the readout window (generations 267–399).

## Arms (paper 6's world, F 16; 30 FRESH seeds _b37s00..29, the same tags in every arm; 400 generations; msi only, after batch 36)
| Arm | Description |
|---|---|
| e4, e8 | evolved code, static world |
| k4, k8, k0 | fixed code and no culture, static world |
| e4c, e8c | evolved decoder with a constant key (genetic prior only), static world |
| e8w | winner shuffle, static world |
| e8s | random-adult shuffle, static world |
| e4R, e8R | evolved code, world redrawn every 10 generations |
| k4R, k8R, k0R | fixed code and no culture, world redrawn every 10 generations |

## Readouts (b37_score.py; as batches 29 and 30)
R_late and TR_late, the last third of generations; paired by seed.

## Predictions (paired bootstrap, B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Prediction | Meaning | Prior |
|---|---|---|---|
| **P-1 (primary)** | R(e8R) − R(k8R) > 0 | the evolved code beats the fixed code when the world changes | 0.40 |
| **P-2 (primary)** | R(e4R) − R(k4R) > 0 | the same at k 4 | 0.45 |
| P-3 | TR(e8R) − TR(k8R) > 0 | the same on transfer | 0.35 |
| P-4 | R(e8) − R(e8c) > 0 | in the static world, the bits carry more than the genetic prior | 0.60 |
| P-5 | R(e8) − R(e8w) > 0 | the gain needs the lineage match, beyond sender quality | 0.70 |
| P-6 | R(e8R) − R(k0R) > 0 | an evolved code helps at all when the world changes | 0.55 |

- **Reported, not predicted:** e8 − k8 (static); e4 − e4c; e8c − k0; e8w − e8s; e8 − e8R; k8 − k8R; and all cells.

**Interpretation, fixed now:**
- **P-1 and P-2 HIT:** the narrow-channel advantage survives a changing world, so it is not only genetic memory.
  Paper 13 can make its claim with the static-world caveat.
- **P-1 or P-2 misses:** paper 13 reports the static-world advantage as genetic memory indexed by the bits, i.e.
  the weaker paper, or no paper (the lead's call).
- **P-4 miss:** the static-world gain is largely a genetic prior.

## Manipulation check (designs/mancheck_b37.json)
- **Fields:** EVOLVED, K, REDRAW and MODE per arm.
- **Differ pairs:** e8R vs k8R; e4R vs k4R; e8 vs e8c; e8 vs e8w; e8 vs e8R; e8w vs e8s; k0 vs k0R.
- **Smoke at 12 generations: PASSED** (56 field checks, 0 identical pairs). At 3 generations the R pairs were
  identical, as expected: the first redraw is at generation 10.
- The gate is repeated, strict, on the scored runs.
