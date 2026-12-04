# Red-team review: paper 13, version 5 (batch 52)

Scope: only the material that changed in version 5 (version line, provenance box, the abstract's closing sentences, §4.4's new bullet, §4.8, §7's handicaps bullet, §9, README, `prereg/b52_*`, `repro/e1o_ratchet.py` against e1f, `b52_score.py`, `analysis/p13_v8.py`, and the M.* and O.* entries of `reproduce_numbers.py`).
No simulator was run. I worked on a scratch copy of `repro/` and `prereg/`. The helper scripts are `indep52.py` (an independent re-derivation from the raw `log.csv` files) and `labels.py` (label resolution).

## What I verified (no action needed)

- **Hashes.** Every batch 52 file matches `b52_grounded_bit.sha256`. Three files (`b52_score.py`, `designs/b52_grounded_bit.md`, `e1c_ratchet.py`) match only after LF normalisation, which `reproduce_numbers.py` allows and the README explains. All 21 configs record `code_crc32` 1418284113, the CRC of the shipped (CRLF) `e1o_ratchet.py`.
- **Runs.** 21 job directories, 10 tags each, 30 tags per arm, 400 or 2000 complete generations, and GROUND/FRAME/MODE/K as registered. The strict mancheck passes (M.mancheck: 5 pairs, 0 byte-identical).
- **Verdicts and OUTCOME, re-derived independently** from the logs with my own reader and my own bootstrap (B 20000, a different seed):

  | Check | Mine | Shipped |
  |---|---|---|
  | V-G | +0.131 [+0.103, +0.160], 28/30; SO0 0.828 | HIT |
  | V-K | −0.085 [−0.102, −0.068] | HIT |
  | P-1/P-2 | −0.137 [−0.160, −0.115], 0/30 | miss/miss |
  | P-3 | +0.0225 [+0.019, +0.026], 30/30 | HIT |
  | P-4 | −0.267 [−0.299, −0.235]; SOR 0.515 | miss |
  | P-5 | +0.016 [+0.013, +0.019], 28/30 | HIT |

  The OUTCOME rule gives "partial extension". The prereg rule was followed, and the label is stated first in §4.8 and in the abstract.
- **Scorer.** `b52_score.py` reproduces `runs/b52_score.json` exactly. `reproduce_numbers.py` regenerates `numbers.txt` line for line. In 40 `C.sha` lines the `"match"` field reads `lf` instead of `raw`, which depends on the checkout's line endings. No number differs, so the version 1–4 numbers are unchanged, as far as this repository can show. There is no version 4 snapshot of `numbers.txt` to diff against. A spot check of L.*, Q.* and C.jobs agrees with the paper.
- **Labels.** All 149 bracketed labels in `paper.md` resolve, including the 16 M.* and O.* labels. Every batch 52 number in §4.8, the abstract and `b52_RESULTS.md` is rounded correctly: P-4's CI to −0.298/−0.236, O.cost_growth to −0.130 [−0.147, −0.113], O.r_FG_minus_key.g400 to −0.006 [−0.018, +0.006], and O.so0_drop to 0.17/0.27.
- **The 400-generation key comparison** is handled correctly in §4.8: FG is level with its key twin at 400 and below it only at 2000. The RESULTS note carries a dated correction for this.
- **Pairing across run lengths.** The first 400 generations of every g2000 run are byte-identical to the g400 run (12000 of 12000 rows per arm). The 400-versus-2000 contrasts are therefore within-lineage over time, and the pairing is valid.
- **e1o against e1f.**
  - The encoder row 0 used for sending is exactly the unit vector on feature 0 (`E[par]` is always re-grounded).
  - Decoder column 0 is zeroed except D[0, 0] = LEVEL[0][0].
  - No random draws are added or removed (`ground()` only overwrites, and `so0`/`sor` use no randomness), so the streams are preserved.
  - The parser rejects G without F.
  - `so0` and `sor` are the sign accuracy of what the children receive (`sent = out` on frame arms) on feature 0 and on features 1..15. Exact zeros count 0.5. This matches §4.8.
- **Title.** No change is needed: batch 52 evolved no code at the bar, so "no code evolved in this decoder family when genes could not store the world" still holds.

---

## MAJOR

### M1. Abstract, closing sentences: the post hoc substance is not marked as post hoc, it borrows the reading of the outcome that did not occur, and it drops the load scope
- **Location:** paper.md:121–125. The same issue, in stronger form, is in `b52_RESULTS.md` line 48 ("points to 'hard to hold/extend' much more than 'hard to discover'").
- **Problem.**
  - After stating "partial extension" [M.OUTCOME], the abstract continues "But they cost more reward than they carry, erode the grounded bit, and do worse at 2000… So in this decoder family the obstacle is holding and extending a code, not only discovering one."
  - None of this is marked as post hoc, although §4.8 marks it correctly ("not registered; prefix O").
  - The concluding sentence is close to verbatim the prereg's reading for **"no extension"** ("the obstacle is EXTENDING/HOLDING a code under this mutation regime, not only discovering one"). That is the outcome that did *not* occur.
  - It also drops that reading's qualifier "under this mutation regime". Batch 52 ran only at the standard mutation SDs, which §4.6 and §4.7 show matter.
- **Interpretive gap.**
  - The "extending" half of the claim cannot be separated from discovery in this design. In a linear sign code over independent features, a grounded bit on feature 0 gives the free bits no scaffold for features 1..15. They face the same from-scratch discovery problem as in batches 39, 48 and 51, and found the same trace (SOR 0.52).
  - What batch 52 adds is the "holding" evidence: free bits degrade an existing convention (O.so0_drop, 27/30).
- **Evidence.** The prereg's "partial extension" reading is "Discovery is part of the obstacle; extending or holding a richer code is limited too." Compare the abstract wording against the prereg's "no extension" reading.
- **Fix (text only).** Something like:
  > "…the outcome is 'partial extension' [M.OUTCOME]: the free bits carry a trace of extra rule information. Post hoc (not registered): they also cost reward, erode the grounded bit, and do worse at 2000 generations than at 400. So, at the standard mutation load and in this decoder family, a guaranteed convention does not help others to be found, and free mutating bits fail to hold it: holding a code is an obstacle as well as discovering one."

  Apply the same tone to RESULTS line 48 (or add a correction note there).

### M2. The erosion mechanism is stated as fact but was not measured, and the scope hedge covers only the asserted path
- **Location:**
  - §4.4 (paper.md:432, "The free bits erode the grounded bit through the decoder");
  - §4.8 (paper.md:675–678, "The mechanism is architectural… The erosion runs through the free bits' decoder columns");
  - §7 (paper.md:752–754);
  - b52_RESULTS ("The free bits' decoder columns write noise onto feature 0 too");
  - the RESULTS title ("free bits drown it").
- **What the data show.** SO0 falls (0.83 → 0.65 → 0.56) and trust falls. Decoder weights are not logged: `dec_rule` is an aggregate ratio, and there is no per-column D. So the claim that the loss runs through D[0, 1..7] is not observed.
- **The direct path is real but unmeasured.** It is real in the code (D[:, 0, 1:] is unconstrained) and quantitatively plausible: neutral drift of 7 entries at SD 0.02 per generation can reach the 0.674 grounded magnitude within a few hundred generations, and SO0(FG) declines steadily from generation 30 (0.87) to 399 (0.63). But its size was not measured.
- **An alternative path is not excluded.** The grounded bit sends the sign of the *parent's estimate* of feature 0. In FG, parents learn from a noisier message with lower trust, so their estimate of feature 0 may itself be worse. The bit would then faithfully carry a worse belief. A decoder in which the free bits could not touch feature 0 would not remove this path. The hedge "a decoder in which free bits could not write onto the grounded feature might behave differently" therefore presupposes the mechanism.
- The paper's own provenance box says "Statements about mechanism are hypotheses."
- **Fix (text only).** Write "The erosion plausibly runs through…" or "is consistent with…". Add one clause naming the alternative: "or through parents' degraded estimates of feature 0, which the grounded bit faithfully passes on; decoder weights and parent estimates were not logged." In §4.4 and §7, use "erode the grounded bit" without "through the decoder", or with "plausibly".

---

## MINOR

### m1. "Mutation-free" and "decoder columns held at 0 for ever" are not literally true of the decoder the child uses
- **Location:**
  - prereg G/G1;
  - e1o docstring;
  - §4.8 (paper.md:626, 631);
  - abstract (paper.md:121);
  - version line (paper.md:31);
  - §7 and §9.
- **Problem.** At line 105, `Dn = D[par] + N(0, 0.02)`, and the child decodes with `Dn` at line 113. `ground()` is re-applied to `Dn` only afterwards, at line 154. So at every birth:
  - the grounded decoder column carries one generation's N(0, 0.02) noise on all Z entries;
  - in G1 the "silenced" columns 1..7 deliver N(0, 0.02) weights, so the free bits reach the child as noise of about 0.05 SD per feature.

  This noise is non-heritable and does not accumulate: about 3% of the 0.674 grounded magnitude, with no detectable effect on SO0 and none on SOR(G1) = 0.500. The encoder row is exact.
- **Effect.** No verdict changes. But the description is false at code level, and a reader who checks the code will find it.
- **Fix.**
  - Add a sentence to §4.8 and a dated note to b52_RESULTS: "The grounded genes never mutate heritably; as in e1f, each child decodes with its inherited decoder plus one generation's mutation draw (SD 0.02), so the grounded column and, in G1, the silenced columns carry that fresh noise at decoding."
  - Optionally write "heritably mutation-free" in the abstract and version line.

### m2. "A reliable foothold… one bit that carries one rule feature" overstates what the bit carries
- **Location:** abstract paper.md:121; RESULTS line 48 ("a reliable, mutation-free foothold"); §4.8:679.
- **Problem.** The bit carries the sign of the parent's *estimate*. §4.8:628 says this correctly. Per-seed SO0(G1) at 400 is bimodal: 26 seeds lie between 0.61 and 1.00, while seeds 02, 14, 26 and 11 have 0.01, 0.23, 0.40 and 0.48. Lineages can lock in a wrong-signed belief, which the bit then passes on faithfully. The mean of 0.828 passes V-G, but the CI is wide, [0.73, 0.91].
- **Fix.** In the abstract, use "one heritably fixed bit that passes on the parent's estimate of one rule feature (decoded accuracy 0.83 when alone)". Drop "reliable", or qualify it.

### m3. The trust bullet: the collapse at 400 generations is not specific to the free bits, and RESULTS misstates the grounded-only arm
- **Location:** §4.8:670–671; b52_RESULTS line 43–44 ("The grounded-only arm keeps trust near its starting level").
- **Evidence.**
  - The founder value is LT0 = ln 10 ≈ 2.30 (e1b:44), and G1 ends at +0.14. G1's trust also fell by about 2.2, so it did not stay "near its starting level" (k0 stays at 2.18).
  - At 400 generations, lt(FG) − lt(key) = +0.05 [−0.07, +0.18], 17/30: the key twin, which carries no information, collapses just as far.
  - Only at 2000 is FG's trust below the key's: −0.66 [−0.84, −0.49].
- **Fix.**
  - In RESULTS, add a correction note: "the grounded-only arm's trust also falls (2.30 → 0.14) but stays well above the free-bit and key arms."
  - In §4.8, add "(key twin −1.49 at 400, −1.69 at 2000; founder value 2.30)" and say that the extra collapse attributable to the free bits appears at 2000.

### m4. "Below no channel" is mostly the frame channel's general cost
- **Location:** §4.8:664; RESULTS line 40.
- **Evidence.** The key twin is also −0.085 below k0 (M.tests.V-K). G1 is the only arm above k0 (+0.046 [M.reported.R_FG1_minus_k0_g400]).
- **Problem and fix.**
  - "Below no channel (−0.091)" reads as a free-bit-specific harm. Add "(as is the key twin, −0.085)". The informative contrast is the one the next line already gives: level with the key at 400.
  - Cite the registered label M.reported.R_FG_minus_k0_g400 rather than its duplicate O.r_FG_minus_k0, or drop the O duplicate.

### m5. §7's first bullet is stale
- **Location:** paper.md:735–736: "…k ≤ 16, and 400 generations."
- **Problem and fix.** Batch 52 ran 2000 generations. Write "400 generations (2000 in batch 52's grounded setup)".
- The §4.4 "what this does not show" list (paper.md:435) still names "a longer run". That is acceptable in general, but make it precise: "a run longer than 2000 generations, or a longer run at low load or from scratch".

### m6. The scope of "longer runs untested" no longer holding
- **Location:** version line paper.md:32 ("answers… for its setup"); §4.8:674.
- **Problem.** The claim is justified for the grounded setup at standard load: it was tested, and FG's R fell by −0.130 [−0.146, −0.112] (1/30) while G1 (+0.0005) and the key (−0.004) stayed flat. But the pure from-scratch frame arms of batches 39, 48 and 51 have still never been run beyond 400 generations, at any load. §4.8's Load bullet covers only low load.
- **Fix.** Write "for the grounded setup at the standard mutation load; the from-scratch arms of batches 39, 48 and 51 were not run beyond 400 generations".

### m7. The version line is incomplete
- **Location:** paper.md:31–36.
- **Missing:**
  - the dated correction note in `prereg/b52_RESULTS.md` (RESULTS was edited after scoring);
  - the new files and entries: `repro/e1o_ratchet.py`, `b52_score.py`, `analysis/p13_v8.py`, the M/O/C.sha/C.jobs entries in `reproduce_numbers.py`, and the regenerated `numbers.txt`;
  - the README's prereg list.
- "§4.4's discovery bullet" is a new sub-bullet, not a changed one. Say so.
- `reviews/redteam_v5_*` is listed but does not exist yet. That is fine if it is added before the snapshot.
- Once m1 and m6 are fixed, also qualify "mutation-free" and "for its setup" here.

### m8. "Cost more reward than they carry" compares different units
- **Location:** abstract paper.md:123; §4.8:663.
- **Problem and fix.** What the bits "carry" is measured as sign accuracy (+0.023), and the cost as reward (−0.137). Write "they add a trace of rule information (+0.02 in sign accuracy) but cost reward (−0.14 at 400, −0.27 at 2000)". At 400 generations they cancel the grounded bit's entire benefit: FG is level with the key, while G1 is +0.131 above it. That is a concrete way to say it.

---

## NIT

- **n1.** The b52_RESULTS title puts the substance before the registered label ("a grounded bit is not built on; free bits drown it. OUTCOME 'partial extension'"). Lead with the OUTCOME, and avoid "drown" (a mechanism word; see M2).
- **n2.** The prereg says "the scorer prints OUTCOME only". The frozen scorer prints only "written" and puts OUTCOME in the JSON. This is harmless, but should be noted as a description mismatch in RESULTS.
- **n3.** RESULTS says "Hashes OK (9 files)". The hash file has 10 lines: the appended `prereg/b52_grounded_bit.md` line is the repository copy. Three files match only after LF normalisation. Say so in one line.
- **n4.** §4.8:625 says "identical to e1f without them". This rests on a pre-freeze identity check that is not shipped. The diff supports it: no stream changes, and the extra columns are appended. Say "checked before freezing".
- **n5.** §4.8:664's "0.137" carries no label. Add [M.tests.P-2].
- **n6.** The `"match"` field in `numbers.txt` (`raw` against `lf`) depends on the checkout. Consider printing only `matches_registered` so a fresh checkout regenerates the file byte for byte.
- **n7.** The README lists `paper.pdf`, which is not in the repository. This predates version 5.
- **n8.** O.so0_drop is 27/30. The 3 negative seeds are G1's wrong-locked lineages (for example seed 02: G1 0.01, FG 0.29), where noise from the free bits pulls SO0 toward 0.5. A half-sentence would pre-empt a reader's question.

---

## Verdict

**No re-run and no number change is needed.**
- Batch 52's gates, verdicts and OUTCOME re-derive independently.
- The prereg rule was followed.
- Every M.* and O.* label resolves and is rounded correctly.
- The version 1–4 numbers regenerate unchanged.
- The 400-generation key comparison is stated correctly.

**Two items are MATERIAL, both text-only:**
- **M1:** the abstract's unmarked post hoc conclusion, which borrows the "no extension" reading and drops the load scope.
- **M2:** the decoder-column erosion mechanism, asserted as fact, with a hedge that presupposes it.

The minor items m1 (the "mutation-free" and "held at 0" description against the code), m3 (the trust bullet, plus a false statement in RESULTS), m5/m6 (stale or under-scoped "400 generations" and "longer runs" statements) and m7 (version-line completeness) should be fixed in the same pass.

**Version 5 is not ready to snapshot until M1 and M2 are fixed.** After those edits and the minor fixes, it is ready. None of them needs a new run.
