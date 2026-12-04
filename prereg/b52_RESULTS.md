# Batch 52 RESULTS: a grounded bit is not built on; free bits drown it. OUTCOME "partial extension" (a trace of extra information, a large reward cost)
**Corrections (2026-12-04, paper 13 v5 red-team pass); the registered OUTCOME is "partial extension", and the title's "free bits drown it" and the reading below are post hoc:** (1) the erosion route (free decoder columns writing onto feature 0) was not measured; parents' degraded estimates of feature 0 are an equally plausible route (decoder weights and parent estimates were not logged). (2) "mutation-free": the grounded genes never mutate heritably, but as in e1f each child decodes with its inherited decoder plus one generation's mutation draw (SD 0.02), so the grounded column and, in G1, the silenced columns carry that fresh, non-heritable noise at decoding. (3) The grounded-only arm's trust also falls (founder 2.30 → 0.14), though it stays well above the free-bit and key arms; at 400 generations the free-bit arm's trust is no lower than its key twin's (+0.05), the extra collapse appears at 2000 (−0.66). (4) "points to hard to hold/extend much more than hard to discover" overstates: extending cannot be separated from discovering in this design; the evidence is on holding, at the standard mutation load (paper 13 §4.8). (5) The scorer prints "written" and writes OUTCOME to JSON; the hash file has 10 lines (the last is the repository copy of the prereg), and three files match after LF normalisation. Numbers unchanged.
**Correction (2026-12-04, before paper 13 v5):** "below its own key twin" holds at 2000 generations only (R(FG) − R(key) −0.132), not at 400 generations, where the difference is −0.006 [−0.018, +0.006] (paper 13 §4.8, O labels). Numbers otherwise unchanged.
(scored 16:18 PIT clock, 2026-12-04; prereg designs/b52_grounded_bit.md, frozen 91fd1bd at 15:35:00)

**Gates.**
- Hashes OK (9 files).
- Strict mancheck PASSED: 31 fields, 5 pairs, 0 byte-identical.
- 21/21 jobs on msi, 0 failed, all at the freeze commit 91fd1bd1 (no deviation).

## Verdicts (fresh tags _b52s00..29; paired bootstrap, B 10000, seed 12345; last third of each run)
| ID | Prediction | Result [95% CI], seeds > 0 | Verdict |
|---|---|---|---|
| V-G (validity) | the grounded bit works and pays | R(G1) − R(key) +0.131 [+0.103, +0.159], 28/30; SO0(G1) 0.828 | HIT |
| V-K (validity) | the frame blocks the prior | R(key) − R(k0) −0.085 [−0.101, −0.068] | HIT |
| **P-1 (primary)** | ONTOP at 400 generations | R(FG) − R(G1) −0.137 [−0.160, −0.115], 0/30; SOR(FG) 0.523 | **miss** |
| P-2 | the free bits add reward (400) | −0.137 (reversed) | miss |
| P-3 | the free bits add rule information (400) | SOR(FG) − SOR(G1) +0.023 [+0.019, +0.026], 30/30 | HIT |
| **P-4 (primary)** | ONTOP at 2000 generations | R(FG) − R(G1) −0.267 [−0.298, −0.236], 0/30; SOR(FG) 0.515 | **miss** |
| P-5 | the free bits add rule information (2000) | +0.016 [+0.013, +0.019], 28/30 | HIT |

**OUTCOME (pre-registered rule): "partial extension".**

**Cells (R; SO0; SOR; lt)**
| | 400 generations | 2000 generations |
|---|---|---|
| e8FG (grounded + free) | 0.718; 0.653; 0.523; −1.44 | 0.589; 0.561; 0.515; −2.35 |
| e8FG1 (grounded only) | 0.855; 0.828; 0.500; +0.14 | 0.856; 0.833; 0.500; +0.13 |
| e8FGc (key) | 0.724; 0.500; 0.500; −1.49 | 0.720; 0.500; 0.500; −1.69 |
| k0 | 0.810 | – |

- **Reported:** SOR(FG) at 2000 − 400: −0.007 [−0.011, −0.003]. R(FG) − R(k0) at 400: −0.091. R(G1) − R(k0) at 400:
  +0.046.

## Reading (as fixed in the prereg)
- **"Partial extension":** the free bits add something beyond the grounded bit. Here that is a trace of rule
  information (SOR 0.523 against 0.500), not reward. It is not enough to clear the bar. Discovery is part of the
  obstacle, and extending or holding a richer code is limited too.

## At the right strength (not registered; the prereg rule governs the label)
- **The free bits cost far more than they carry.** With the free bits, reward falls well below the grounded-only arm,
  below its own key twin, and below no channel (−0.091). The cost grows with time (−0.137 at 400 → −0.267 at 2000).
- **They erode the foothold itself.** Accuracy on the grounded feature falls from 0.83 (grounded only) to 0.65 (400)
  and 0.56 (2000). The free bits' decoder columns write noise onto feature 0 too. The trust gene then collapses
  (lt −1.44 → −2.35), discounting the grounded signal along with the noise. The grounded-only arm keeps trust near its
  starting level.
- **A longer run makes it worse, not better.** SOR falls slightly from 400 to 2000 generations, and the reward cost
  doubles.
- **So the evidence points to "hard to hold/extend" much more than "hard to discover".** Even a reliable, mutation-free
  foothold is not built on. Free, mutating bits around it add noise that selection does not remove, and they degrade
  the foothold's value. This is consistent with paper 13's batch 47 (a seeded code erodes under mutation load). It
  shows that the obstacle persists when one convention is guaranteed.
