# Batch 44 RESULTS: seeded code under the frame. OUTCOME "invalid" (the validity gate missed by 0.004); the registered verdicts are reported
(scored 20:08 PIT clock, 2026-12-03; prereg designs/b44_seeded_code.md, frozen eecf959 at 18:24:32)

**Gates.**
- Hashes OK (9 files).
- Strict mancheck PASSED: 70 fields, 8 pairs, 0 byte-identical.
- 30/30 jobs on msi, 0 failed.
- **Deviation (disclosed):** the jobs ran at 4 later descendant commits: 375d0d2f ×23, 7934a38a ×4, 440f6790 ×2,
  94e8bb4a ×1. `git diff` from eecf959 is empty at each for e1j, e1f, e1c, e1b, b44_score and mancheck.

## Verdicts (paired bootstrap over 30 tags, B 10000, seed 12345; late = generations 266–399, early = 1–20; SOK = sign accuracy over the 8 seeded features)
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-6 (validity) | SOK_early(e8FS) CI lower > 0.70 | 0.720 [0.696, 0.744] | **miss (by 0.004)** |
| **P-1 (primary)** | e8FS persists and pays (static) | SOK_late 0.545 [0.539, 0.552]; vs key +0.003 [−0.009, +0.016]; vs k0 −0.077 (0/30) | miss |
| P-2 | EARLY(e8FS, k0) | +0.092 [+0.069, +0.114], 27/30 | HIT |
| P-3 | no decoder mutation: e8FSm persists and pays | SOK_late 0.615 [0.602, 0.628]; vs key +0.089 (30/30); vs k0 +0.070 [+0.057, +0.082] (29/30) | HIT |
| P-4 | G 10: e8RFS persists and pays | SOK_late 0.533; vs key +0.003; vs k0R −0.117 | miss |
| P-5 | G 10, no decoder mutation: e8RFSm | SOK_late 0.590 [0.585, 0.596] (< 0.60); vs key +0.052; vs k0R +0.024 | miss (SOK bar) |

**OUTCOME (pre-registered rule): "invalid"**, because P-6 missed. Under the prereg, "the seeded code did not work at
the start, so no reading is made" of the OUTCOME.

**Cells (R late; SOK late; R early)**
| | e8FS | e8FSc | e8FSm | e8FSmc | k0 | e8RFS | e8RFSc | e8RFSm | e8RFSmc | k0R |
|---|---|---|---|---|---|---|---|---|---|---|
| R late | 0.660 | 0.657 | 0.806 | 0.717 | 0.737 | 0.646 | 0.643 | 0.787 | 0.735 | 0.763 |
| SOK late | 0.545 | 0.501 | 0.615 | 0.500 | – | 0.533 | 0.500 | 0.590 | 0.500 | – |
| R early | 0.828 | 0.448 | 0.885 | 0.459 | 0.737 | 0.800 | 0.463 | 0.849 | 0.476 | 0.769 |

## Notes (not readings of the OUTCOME)
1. **Why the gate missed (post hoc).** The gate's window (generations 1–20) already includes decay. Over
   generations 1–5, SOK(e8FS) is 0.768 [0.739, 0.798]. The seeded code did work at the start, but the registered
   gate is what decides, and it missed. This was a pre-registration design error (the gate window), and it is
   disclosed as such.
2. **The registered verdicts other than the OUTCOME stand as tested:**
   - P-2: the seeded code pays above no culture while intact.
   - P-1: with decoder mutation it decays to SOK 0.545 and falls below no culture.
   - P-3: without decoder mutation it persists (SOK 0.615) and pays against both the key and no culture.
   - P-4 and P-5: at G 10 the pattern is the same, but P-5 misses the 0.60 bar (0.590).
3. **How paper 13 v2 uses this is the lead's call.** The OUTCOME label is "invalid" by rule. The pattern of the
   registered verdicts (P-2 HIT, P-1 miss, P-3 HIT) is what "pays but decays, with decoder mutation load as the
   obstacle" would predict. But the prereg made that reading conditional on P-6, so it is not stated as a result
   here.
