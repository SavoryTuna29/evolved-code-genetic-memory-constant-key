# Batch 30: does the evolved code's win need lineage-matched content? Shuffled-message control. PRE-REGISTRATION
(written from 08:47:06 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b30_shuffled_code.sha256)

**Why.** Batch 25 (and batch 29, which is testing it) suggests that evolved codes beat paper 6's fixed code at
narrow channels. An evolved DECODER could raise reward without carrying information: it could just learn a good
population-average prior from any bits. The lead (12-03) set this control as a condition for paper 13.

**G25.** As batch 25. The shuffled-message (or "random-sender") control is a standard check in emergent-
communication work: a listener's gain must depend on the actual speaker's message (Lowe, Foerster, Boureau, Pineau & Dauphin 2019, "On the
pitfalls of measuring emergent communication", AAMAS, arXiv:1903.05168; verified by standard web search 2026-12-03:
reward gains alone can mislead, ablations and causal-influence measures are needed). No new literature claim.

## Model change: e1c_ratchet.py arms "e<k>s" (SHUFFLE 1)
- Each child decodes the bits ENCODED by a uniformly random adult of the previous generation, drawn from a separate
  stream (seed + 4242), instead of its tournament parent's bits.
- Everything else is as the arm "e<k>": encoder and decoder genes, mutation and inheritance.
- **Default arms are unchanged:** e8 and k8, _b25s00, 120 generations, old vs new file on PIT: log.csv and
  transfer.csv `cmp` identical.
- **Diagnostic:** e8s differs from e8.

## Runs
- **Arms:** e4, e4s, e8, e8s, e64, e64s and k0.
- 30 FRESH seeds (_b30s00.._b30s29), 400 generations, 3 blocks of 10 per arm, 21 jobs.
- **Host:** PIT only, pinned (e1c is host-class sensitive). Contrasts are paired by seed.

## Readouts (b30_score.py; definitions as batches 25 and 29)
- R_late: mean training reward over the last third of generations.
- TR_late: mean transfer reward over transfer rows in the last third.

## Predictions (paired bootstrap, B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | R_late(e8) − R_late(e8s) > 0 (the k 8 gain needs lineage-matched content) | 0.80 |
| **P-2 (primary)** | R_late(e4) − R_late(e4s) > 0 | 0.80 |
| P-3 | TR_late(e8) − TR_late(e8s) > 0 | 0.65 |
| P-4 | TR_late(e4) − TR_late(e4s) > 0 | 0.65 |

**Reported, not predicted:**
- e64 vs e64s;
- e<k>s vs k0 (does a decoder fed random bits still beat no culture?);
- every cell.

**Interpretation, fixed now:**
- **P-1 and P-2 HIT:** the evolved code's training gain carries lineage-specific information.
- **Either misses:** the gain at that k is (at least partly) a decoder prior, and paper 13 must say so.

## Manipulation check (designs/mancheck_b30.json)
- **Fields:** EVOLVED, K and SHUFFLE per arm.
- **Differ pairs:** e4 vs e4s, e8 vs e8s, e64 vs e64s.
- **Smoke:** all 21 jobs at 3 generations, before freezing.

## Smoke result (before freezing)
mancheck_b30.json on all 21 jobs at 3 generations: PASSED (21 field checks; 3 differ pairs, 0 identical).
