# Batch 47: batch 44 on fresh seeds with the validity gate window corrected. PRE-REGISTRATION
(freeze time = the git commit that adds designs/b47_seeded_code_rerun.sha256; PIT clock, 2026-12-03)

**Why.** Batch 44 (3eb08c6), the paper 13 v2 positive control, ended "invalid" by its own rule.
- Its validity gate P-6 required SOK_early(e8FS) CI lower > 0.70, with "early" = generations 1–20. It gave 0.720
  [0.696, 0.744] and missed by 0.004.
- The window was a design error: the seeded code is already decaying within generations 1–20 (generations 1–5:
  0.768 [0.739, 0.798], post hoc).
- Paper 13 v2's one open gap therefore remains. Follow-ups closing gaps in published papers are pre-approved by the
  lead (12-03).

**What changes, and the disclosure.**
- One thing changes: the gate is read over generations 1–5 (threshold unchanged: CI lower > 0.70).
- **This change was made after seeing batch 44's results.** To keep it a test and not a re-reading, every seed is
  fresh (_b47s00..29), and every other rule is batch 44's, verbatim:
  - predictions P-1..P-5 and their priors;
  - the outcome rules and readings (b44 prereg, "OUTCOME ... fixed now");
  - arms, hosts, readouts and the manipulation-check fields.
- Batch 44's own verdicts are not changed. Batch 47 is reported as its own batch, and paper 13 v2 reports both.
- **Priors after seeing batch 44** (kept as in b44): P-1 0.25, P-2 0.85, P-3 0.45, P-4 0.20, P-5 0.35, P-6 0.95. Batch
  44's results make P-3's HIT more likely than 0.45. The priors are left as they were to avoid tuning, and this is
  stated.

## Design (as batch 44)
- **Simulator:** e1j_ratchet.py (frozen in batch 44).
- **Arms:** e8FS, e8FSc, e8FSm, e8FSmc, k0, and their G 10 versions e8RFS, e8RFSc, e8RFSm, e8RFSmc, k0R.
- **Run:** 400 generations, msi only, 30 jobs (runs/b47_queue_msi.json).
- **Scorer:** b47_score.py = b44_score.py with the fresh tags, the b47 run names, and SOK_early for P-6 read over
  generations 1–5. R_early (P-2) is still generations 1–20, as batch 44.
- **OUTCOME (e8FS, static), as batch 44:**
  - "invalid" if P-6 misses;
  - "persists and pays" (paper 13's negative = "not found");
  - "pays but decays" (= "not worth finding under this mutation regime"; P-3 says whether decoder mutation load is
    the cause);
  - "does not pay" (= "not worth finding");
  - "indeterminate" otherwise.

## Manipulation check (designs/mancheck_b47.json; strict, before scoring)
As batch 44: 70 fields and 8 differ pairs, on the b47 run names.

## Smoke (PIT; unscored tags _smk47_0..9, 25 generations, all 30 job specs)
- mancheck PASSED.
- The scorer ran end to end on a copy with the smoke tags. No verdict or value was read.

## Deviations policy
Any deviation is recorded in b47_RESULTS.md, including the run commits.
