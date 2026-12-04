# Responses to the version 5 red-team pass (changed sections)

No number changed. Post hoc numbers carry the prefix O (`repro/analysis/p13_v8.py`; it was extended in response with
lt_FG_minus_key and so0_G1_wrong_seeds).

- **M1 (abstract: unmarked post hoc, borrowed "no extension" reading, load scope dropped): fixed.**
  - The abstract now gives the registered label, then "Post hoc (not registered)", the reward cost, the erosion, and
    the conclusion in the reviewer's suggested terms: "at the standard mutation load and in this decoder family, a
    guaranteed convention does not help others to be found, and free mutating bits fail to hold it: holding a code is
    an obstacle as well as discovering one".
  - §4.8 adds that extending cannot be separated from discovering in this design. The evidence is on holding.
  - `b52_RESULTS.md` carries a dated correction.
- **M2 (erosion mechanism asserted, hedge presupposes it): fixed.**
  - §4.4, §4.8 and §7 now give the route as a hypothesis, with the alternative (parents' degraded estimates of
    feature 0, passed on faithfully), and say that neither was logged.
  - The hedge now says that a decoder in which free bits could not write onto the grounded feature would remove only
    the first route.
- **m1 ("mutation-free", "held at 0"): fixed.** §4.8 describes the per-birth decoding noise (non-heritable, about 3%
  of the grounded magnitude). The version line, abstract, §4.4 and §7 say "never mutate heritably". RESULTS has a
  note.
- **m2 ("reliable", "carries one rule feature"): fixed.** The abstract now reads "passing on the parent's estimate of
  one rule feature (decoded accuracy 0.83 when alone)". §4.8 notes the wrong-locked lineages [O.so0_G1_wrong_seeds].
- **m3 (trust): fixed.** §4.8 gives the founder value (2.30), the key comparison at 400 (+0.05
  [O.lt_FG_minus_key.g400]), and the extra collapse at 2000 (−0.66). The false RESULTS statement is corrected in its
  note.
- **m4 ("below no channel"): fixed.** It is noted as the frame channel's general cost (the key twin is −0.085). The
  registered label M.reported.R_FG_minus_k0_g400 is cited, and the grounded-only arm is +0.046.
- **m5:** §7's first bullet now says "400 generations (2000 in batch 52's grounded setup)". §4.4's "what this does not
  show" is made precise.
- **m6:** the scope of "longer runs untested no longer holds" is now "the grounded setup at standard load", and the
  from-scratch arms of batches 39, 48 and 51 are named as not run beyond 400 generations.
- **m7:** the version line lists the RESULTS correction notes, the new repro files, the reproduce_numbers entries,
  numbers.txt, the README batch list, and the new §4.4 sub-bullet.
- **m8:** units are separated: "+0.02 in sign accuracy but −0.14 / −0.27 in reward", and "at 400 they cancel the
  grounded bit's entire benefit".
- **Nits:**
  - **n1:** the RESULTS note states that the OUTCOME label is primary and that "drown" is post hoc (the title is a
    frozen-time record).
  - **n2 and n3:** in the RESULTS note.
  - **n4:** "checked before freezing".
  - **n5:** [M.tests.P-2] is added.
  - **n6:** left as is (documented in the README).
  - **n7:** paper.pdf ships in the snapshot.
  - **n8:** the wrong-locked seeds are added.
