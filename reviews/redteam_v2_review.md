# Red-team review: paper 13, version 2 (the positive control: batches 44 and 47)

Reviewer: independent red team. I reviewed only the material that changed in version 2: the title and README title,
the version line, the provenance box, the abstract's positive-control sentences, §4.4's positive-control bullet,
§4.5, §7's handicaps bullet, §9's e1j entry, `prereg/b44_*`, `prereg/b47_*`, `repro/e1j_ratchet.py`,
`b44_score.py`, `b47_score.py`, and the A.* and D.* entries of `repro/reproduce_numbers.py`.

## What I did (no simulator was run, in any form)

- **Reproduction.** I copied `repro/` and `prereg/` to `scratch/` and ran `reproduce_numbers.py` there. It exits 0
  and prints 802 lines. Every line matches the shipped `numbers.txt` except the `C.sha.*.match` field, which reads
  `lf` instead of `raw` because my checkout has CRLF line endings. Every hash matches its registered value, including
  the 9 files in each of `b44_seeded_code.sha256` and `b47_seeded_code_rerun.sha256`.
  - 802 = 604 (version 1's count, as stated in review 2b) + 90 A.* lines + 90 D.* lines + 18 new `C.sha` lines.
  - No version 1 line changed value. The `C.jobs` line only gained the b44 and b47 entries, 30 jobs each.
- **Independent re-derivation** (`helpers/rederive.py`; output in `helpers/rederive_out.txt`). I wrote my own reader
  over `runs/j2live/e1j_*_b44_*` and `e1j_*_b47_*` and used a different bootstrap (seed 2026, B 20000).
  - It checks that every tag has generations 0–399 and that the code CRC is the same across each arm's jobs.
  - It reads each arm's flags from config.json: FRAME, SEEDED, NOMUT, MODE, REDRAW and K are correct for all 10
    arms in both batches.
- **Trajectories** (`helpers/trajectory.py`; output in `helpers/trajectory_out.txt`): SOK by generation window, and
  the late-window slope, for the seeded arms.
- **Labels** (`helpers/label_check.py`). All 117 bracketed labels in `paper.md` resolve against the regenerated
  `numbers.json`. 36 of them are A.* or D.* labels. I checked every A/D value quoted in the text and its rounding
  by hand.
- **Code.** I diffed `e1j_ratchet.py` against `e1f_ratchet.py` and `b47_score.py` against `b44_score.py`.
  - I also checked e1j's identity claim on the arms where it can be checked. `e1j_k0_b44` and `e1j_k0R_b44` (tags
    `_b37s`) are cell-for-cell identical to batch 37's `e1d_k0_b37` and `e1d_k0R_b37` in every shared column:
    12,000 rows each, 0 differing cells.
- **Runner logs.**
  - Batch 44's jobs ran 19:19–20:07, after its freeze at 18:24:32.
  - Batch 47's jobs started 20:09:31, after its freeze at 20:09:23.
  - The reporting-terms commit bb4b4581 is first checked out at 20:11:04. The first b47 job finished at 20:11:15,
    so "recorded before any b47 result" holds, by 11 s.

## Task 1: re-derived verdicts (my reader and bootstrap give the same result as the shipped scorer everywhere)

| | b44 (tags _b37s, gate 1–20) | b47 (tags _b47s, gate 1–5) |
|---|---|---|
| P-6 gate, SOK(e8FS) | 0.720 [0.696, 0.743]: **miss** | 0.797 [0.766, 0.828]: **HIT** |
| P-1 e8FS | SOK 0.545 [0.539, 0.552]; vs key +0.003 [−0.010, +0.016]; vs k0 −0.077, 0/30: miss | SOK 0.547 [0.541, 0.553]; vs key +0.000 [−0.011, +0.011]; vs k0 −0.090, 0/30: miss |
| P-2 early vs k0 | +0.092 [+0.068, +0.114], 27/30: HIT | +0.104 [+0.081, +0.126], 28/30: HIT |
| P-3 e8FSm | SOK 0.615 [0.603, 0.628]; vs key +0.089 (30/30); vs k0 +0.070 [+0.057, +0.083] (29/30): HIT | SOK 0.624 [0.608, 0.640]; vs key +0.093 (30/30); vs k0 +0.066 [+0.051, +0.083] (29/30): HIT |
| P-4 e8RFS | SOK 0.533; vs key +0.003; vs k0R −0.117: miss | SOK 0.532; vs key +0.001; vs k0R −0.115: miss |
| P-5 e8RFSm | SOK 0.590 (mean < 0.60), pays: miss | SOK 0.595 [0.589, 0.601] (mean < 0.60), pays: miss |
| **OUTCOME** | **"invalid"** | **"pays but decays"** |

The CIs differ from the shipped ones only in the third decimal, as a different bootstrap seed should. No verdict
changes.

**A post hoc fact the paper should use:** batch 47 also passes the *original* 1–20 gate, at 0.750
[0.723, 0.776], CI lower > 0.70. So batch 47's OUTCOME does not depend on the window change. The paper does not say
this, and it is the strongest answer to "the gate was moved after seeing the data" (see m2).

---

## MAJOR

### M1. §7 (and, more softly, §4.5 and the abstract) over-attribute the decay to decoder mutation: the seeded code loses about 70% of its accuracy *without* decoder mutation
**Location:** §7, handicaps bullet: "The positive control (§4.5) shows that decoder mutation load alone is enough to
make a working code decay." Also §4.5: "Without decoder mutation it persists and pays (P-3), so decoder mutation
load is the obstacle." Also the abstract: "decays under decoder mutation … With decoder mutation turned off it
persists and pays."

**Problem.** Encoder mutation (SD 0.05, larger than the decoder's SD 0.02) stays on in every arm, and the m arm
decays a lot under it alone. SOK by generation window, from the shipped logs (`helpers/trajectory_out.txt`):

| b47 | gens 1–5 | 21–50 | 101–200 | 266–399 | drop |
|---|---|---|---|---|---|
| e8FS (both mutations) | 0.797 | 0.647 | 0.574 | 0.547 | 0.250 |
| e8FSm (encoder mutation only) | 0.803 | 0.684 | 0.637 | 0.624 | 0.179 (72% of e8FS's drop) |

Batch 44 shows the same: a drop of 0.223 with both mutations against 0.153 without decoder mutation (69%).

- **"Decoder mutation load alone is enough"** is not what was tested. No arm has decoder mutation on and encoder
  mutation off. Every arm has encoder mutation on, and the data show that most of the decay happens without
  decoder mutation.
- **What P-3 does show** is narrower: turning decoder mutation off is *sufficient* to keep SOK above the 0.60 bar
  and the code above no culture and its key. With encoder mutation on, decoder mutation is what tips the code from
  "decayed but paying" to "below no culture".
- **"Persists" is the registered word,** but here it means "decays from 0.80 to 0.62 and stays above 0.60". Read
  plainly, as in the abstract, it suggests the code was held near its starting accuracy.
- **What m does.** With m, D is the founders' diagonal for ever, identical in every agent. The P-3 arm is in effect
  a fixed, non-heritable decoder with an evolving encoder. That is close to the fixed-code result the paper already
  has (§4.1), not an evolved decoder holding a code.
- **Only one seeded code was tried:** one diagonal code at magnitude 0.674, on features 0..7, at one pair of
  mutation SDs. A code with redundancy or larger decoder entries might resist decoder mutation better. "Under this
  mutation regime" covers the SDs, but not the choice of code.

The prereg did fix the sentence "If P-3 HITs, the obstacle is decoder mutation load", and the paper may quote it as
the prereg's reading. But §7's "alone is enough" goes beyond the prereg, and the shipped data contradict it.

**Fix (text only).**
- **§7:** replace the sentence with: "The positive control (§4.5) shows that, with encoder mutation on, removing
  decoder mutation is enough to keep a seeded code above the persistence bar and paying. The code still loses about
  70% of its early accuracy without decoder mutation (SOK 0.80 → 0.62), so mutation load on both encoder and
  decoder drives the decay. One seeded code and one mutation regime were tested."
- **§4.5:** after "so decoder mutation load is the obstacle", add "(the prereg's reading). Without decoder mutation
  the code still decays, from 0.80 to 0.62 (post hoc), under encoder mutation. Decoder mutation is what takes it
  below no culture." Add "one seeded code" to the scope. Note that with m the decoder is fixed and shared.
- **Abstract:** change "persists and pays" to "decays less (to SOK 0.62, above the registered 0.60 bar) and still
  pays".
- **§4.4:** "maintenance against mutation load" is already right. Keep "decoder" out of that sentence.
- **Labels.** The window values are not in `numbers.txt`. Add them as a post hoc D.* or Y.* entry (e.g.
  `D.post.sok_windows.*`), or cite only the registered SOK_late against P-6's 1–5 value (0.797 → 0.547 and
  0.803 → 0.624, where 0.803 is `D.cells.e8FSm.SOK_early`).

### M2. The lead's reporting term for batch 44 is not met, and the text says it is
**Location:** §4.5: "All its registered numbers are shown here [A.OUTCOME, A.verdicts.*, A.tests.*, A.cells.*]".
Also the version line: "batch 44 (… reported in full)".

**Problem.** `prereg/b47_reporting_terms.md`: "Batch 44 is reported in full as 'invalid by its gate', with all its
numbers in a table." The batch 44 table in §4.5 leaves out:
- **the whole cells table** (R late, SOK late and R early for all 10 arms: the 30 values `b44_RESULTS.md` prints),
  although `A.cells.*` is cited;
- the CIs on P-1's SOK, both P-1 contrasts, P-3's SOK and key contrast, and P-4 and P-5;
- the seeds > 0 counts, which the b47 table gives for P-1 and P-2.

So "All its registered numbers are shown here" is false: the labels point to `numbers.txt`, but the numbers are not
in the paper. The b44 table is also visibly thinner than the b47 table beside it, which is the asymmetry the lead's
term was meant to prevent.

**Fix (text only).** Under the batch 44 table, add the cells table from `b44_RESULTS.md` (labels `A.cells.<arm>.R`,
`.SOK` and `.R_early`). Give every P row its CI and seeds > 0 count from `A.tests.*`, as in the b47 table. Also
consider adding batch 47's cells table, for symmetry: §4.5 quotes three of its values in prose.

## MINOR

### m1. The abstract's "not 'not found'" excludes more than the control tests
**Location:** abstract: "So in this family the negative is 'not worth finding under this mutation regime', not 'not
found'."

**Problem.**
- The control shows that a working code would not be maintained. It does not show that evolution could find one;
  discovery was not tested. The two explanations are not exclusive. The prereg's mapping makes them so by
  definition, but a reader of the abstract will take "not 'not found'" as a finding about discovery.
- "Not worth finding" is also an awkward label for a code that, per P-2, *is* worth having while intact.

**Fix.** "So in this family the negative is explained by maintenance: a working code pays but is not kept under
this mutation regime (the prereg's 'not worth finding'). Whether evolution could find one was not tested." §4.4's
wording ("not the absence of a code that would pay") is already right.

### m2. The gate-window change is disclosed, but its strongest defence is missing
**Location:** §4.5, "The gate window was changed after batch 44's results"; §7.

The handling is honest. I checked each part:
- **Fresh seeds:** `crc32("e1b|_b47sNN")` gives 30 distinct seeds with no overlap with `_b37s`. The k0 logs
  differ.
- **Threshold unchanged:** 0.70.
- **Scorer:** `b47_score.py` differs from `b44_score.py` only in the docstring, `TAGS`, the run directory name, the
  default `--out` path, and one added line (`gate = …1 ≤ gen ≤ 5`), which feeds `SOK_early`. P-2's `R_early` stays
  at 1–20. Bootstrap, thresholds, PERSIST and PAYS, the OUTCOME ladder, arms and reported contrasts are
  byte-identical.
- **Arms, flags and mancheck spec:** as batch 44 (70 fields, 8 pairs, PASSED).

Three small issues:
- The paper does not say that batch 47 passes the old 1–20 gate as well (0.750 [0.723, 0.776], post hoc). One
  sentence would show that the change did not decide the outcome.
- `SOK_early` in b47 (`D.tests.P-6.SOK_early`, `D.cells.*.SOK_early`) means generations 1–5, while the same key in
  A.* means 1–20. The paper's table headers say so, but `numbers.txt` does not. Note it in the
  `reproduce_numbers.py` docstring, the D line.
- Batch 44's post hoc 1–5 value (0.768 [0.739, 0.798], cited in the b47 prereg) has no label in `numbers.txt`.

### m3. The provenance box's Deviations list was not extended to batches 44 and 47
**Location:** provenance box, "Deviations".

**Problem.** The box says the batch 37–39 jobs ran at later commits and that "Batch 41 ran at its freeze commit".
It says nothing about batch 44, whose jobs all ran at 4 later commits (375d0d2f ×23, 7934a38a ×4, 440f6790 ×2,
94e8bb4a ×1), or batch 47 (29 of 30 jobs at bb4b4581, which adds only the reporting terms). Both are disclosed in
the RESULTS notes, and the runner logs agree, but the box reads as complete.

**Fix.** Add: "Batches 44 and 47: jobs ran at descendant commits (b44: four; b47: bb4b458, which adds only the
reporting terms); `git diff` is empty for every simulator, scorer and mancheck file (`prereg/b44_RESULTS.md`,
`b47_RESULTS.md`)."

### m4. "Persists" uses a laxer accuracy base than batch 41's CODE bar, and §4.5 does not say so
**Location:** §4.5, test definitions.

**Problem.** PERSIST is SOK ≥ 0.60 over the 8 seeded features. Batch 41's CODE was SO ≥ 0.60 over all 16
features. The b44 prereg calls PERSIST "batch 41's CODE threshold, read on the covered features". A reader may set
§4.3's "0.51–0.52, no code" beside §4.5's "0.62, persists" as like for like. On 16 features, e8FSm's 0.62 would be
about 0.56, and below 0.5 under m, because features 8..15 decode to exactly 0 (b44 prereg).

**Fix.** Add one clause: "(SOK is over the 8 covered features, so it is not comparable with batch 41's SO over
all 16)".

### m5. The m arm is still declining at the end in batch 44
**Location:** §4.5, "persists".

**Problem.** e8FSm's late SOK slope is −0.004 per 100 generations [−0.008, −0.000] in batch 44, and −0.002
[−0.007, +0.003] in batch 47. At 400 generations the arm sits about 0.02 above the bar, so "persists" is a
400-generation statement.

**Fix.** §4.4 already lists "a longer run" as untested. Add "over 400 generations" to §4.5's P-3 bullet.

## NITS

- **n1. Version line.** It lists the abstract, §4.4, §7 and §9 as updated. It does not list the provenance box,
  the erratum note in `reviews/redteam2b_responses.md`, or the README's batch list, all of which also changed. Add
  them for completeness.
- **n2. b47 freeze timing.** The b47 prereg was frozen 83 s after batch 44 was scored (20:08 → 20:09:23), and it
  quotes b44's post hoc 1–5 value. This is consistent with the runner logs, and no b47 data existed before the
  freeze, so it is not a problem. One clause saying the rerun prereg was drafted while b44 was being scored would
  head off the question.
- **n3. §4.5, b47 table, P-1 row.** It gives "vs k0 −0.090, 0/30" with no CI, while the key contrast has one.
  Give both, as for P-3.
- **n4. §4.5 "pays while intact".** P-2 is read over generations 1–20, which already includes decay. That is fine,
  but "early (generations 1–20)" would be more precise.
- **n5. "Selection does not keep it against mutation"** (§4.4, §4.5). No arm removes selection, so the data show
  that the code is not kept, not that selection acts on it. A mild wording point.

## Checks that passed (no action)

- **Title erratum.** The title and README title are identical and end "… paid at every rate of world change",
  which is review 2b's A1 fix. The erratum and the correction note in `reviews/redteam2b_responses.md` are
  accurate.
- **Provenance rows.** 44 eecf959 18:24:32 and 47 8f76d9d 20:09:23 match the RESULTS headers. Every scored job
  started after its freeze.
- **e1j against §4.5.**
  - Founders: `E[:, j, j] = 1` and `D[:, j, j] = B.LEVEL[0][0]`, the half-normal median ≈ 0.674.
  - The founders' random draws are made, then overwritten.
  - With F, bit j = sign(s_j·ŵ_j), and the decoded u_j = 0.674·sign(ŵ_j). This delivers the sign of the parent's
    estimate, as stated.
  - Rule features 8..15 and all items get a mean-0 prior (mm = 1, kc = C_MSG), so §2's full-coverage handicap
    stays.
  - m: `Dn = D[par].copy()` after the mutation draw, so the streams are kept.
  - `so_k` is computed over the first k rule features of what the children receive.
  - The c twin decodes a constant key, giving a random-sign prior.
  - §9's e1j entry is accurate.
- **Reporting terms.**
  - The outcome reading comes from batch 47 only (abstract, §4.4 and §4.5 cite no b44 verdict as support).
  - The gate-window-change sentence is present: §4.5 in bold, the provenance row and §7.
  - Batch 44 is labelled "invalid by its gate". It is not yet reported in full (M2).
- **Numbers and labels.**
  - Every A/D number in §4.5 matches `numbers.txt` and rounds correctly, including 0.640 (0.64048), 0.082
    (0.08248), 0.601 (0.60066) and 0.744 (0.74353).
  - The early rewards 0.870, 0.767 and 0.467 are correct.
  - "Missed by 0.004" is correct (0.6965 against 0.70).
  - No version 1 number changed.
- **G 10.** "Pattern the same, no-mutation arm just short of the bar (0.595)" is accurate. P-5 misses on the mean
  (CI lower 0.589 > 0.55).
- **No contradiction with §3–§4.3.** The §4.4 bullet keeps the batch 39 and 41 scope, and the §5 statement
  ("decoder mutation load plausibly prevents [silencing]") is consistent with the new data.

## Verdict

**Two MATERIAL items. Both are text-only fixes; no run is needed.**

1. **M1.** §7's "decoder mutation load alone is enough to make a working code decay" is contradicted by the shipped
   logs: about 70% of the decay happens with decoder mutation off. §4.5 and the abstract state "decoder mutation
   load is the obstacle" and "persists" more strongly than P-3 supports, with encoder mutation on and one seeded
   code tested. Rewording as proposed makes the claim match the evidence.
2. **M2.** The lead's non-negotiable reporting term ("all its numbers in a table") is not met for batch 44, and the
   text claims it is. Add the cells table and the missing CIs and counts.

The core results are sound. I re-derived every verdict and both OUTCOMEs independently, and all hashes,
mancheck, scorer diffs and labels check out. Batch 47's OUTCOME would be the same under the original gate window.
**Version 2 is not ready to snapshot until M1 and M2 are fixed.** m1–m5 are recommended, and n1–n5 are optional.
