# Responses to the version 2 red-team pass (changed sections)

- **M1 (decay attributed to decoder mutation alone): fixed.**
  - §7 now says that, with encoder mutation on, removing decoder mutation is enough to keep the seeded code above the
    bar and paying, while about 70% of the decay happens without decoder mutation (SOK 0.80 → 0.62). Load on both
    encoder and decoder drives the decay.
  - §4.5 gives the SOK trajectory [P.sok_windows.*], notes that under m the decoder is a fixed, shared diagonal, and
    states the scope: one seeded code, one mutation regime, 400 generations.
  - The abstract now says "decays less (to 0.62, above the registered 0.60 bar) and still beats the key".
  - The prereg's sentence ("the obstacle is decoder mutation load") is quoted as the prereg's reading only.
  - The lead's wording (a maintenance/load problem, not an absence of value) is kept, and is now "mutation load", not
    "decoder mutation load".
- **M2 (batch 44 not reported in full): fixed.** §4.5 now has batch 44's full verdict table, with every CI and
  seeds > 0 count, and its full 10-arm cells table. Batch 47 gets the same tables, for symmetry.
- **m1:** the abstract and §4.4 now say discovery was not tested, and drop "not 'not found'".
- **m2:**
  - Batch 47 passes the original 1–20 gate: 0.750 [0.723, 0.776] [P.gate_other.b47_g1_20]. Batch 44's 1–5 value is
    labelled [P.gate_other.b44_g1_5].
  - Both are post hoc and stated in §4.5 and §7.
  - The reproduce_numbers.py docstring notes that D.*.SOK_early is generations 1–5, while A.* uses 1–20.
- **m3:** the provenance box's Deviations list now covers batches 44 and 47.
- **m4:** §4.5 says SOK is not comparable with batch 41's 16-feature SO.
- **m5:** §4.5 adds "over 400 generations".
- **n1:** the version line lists every changed place, including the provenance box, the README batch list and the
  responses note.
- **n2:** §4.5 says the rerun prereg was drafted while batch 44 was being scored, and frozen before any batch 47 run.
- **n3:** batch 47's P-1 row gives the CI against no culture.
- **n4:** "R early (gens 1–20)" is stated in the tables and the test definitions.
- **n5:** "selection does not keep it" is replaced by "it is not maintained".
