# Red-team review: paper 13, version 4 (batch 51)

Scope: only the material changed in v4. No simulator was run. Everything was re-derived from the shipped outputs
(`repo/repro/runs/j2live/e1n_*_b51_*`) on a scratch copy. Helper scripts are in this directory:
- `indep_b51.py`: independent scorer. It reads generations 266–399 by generation number, not row index, and uses its
  own bootstrap seed.
- `posthoc_check.py`: red-team post hoc contrasts, not registered.

## What was checked, and what holds

- **Gates.**
  - All registered hashes match. The prereg matches its frozen `designs/` hash after LF normalisation, as for
    batches 44–48. `reproduce_numbers.py` reports every `C.sha` entry `matches_registered: true`.
  - All 21 configs record SD_E/SD_D for the right level (k0 at defaults), 10 tags each, 400 generations, and the same
    `code_crc32` (187420344), which equals the CRC of the shipped `e1n_ratchet.py`.
  - The runner log shows every job at 73a600d3, the first starting 11 s after the freeze, and 0 failures.
  - The queue arguments match the design.
  - Mancheck: 37 fields, 6 pairs, PASS (`L.mancheck`).
- **Task 1: re-derivation.** Both my scorer and `b51_score.py` on the copy give the same result. The copy's output is
  byte-identical to the shipped `runs/b51_score.json`.
  - P-3 HIT at L1, L2 and L3 (key − k0 CI upper −0.066, −0.011, +0.004).
  - Holm passes L2 and L3. SO is 0.522 and 0.518, so CODE is empty and **P-1 misses**.
  - **P-2 HITs**: slope −0.00899 [−0.01195, −0.00606]. With my own resample it is [−0.01203, −0.00606].
  - **P-4 HITs.**
  - **OUTCOME "total load helps, no code"**, applied exactly as the prereg's rule says. The §4.7 reading is the
    prereg's text verbatim (only the first letter's case differs).
- **Task 2: code diffs.**
  - `e1n` vs `e1l`:
    - a docstring;
    - a module-level `SD_E = C.SD_E`;
    - `C.SD_E` → `SD_E` in the one encoder-mutation draw (same RNG call, same order);
    - the `--sd-e` argument with default `C.SD_E`, the `global` and the assignment;
    - `exp="E1n"` and `consts.SD_E`.
  - Nothing else differs. No other e1c function e1n calls (`evo_encode`, `evo_decode`, `z_of`) draws mutation. At
    the default it is identical by construction, which supports the PIT cmp check (no artifact of that check is
    shipped, as in batch 48).
  - `b51_score.py` vs `b48_score.py`:
    - the docstring;
    - the tag prefix;
    - the `SDS` mapping (level → decoder SD);
    - the run stem and suffix;
    - the low-level set {L2, L3};
    - the P-4 key and the OUTCOME strings.
  - The statistics code is unchanged. This matches the prereg ("as batch 48"; the slope is on log2 of the decoder
    SD).
- **Task 5: labels.**
  - All 130 bracketed labels in `paper.md` resolve in `numbers.json`, including all 8 L-labels.
  - The rerun's `numbers.txt` is byte-identical to the shipped one.
  - `numbers.json` differs only in the `C.sha` "match" form (lf vs raw, from the checkout's line endings) and in NaN
    equality. No earlier-version value changed.
  - Every v3 B-row in §4.6 still matches `b48_score.json`.
  - One rounding error (minor 2 below).

## Findings, ranked

### MAJOR

**M1. The P-2 "monotonicity" HIT hides a real reversal between L2 and L3. §4.7 does not disclose it, although §4.6
disclosed the same thing for batch 48.**
- *Location:* §4.7 (P-2 row and "Reported, not registered"); abstract and §4.4 read the result as "lowering total
  load helps".
- *Evidence:*
  - A_bits rises from L1 to L2: −0.020 → +0.017, paired step +0.037 [+0.027, +0.046].
  - It then **falls** from L2 to L3: +0.017 → +0.007, paired step **−0.0095 [−0.0160, −0.0034]**
    (`posthoc_check.py`, seed 7, B 20000).
  - The 3-point OLS slope is negative only because of L1. The lowest total load gives a significantly *smaller* bits
    gain than the middle level.
  - In §4.6 the authors added "Where the gain appears … does not grow further below 0.01" [R.step_d20_to_d10,
    R.slope_low_sds] for batch 48. §4.7 has no equivalent.
  - The prereg named this very confound: "the lower levels both reduce load and slow the search". The L3 drop is the
    first direct sign of it, and it bears on the reading.
- *Why it matters:* a reader of "P-2 (monotonicity) HIT" and "lowering total load increases what the bits carry"
  will infer that more reduction is better. The data say the gain peaks at L2. The outcome rule was followed
  correctly, so the OUTCOME stands. This is a disclosure fault, not a scoring fault.
- *Fix:* add a labelled post hoc bullet to §4.7 and a printed number to `reproduce_numbers.py` (e.g. in an
  `analysis/p13_v7.py`, prefix of your choice), for example: "Where the gain appears (post hoc): between L1 and L2
  (+0.037 [+0.027, +0.046]); from L2 to L3 it falls (−0.009 [−0.016, −0.003]), so the bits gain is not monotone in
  total load. Plausibly, slower search at L3 outweighs the lower load within 400 generations." In the abstract and
  §4.4, add "(lower mutation also slows the search)" (see m1).

### MINOR

**m1. The "slower search" qualifier is missing from the abstract and §4.4.**
- *Location:* abstract, lines 109–110; §4.4 bullets at lines 412–415.
- *Problem:* both say lowering load "does not let a code be discovered within 400 generations". The prereg's design
  makes the reading conditional: this is a net effect, because lower SD also slows the search. §4.7 and §7 carry
  the caveat; the abstract and §4.4 do not. M1 shows the caveat has teeth.
- *Fix:* "…does not let a code be discovered within 400 generations (lower mutation also slows the search; longer
  runs are untested)."

**m2. Rounding: L1's SO is 0.519, not 0.520.**
- *Location:* §4.7 P-4 row (line 577) and the level table, L1 row (line 583); `prereg/b51_RESULTS.md` P-4 row and
  table.
- *Evidence:* `L.per_SD.L1.SO.mean` = 0.519471 → 0.519. Batch 48's d20 (0.5190) is correctly printed as 0.519 in
  §4.6.
- *Fix:* change to 0.519. RESULTS.md is not frozen, so correct it there too or add a correction note.

**m3. The cross-batch comparison is unlabelled in the abstract and §4.4, and in §4.7 it is asserted without a
number.**
- *Location:*
  - abstract: "gives the same pattern";
  - §4.4: "gives the same result";
  - §4.7: "adds nothing detectable within 400 generations (cross-batch, same host class)".
- *Problem:*
  - "Same outcome" is a fair registered statement (both batches: P-1 miss, P-2 HIT).
  - "Same pattern / adds nothing detectable" is a cross-batch comparison on different seeds, and nothing in
    `reproduce_numbers.py` backs it. "Detectable" implies a test that the paper does not show.
  - The claim is true. My unpaired bootstrap, b51 − b48 at matched decoder SD:
    - A_bits: L1−d20 +0.001 [−0.013, +0.015]; L2−d05 +0.000 [−0.009, +0.009]; L3−d02 −0.002 [−0.007, +0.004];
    - SO: all within ±0.008.
  - It just isn't labelled.
- *Fix:*
  - In the abstract and §4.4, say "the same outcome" or add "(compared across batches)".
  - In §4.7, print and label the unpaired differences (post hoc, cross-batch, different seeds), or rephrase as
    "the point estimates are within 0.002 of batch 48's".
  - Note that L2/L3 vs d05/d02 is the cleanest available contrast for encoder SD alone, but not a randomised one.

**m4. §4.6 has a stale limitation.**
- *Location:* §4.6, lines 558–559: "Only decoder mutation was lowered. Encoder mutation … was unchanged."
- *Problem:* this is true of batch 48, but in v4 it still reads as an open gap that §4.7 now addresses.
- *Fix:* append "(batch 51, §4.7, lowers both)".

**m5. Version line: version 3's publication is not recorded.**
- *Location:* line 10.
- *Problem:* versions 1 and 2 say "(published 2026-12-03)"; version 3 says only "adds". Version 3 has been published.
- *Fix:* "**Version 3** (published 2026-12-04) adds …".
- *Completeness otherwise:* the "Changed for version 4" list matches what I found changed. It names the abstract,
  §4.4, §4.7, §7, §9, the box, the README and the reviews. The box also changed its count line ("Twelve … one each
  in versions 3 and 4"), which falls under "provenance box". If M1, m1, m3 and m4 are applied, add §4.6 and the new
  post hoc prefix to the list.

### NIT

- **n1.** §9 lists `e1n_ratchet.py` before `e1l_ratchet.py` (lines 717–720). Put them in batch order: e1l (48), then
  e1n (51).
- **n2.** §7, lines 665–666: "lower decoder mutation alone (…), or encoder and decoder mutation together (§4.7),
  which also slows the search, does not yield…". The "which" clause attaches to the second item only, and the verb
  should agree with two subjects. Suggest: "Neither lower decoder mutation alone (§4.6) nor lower encoder and decoder
  mutation together (§4.7) yields a code within 400 generations; both also slow the search."
- **n3.** Prereg vs scorer: the prereg says "the scorer prints OUTCOME only". `b51_score.py` prints "written" and
  writes OUTCOME to JSON, the same convention as b48. Harmless, and the prereg is frozen. A one-line note in
  RESULTS.md would close it.
- **n4.** README says `paper.md / paper.pdf`, but there is no `paper.pdf` in the repository (only
  `build/md2html.py`). Build it for the snapshot or drop the mention.
- **n5.** `repro/e1c_ratchet.py` is shipped with CRLF line endings. Its raw hash (0a493a…) differs from the
  registered f41fc0…, which matches after LF normalisation. `reproduce_numbers.py` accepts this by design (README),
  and it is not v4 material. I note it only because a by-hand `sha256sum` check against `b51_total_load.sha256`
  fails on that one line.
- **n6.** The cmp-identity checks (e1n = e1l at the defaults) are PIT claims with no shipped artifact. Static
  inspection (task 2) supports them. Shipping the cmp log would make them checkable.

## Consistency sweep (task 4)

- The abstract, §4.4, §4.7, §7, §9 and the README agree on the registered facts: no code; SO about 0.52; bits beat the
  key a little at L2/L3; within 400 generations.
- No v3 statement is contradicted. §4.6's "only decoder mutation was lowered" is stale (m4).
- §5 ("decoder mutation load plausibly prevents [a silent decoder]") is consistent with batch 51: lt(e8F) rises
  from −1.73 to −0.18 as load falls (`L.cells.*.lt`; reported in RESULTS but not in the paper, which is fine).
- The provenance box's batch count (12) and freeze row are correct. "Deviations: none" is correct.

## Verdict

- **Scoring is sound.** Batch 51 was run and scored exactly as pre-registered. The OUTCOME "total load helps, no
  code" reproduces independently. The code diffs are exactly as documented. Every label resolves, and versions 1–3
  are unchanged.
- **One MATERIAL item: M1.** The "monotonicity" HIT is carried entirely by L1. The bits gain falls significantly
  from L2 to L3, and §4.7 does not say so, although §4.6 made the parallel disclosure for batch 48. This is a
  disclosure fix (one labelled post hoc bullet plus the "slower search" qualifier, m1), not a re-analysis. The
  pre-registered OUTCOME is unaffected.
- **Not ready to snapshot as is.** It is ready once M1 is addressed. m1–m5 should go in the same pass (m2 is a
  one-character rounding fix). The nits are optional.
