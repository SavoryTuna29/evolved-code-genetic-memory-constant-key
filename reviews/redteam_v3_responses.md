# Responses to the version 3 red-team pass (changed sections)

No number changed. Post hoc numbers added in response carry the prefix R (`repro/analysis/p13_v6.py`).

- **M1 (the headline escalated the prereg reading): fixed in the abstract, §4.4 and §4.5.**
  - The new wording, from the review: "finds no code within 400 generations … Decoder load is part of the obstacle,
    but lowering it alone, with encoder mutation unchanged, does not let a code be discovered within 400
    generations", and "Maintenance is not the whole obstacle: within 400 generations, discovery is limited too."
  - This replaces the wording the project lead suggested ("discovery from scratch still fails at low load"; "the
    obstacle is discovery, not only maintenance"). The review shows that wording goes beyond the pre-registered
    reading: it says "fails" for "limited", drops the 400-generation qualifier, says "low load" when only decoder
    load was lowered, and frames load as maintenance-only despite the P-2 HIT. The lead has been told.
- **M2 ("not carried by sign decoding"): fixed.**
  - §4.6 now says the larger gain is not explained by more accurate sign decoding. It adds that within each SD,
    higher-SO seeds have larger A_bits (r 0.56–0.75 [R.corr_SO_bits.*]), and that SO exceeds the key's 0.500 at every
    SD [R.SO_minus_half.*].
  - The reading is now "the same weak sign signal, with less decoder noise at low load".
  - `b48_RESULTS.md` gets a dated note.
- **M3 (version 2 statements contradicted): fixed.**
  - The abstract now reads "…fell below no culture at the default decoder mutation SD".
  - §4.2 is qualified, pointing to §4.6.
  - §4.5's "Whether evolution could discover such a code was not tested" now reads "Discovery from scratch is tested
    in §4.6 (batch 48)".
- **m1:** the step 0.02 → 0.01 is given (+0.031 [R.step_d20_to_d10]), along with the flat slope over 0.01–0.002
  (+0.0009 [R.slope_low_sds]). §4.4 says the bits turn "from a small net cost into a small net gain".
- **m2:** the 400-generation and encoder-SD qualifiers are in the abstract, §4.4, §4.5 and §7. The late SO trend is
  reported [R.SO_window.*].
- **m3:** the version line now lists every changed place, including §4.2, §4.4's second bullet and §4.5's pointer.
  These review files are now shipped.
- **m4:** the §7 batch 48 sentence is now its own sub-bullet, after "batch 47 also passes the original window".
- **m5:** §4.6 quotes the prereg reading verbatim and gives the numbers separately.
- **m6:** "at every decoder mutation SD".
- **Nits:**
  - **n1:** the README's deviation list is corrected. paper.pdf ships in the snapshot.
  - **n2:** §9 lists p13_v5.py and p13_v6.py, and says e1l reproduces e1f at the default.
  - **n3:** the trust-gene trend is added to §4.6 as support for §5 [R.lt.*].
  - **n4:** the provenance box cites the identical code_crc32 in all 27 configs.
  - **n5:** "well inside the validity bar" is added.
