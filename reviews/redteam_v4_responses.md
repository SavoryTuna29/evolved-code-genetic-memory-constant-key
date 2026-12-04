# Responses to the version 4 red-team pass (changed sections)

No number changed. Post hoc numbers added in response carry the prefix Q (`repro/analysis/p13_v7.py`).

- **M1 (the monotonicity HIT hides a reversal): fixed.** §4.7 now reports:
  - where the gain appears: +0.037 from L1 to L2 [Q.step_L1_L2], then −0.009 [−0.016, −0.003] from L2 to L3
    [Q.step_L2_L3];
  - so the gain is not monotone in total load, and the registered P-2 HIT is carried by the L1 → L2 step;
  - plausibly, slower search at L3 outweighs the lower load (the prereg's named confound).

  The OUTCOME is unaffected.
- **m1:** the "slower search; longer runs untested" qualifier is in the abstract and §4.4.
- **m2:** L1's SO is 0.519. Corrected in §4.7, with a dated note in `b51_RESULTS.md`.
- **m3:**
  - The abstract and §4.4 say "the same outcome".
  - §4.7 prints the unpaired cross-batch differences (all within 0.002, every CI includes 0)
    [Q.cross_b51_minus_b48.*], labelled cross-batch and not randomised.
- **m4:** §4.6's encoder-SD limitation now points to §4.7.
- **m5:** "Version 3 (published 2026-12-04)". The change list adds §4.6, the batch count and prefix Q.
- **Nits:**
  - **n1:** §9 is in batch order.
  - **n2:** §7 now reads "neither … nor … yields … both also slow the search".
  - **n3:** noted in the RESULTS note.
  - **n4:** paper.pdf ships in the snapshot.
  - **n5:** expected, and covered by the README's line-ending note.
  - **n6:** noted. The identity checks are documented in the prereg; their outputs are not shipped.
