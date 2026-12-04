# Batch 47 RESULTS: a seeded working code pays while intact, decays under decoder mutation, and persists and pays without it. OUTCOME "pays but decays"
(scored 20:57 PIT clock, 2026-12-03; prereg designs/b47_seeded_code_rerun.md, frozen 8f76d9d at 20:09:23; reporting terms bb4b458)

**Gates.**
- Hashes OK (9 files).
- Strict mancheck PASSED: 70 fields, 8 pairs, 0 byte-identical.
- 30/30 jobs on msi, 0 failed.
- **Deviation (disclosed):** 1 job ran at the freeze commit 8f76d9dd and 29 at its descendant bb4b4581. That commit
  adds only designs/b47_reporting_terms.md; `git diff` is empty for e1j, e1f, e1c, e1b, b47_score and mancheck.

## Verdicts (fresh tags _b47s00..29; paired bootstrap, B 10000, seed 12345; late = generations 266–399; P-2's early = 1–20; P-6's gate = 1–5)
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-6 (validity) | SOK(e8FS), generations 1–5, CI lower > 0.70 | 0.797 [0.766, 0.828] | **HIT** |
| **P-1 (primary)** | e8FS persists and pays (static) | SOK_late 0.547 [0.541, 0.553]; vs key +0.000 [−0.010, +0.011]; vs k0 −0.090 (0/30) | miss |
| P-2 | EARLY(e8FS, k0) | +0.104 [+0.081, +0.126], 28/30 | HIT |
| P-3 | no decoder mutation: e8FSm persists and pays | SOK_late 0.624 [0.607, 0.640]; vs key +0.093 (30/30); vs k0 +0.066 [+0.051, +0.082] (29/30) | HIT |
| P-4 | G 10: e8RFS persists and pays | SOK_late 0.532; vs key +0.001; vs k0R −0.115 | miss |
| P-5 | G 10, no decoder mutation | SOK_late 0.595 [0.589, 0.601] (mean < 0.60); vs key +0.055; vs k0R +0.028 | miss (SOK bar) |

**OUTCOME (pre-registered rule): "pays but decays"** (P-6 HIT, P-2 HIT, PERSIST(e8FS) fails).

**Cells (R late; SOK late; R early 1–20)**
| | e8FS | e8FSc | e8FSm | e8FSmc | k0 | e8RFS | e8RFSc | e8RFSm | e8RFSmc | k0R |
|---|---|---|---|---|---|---|---|---|---|---|
| R late | 0.675 | 0.675 | 0.832 | 0.739 | 0.766 | 0.645 | 0.643 | 0.787 | 0.732 | 0.759 |
| SOK late | 0.547 | 0.500 | 0.624 | 0.500 | – | 0.532 | 0.501 | 0.595 | 0.500 | – |
| R early | 0.870 | 0.467 | 0.929 | 0.479 | 0.767 | 0.788 | 0.456 | 0.829 | 0.469 | 0.747 |

## Reading (as fixed in the b44/b47 prereg)
- **"Pays but decays":** a working sign-equivariant code in paper 13's family is worth having while intact. It is
  +0.104 above no culture early, while its constant-key twin is −0.30. But selection does not keep it against
  mutation: by the late window it decodes at 0.547 and falls below no culture.
- **Paper 13's negative is therefore "not worth finding under this mutation regime":** a code would pay, but it is
  not maintainable.
- **P-3 (HIT):** with decoder mutation turned off, the seeded code persists (0.624) and pays against both its key
  (+0.093) and no culture (+0.066). So the obstacle is decoder mutation load.
- At G 10 the same pattern holds, but P-5 misses the 0.60 bar (0.595).
- **Batch 44** (invalid by its gate) showed the same verdict pattern on the earlier seeds. It is reported in full in
  paper 13 v2. This batch's gate window (1–5) was chosen after batch 44's results (b47 prereg).
