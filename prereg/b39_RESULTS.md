# Batch 39 RESULTS: with genetic memory blocked, no message code evolves (k 8 or 16; static or changing world)
**Note (12-03, paper 13 red-team 2b):** readings 3 (trust-collapse cost) and 4 (unscoped "never becomes a code") are superseded by paper 13 draft 3 §§4.4 and 5: the negative is scoped to this decoder family, and the collapse is a response, not a cause; numbers unchanged. R_late = generations 266–399 (erratum: was 267–399).
(scored 15:50:47 PIT clock, 2026-12-03; prereg designs/b39_frame_block.md, frozen 3482329 at 12:35:10, before any batch 38 result)

**Gates.**
- Hashes OK.
- Strict mancheck PASSED: 56 fields, 12 pairs, 0 identical.
- 36/36 jobs on msi; 30 paired seeds; the reused comparators are batch 37 and batch 38 runs.
- Deviation (added 12-03 after paper 13 red-team review 1b): the jobs ran at later commits than the freeze commit (runner log). The freeze commit is an ancestor of every run commit, and `git diff` from it is empty for every simulator and scorer file this batch uses.

## Verdicts (paired bootstrap B 10000, seed 12345; R_late = generations 267–399)
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| P-1 (primary) | R e8F − e8Fc > 0 (static) | −0.016 [−0.026, −0.007], 5/30 | **miss (reversed)** |
| P-2 (primary) | R e8RF − e8RFc > 0 at G 10 or G 50 (Holm) | G 10: −0.004 [−0.008, +0.000], 9/30; G 50: −0.005 [−0.010, +0.000], 11/30 | **miss** |
| P-3 (validity) | e8Fc − k0, upper CI < 0.25 | −0.073 [−0.086, −0.061] | **HIT**: the frame removes the genetic prior (+0.503 without it) |
| P-4 | R e16F − e16Fc > 0 (static) | −0.051 [−0.062, −0.040], 3/30 | miss (reversed) |
| P-5 | R e8F − k8 > 0 (static) | −0.311 (erratum: was −0.312) [−0.329, −0.294], 0/30 | miss |

**Reported contrasts**
- **Static:**
  - e8F − e8 −0.552;
  - e8F − k0 −0.090 (0/30);
  - e16F − e8F −0.061 (0/30).
- **G 10:**
  - e8RF − k8R −0.254;
  - e8RF − k0R −0.120;
  - e8RF − e8R −0.006 (CI touches 0);
  - e16RF − e16RFc −0.018.
- **G 50:**
  - e8RF − k8R −0.295;
  - e8RF − k0R −0.116;
  - e8RF − e8R −0.080;
  - e8RFc − e8Rc −0.043;
  - e16RF − e16RFc −0.017.

**Cells (R_late)**
| World | e8F | e8Fc | e16F | e16Fc | Comparators |
|---|---|---|---|---|---|
| Static | 0.647 | 0.664 | 0.586 | 0.637 | e8 1.200, e8c 1.240, k8 0.959, k0 0.737 |
| G 10 | 0.644 | 0.648 | 0.587 | 0.606 | e8R 0.650, k8R 0.898, k0R 0.763 |
| G 50 | 0.610 | 0.614 | 0.556 | 0.573 | e8R 0.690, e8Rc 0.657, k8R 0.904, k0R 0.725 |

**Post hoc (not registered; static, last third, mean over seeds)**
| Arm | Trust gene lt | sign_ok |
|---|---|---|
| e8F | −1.58 | 0.519 |
| e8Fc | −1.71 | 0.500 (chance) |
| e16F | −2.15 | 0.513 |
| e8 (batch 37) | 2.79 | – |
| k8 (batch 37) | 2.42 | 0.796 |

## Reading
1. **The control worked (P-3).** Under the shared random frame, the inherited decoder's prior is worth nothing.
   The constant-key arm falls from +0.50 above no culture (batch 37) to −0.07 below it.
2. **No code evolves when it is the only route (P-1, P-2, P-4 miss; P-1 and P-4 reversed).**
   - The real bits do slightly WORSE than a constant key, at k 8 and k 16, in a static or a changing world.
   - The decoded sign accuracy is 0.52 with bits against 0.50 with the constant key: a trace of information,
     far below the fixed code's 0.80, and of no use.
   - More bits (k 16) do worse, not better.
3. **Every evolved arm is below no culture.**
   - The trust gene collapses (lt about −1.6 to −2.2), as in batch 38's fast-change arms.
   - The e1c decoder applies exp(lt) as the prior precision on every feature. A decoder whose output is noise is
     discounted by lowering lt, which leaves a prior weaker than no culture's default.
   - This is the same architectural cost seen in batch 38 (observation, untested).
4. **For paper 13's general half:** in this model an evolved encoder/decoder never becomes a code within 400
   generations: not with genetic memory available (batches 37 and 38: it becomes genetic memory instead), and not
   without it (this batch).
   - Culture pays only through a fixed, shared code (k8 beats k0 at every rate, batch 38).
   - An open question is whether the decoder architecture (one trust value for all features) prevents a code from
     being selected at all. That is the lead's candidate follow-up: per-feature precision, or trust clamped at 0.
