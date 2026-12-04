# Batch 44: positive control for paper 13 — does a seeded working code persist and pay under the frame? PRE-REGISTRATION
(freeze time = the git commit that adds designs/b44_seeded_code.sha256; PIT clock, 2026-12-03)

**Why.** Paper 13 (published 2026-12-03) found that no message code evolved in its encoder/decoder family once
genes could not store the world: batch 39's shared random frame, and batch 41's per-feature trust and trust floor.
Red-team review 1b (M1) noted that no positive control had been run. So the negative cannot separate:
- "evolution did not find a code" (not found), from
- "no code in this family pays enough to be selected or kept" (not worth finding).

The lead (12-03) set this batch for paper 13 v2: a seeded sign-equivariant code under the frame, static and G 10,
plus a seeded arm with decoder mutation turned off. It asks whether the code persists or decays, and whether it
beats k0 and the key. The outcome readings below are fixed before any scored run.

## G25
As paper 13 §8. Seeding a working code is the standard positive control for emergent-communication negatives
(Lowe et al. 2019 recommend intervention and ablation controls). No new literature claim.

## Simulator: e1j_ratchet.py = e1f_ratchet.py (batch 39, frozen) + flags S and m
- **S (seeded):** founders carry a hand-built sign-equivariant code on rule features 0..7.
  - Encoder row j is the unit vector on feature j, so bit j = sign of the framed estimate of feature j.
  - Decoder entry D[j, j] = 0.674, the fixed code's decoded magnitude for a sign-only feature (e1b LEVEL[0][0]).
  - Every other entry is 0.
  - Through the frame, this delivers the sign of the parent's estimate of features 0..7.
  - The founders' random draws are still made and discarded, so every other stream is as in e1f.
- **m:** no decoder mutation. D is inherited unchanged; the mutation draws are still made and discarded. Encoder
  mutation (SD 0.05) and trust-gene mutation are unchanged.
- **New log column so_k (SOK):** decoded sign accuracy over features 0..7, the features the seeded code covers.
  Batch 39's sign_ok counts all 16 features, and an exactly-zero decoded mean counts as wrong. With m, features
  8..15 stay exactly 0, so sign_ok cannot exceed 0.5 by construction (red-team 1b m2). SOK avoids this.
- **Identity check (PIT, before freezing):** without S and m, e1j equals e1f in every e1f column of log.csv, and in
  transfer.csv (arms e8F and e8RF, tag _x0, 30 generations).

## Design
- **Seeds:** batch 37's tags _b37s00..29, paired by seed.
- **Run:** 400 generations, msi only (intel-1, as batches 37–41).
- **Arms (10 cells × 3 jobs of 10 tags = 30 jobs; runs/b44_queue_msi.json):**
  - static: e8FS, e8FSc (its key twin), e8FSm (no decoder mutation), e8FSmc, and k0 (no culture, re-run in e1j);
  - G 10: e8RFS, e8RFSc, e8RFSm, e8RFSmc and k0R.
- **Queued after batch 42** on msi, in a fresh pool (new script).

## Readouts and tests (b44_score.py; frozen with this file)
- **Readouts per tag:**
  - R_late, SOK_late and lt_late over generations 266–399;
  - R_early and SOK_early over generations 1–20.
- **Bootstrap:** paired over tags, B 10000, seed 12345.
- **Definitions:**
  - PERSIST(x) = SOK_late(x) mean ≥ 0.60 with CI lower > 0.55 (batch 41's CODE threshold, read on the covered
    features);
  - PAYS(x) = R_late(x) − R_late(key twin) CI lower > 0 AND R_late(x) − R_late(k0 or k0R) CI lower > 0;
  - EARLY(x) = R_early(x) − R_early(k0) CI lower > 0.

| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | e8FS persists and pays (static): PERSIST and PAYS | 0.25 |
| P-2 | e8FS is worth having while intact: EARLY(e8FS, k0) | 0.85 |
| P-3 | Without decoder mutation it is maintained and pays: PERSIST(e8FSm) and PAYS(e8FSm, e8FSmc, k0) | 0.45 |
| P-4 | At G 10: PERSIST(e8RFS) and PAYS(e8RFS, e8RFSc, k0R) | 0.20 |
| P-5 | At G 10 without decoder mutation: PERSIST(e8RFSm) and PAYS(e8RFSm, e8RFSmc, k0R) | 0.35 |
| P-6 (validity) | The seeded code works at the start: SOK_early(e8FS) CI lower > 0.70 | 0.95 |

## OUTCOME (e8FS, static) and paper 13 v2 readings, fixed now
The lead's two readings are kept. "Pays but decays" splits off the case they do not separate: worth having, but
not kept.
- **"invalid"** (P-6 misses): the seeded code did not work at the start, so no reading is made.
- **"persists and pays"** (P-1 HIT): a working code in this family is selected and maintained, and beats both the
  key and no culture. Paper 13's negative is then "**not found**": evolution did not discover a code that would
  pay.
- **"pays but decays"** (P-2 HIT, PERSIST fails): a working code is worth having while intact, but selection does
  not keep it against mutation in this architecture. Paper 13's negative is then "**not worth finding** under this
  mutation regime": a code would pay, but it is not maintainable.
  - P-3 (no decoder mutation) says whether decoder mutation load is the cause. If P-3 HITs, the obstacle is decoder
    mutation load. If P-3 misses, it is not decoder load alone.
- **"does not pay"** (P-2 misses and e8FS does not beat its key): "**not worth finding**", since even a working code
  does not pay in this family.
- **"indeterminate":** anything else; reported with the numbers.
- **G 10 (P-4, P-5):** reported under the same rules, as a changing-world check.

## Manipulation check (designs/mancheck_b44.json; strict, before scoring)
- **Fields per cell:** FRAME, SEEDED, NOMUT, MODE, REDRAW, K and REDRAW_G (70 fields).
- **Pairs that must differ** (0 byte-identical allowed):
  - each seeded arm vs its key twin;
  - S vs Sm, static and G 10;
  - static vs G 10;
  - k0 vs k0R.

## Smoke and disclosure
- **Dev smoke (PIT, before freezing).** Unscored tags _ps0, _ps1 at 400 generations, arms e8FS, e8FSc, e8FSm,
  e8FSmc, e8RFS, e8RFSm and k0.
  - SOK at generations 0–5 was 0.81 with the seeded code.
  - Late values: e8FS SOK 0.55 and R 0.55; e8FSm SOK 0.64 and R 0.71; k0 R 0.65.
  - So the seeded code looked worth having at first and decayed with mutation, and less so without decoder
    mutation. The priors and the "pays but decays" outcome were written after seeing this.
- **Queue smoke.** The full queue ran at 25 generations, on the scored tags _b37s (a mistake: red-team 2b n3 asked
  for unscored tags in smoke). Only mancheck output (PASSED: 70 fields, 8 pairs, 0 identical) and the scorer's key
  list were read. No verdict, OUTCOME or value from it was read.

## Deviations policy
Any deviation is recorded in b44_RESULTS.md. A failed mancheck stops scoring.
