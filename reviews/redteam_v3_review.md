# Red-team review: paper 13, version 3 (batch 48)

Scope: only the material changed for v3: the version line, the provenance box, the abstract's closing sentences,
§4.4 (positive-control bullet, "what this does not show"), the §4.5 pointer, §4.6, §7's handicaps bullet, §9's e1l
entry, README, `prereg/b48_*`, `repro/e1l_ratchet.py`, `repro/b48_score.py`, and the B.* entries of
`repro/reproduce_numbers.py`. I ran no simulator. I worked on a scratch copy of `repro/` and `prereg/`. Helper
scripts are in `helpers/`: `rederive.py` is an independent re-derivation from the raw logs, `extra.py` holds the
paired contrasts and correlations, and `labels.py` resolves the labels.

## What I verified (no issue)

- **Fresh reproduction.** `reproduce_numbers.py` runs clean (rc 0) and prints 897 lines. Ignoring the C.sha `match`
  field (raw vs lf, which depends on the checkout's line endings), it is identical to the shipped `numbers.txt`.
  Every registered hash verifies, including the 9 entries in `b48_decoder_sd.sha256`. So the v1–v2 numbers are
  unchanged in this tree, and the scorers they come from still match their registered hashes.
- **Batch 48 re-derived independently.** I parsed `log.csv` by its `gen` column rather than by row position, asserted
  that every tag has generations 0..399, and used a different bootstrap stream (B 20000). Results:
  - every point estimate matches B.*;
  - CIs agree to ±0.0003;
  - P-3 HIT at every SD, P-1 miss (Holm passes d10, d05 and d02, but SO is far below 0.60), P-2 HIT
    (−0.00819 [−0.01122, −0.00522]), P-4 HIT;
  - OUTCOME "load helps, no code".
  The scorer follows the prereg rules exactly:
  - Holm is one-sided at family α 0.025;
  - the CODE rule is batch 41's;
  - the OLS slope uses log2(SD) over the valid SDs;
  - the "invalid" branch fires only if P-3 misses at every SD.
  Its extra `mean > 0` condition in Holm is harmless.
- **Configs.** All 27 `config.json` files have SD_D, FRAME, MODE, K, EVOLVED and SD_E as designed (k0: FRAME 0, K 0).
  Each runs 400 generations, and the tags are split 00/10/20 across jobs.
- **Deviation corroborated from shipped data.** Every one of the 27 configs records `code_crc32` 4225396036, which
  equals the CRC of the shipped `e1l_ratchet.py`. So the simulator source was byte-identical across the three run
  commits. The runner log gives 2 jobs at f67e79d8, 6 at 851e6030 and 19 at 0b1b5408, as the provenance box and
  RESULTS state. The first job started at 00:40:31, after the 00:40:21 freeze.
- **e1l vs e1f (task 2).** The diff, ignoring CRLF, is:
  - the docstring;
  - a module global `SD_D = C.SD_D`;
  - the one decoder-mutation line (`C.SD_D` → `SD_D`, with the same draw shape, so RNG consumption is unchanged);
  - the `--sd-d` argument;
  - the config's `exp` and `SD_D` fields.
  Nothing else changed. The encoder SD, the trust/p gene SDs and the frame logic are untouched. At the default
  value, e1l reproduces e1f by construction.
- **Labels and rounding (task 5).** All 119 bracketed labels in `paper.md` resolve in a fresh `numbers.txt`,
  including all 8 B.* labels. Every rounded B number in the abstract and §4.6 is correct, including:
  - −0.000 for d05 e8F−k0 (−0.00017);
  - +0.0008 [−0.0006, +0.0022] for the SO slope;
  - 0.517 for SO at d02 (0.51652).
- **Counts.** "Eleven pre-registered batches (two in v2, one in v3)" is correct. The README batch list is correct.

---

## MAJOR (material; all are text-only fixes)

### M1. Abstract, §4.4 and §4.5 escalate the pre-registered reading, and "at low load" overstates the manipulation

- **Location:**
  - abstract l. 88 ("shows that discovery fails too") and l. 90–91 ("So maintenance matters for a seeded code, but
    discovery from scratch still fails at low load");
  - §4.4 l. 392–393 (the same sentence, plus "The obstacle is discovery, not only maintenance");
  - §4.5 l. 475 ("but discovery also fails").
- **Problem 1: the strength of the reading.** The prereg's fixed v3 reading for this OUTCOME is: "lower decoder load
  increases what the bits carry, but no code reaching the CODE bar evolves **within 400 generations**. **Load is
  part of the obstacle**, and discovery is **limited** too."
  - The derived sentences change "limited" to "fails".
  - They drop the 400-generation qualifier.
  - They drop "load is part of the obstacle".
  - "Maintenance matters for a seeded code, but discovery from scratch still fails" presents load as relevant only
    to the seeded code. That is close to the reading registered for the outcome that did **not** occur ("load is not
    the lever": "maintenance/load explains only why a seeded code decays, not why none evolves"). But P-2 HIT. Lower
    decoder load turned the bits from a net cost (−0.021) into a small net gain (+0.010 to +0.017), so load matters
    for discovery too.
- **Problem 2: "at low load".** Only decoder mutation was lowered; encoder SD stays at 0.05 (§4.6 l. 485). By the
  paper's own §4.5 (l. 465–466, §7 l. 584–586), about 70% of the seeded code's decay happens under encoder mutation
  alone. Batch 48 therefore did not test "low load". It tested low **decoder** load, with the larger share of the
  load left in place. The design also confounds load with search speed, which the prereg concedes. So "the obstacle
  is discovery" is a mechanistic attribution that the design cannot isolate.
- **Fix (suggested wording):**
  - **Abstract:** "A decoder mutation-rate sweep from scratch (version 3) finds no code within 400 generations. At
    lower decoder mutation the bits beat the key a little (by up to +0.017 in reward), but decoded sign accuracy stays
    at 0.52 at every decoder SD, far below the 0.60 bar (the pre-registered outcome 'load helps, no code'). Decoder
    load is part of the obstacle, but lowering it alone, with encoder mutation unchanged, does not let a code be
    discovered within 400 generations."
  - **§4.4 and §4.5:** use the same wording. Replace "The obstacle is discovery, not only maintenance" with
    "Maintenance is not the whole obstacle: within 400 generations, discovery is limited too."

### M2. "Not carried by better decoding of the rule's signs" is contradicted at the seed level

- **Location:** §4.6 l. 514–515 (and `b48_RESULTS.md`, "Reported, not registered").
- **Problem.** The only support for the claim is the between-SD pattern: mean SO is flat across SD (slope +0.0008)
  while A_bits changes. Within each SD, however, seeds with higher decoded sign accuracy have a larger bits
  advantage. Per-tag corr(SO(e8F), A_bits), computed post hoc in `helpers/extra.py`:

  | Decoder SD | corr(SO, A_bits) |
  |---|---|
  | 0.02 | 0.60 |
  | 0.01 | 0.56 |
  | 0.005 | 0.67 |
  | 0.002 | 0.75 |

  In addition, e8F's SO (0.517–0.523) sits clearly above its key twin's 0.500 at every SD (d20: SO − 0.5 = +0.019
  [+0.016, +0.022]). So whatever the bits carry is plausibly the weak sign signal itself. What changes with SD is how
  much decoder noise surrounds that signal, not its accuracy. "The gain is not carried by sign decoding" reads as the
  opposite of what the seed-level data suggest. It is also a mechanistic claim made from a correlational,
  unregistered readout.
- **Fix:** "Decoded accuracy does not rise as load falls (SO slope +0.0008 [−0.0006, +0.0022]), so the larger gain
  at low load is not explained by more accurate sign decoding. Post hoc, within each SD the seeds with higher SO
  have larger A_bits (r 0.56–0.75). This suggests the bits carry the same weak sign signal (0.52 vs the key's 0.50)
  at every SD, delivered with less decoder noise at low load." Mirror this in RESULTS, or add a note there.

### M3. Version 2 statements that batch 48 now contradicts are left unqualified

- **Location and problem:**
  - **Abstract l. 82** ("every evolved arm fell below no culture") and **§4.2 l. 338** ("Every evolved arm under the
    frame is below no culture"). Batch 48's e8F under the same frame and decoder family sits **above** no culture at
    SD 0.002 (+0.011 [+0.008, +0.015], 26/30 [B.per_SD.d02.e8F_minus_k0]) and is indistinguishable from it at 0.005
    (+0.007 [−0.000, +0.014]). §4.6 itself says "slightly above no culture". So the abstract now contradicts itself
    within one paragraph.
  - **§4.5 l. 476–477:** "Whether evolution could discover such a code was not tested." This is v2 text, and §4.6
    now tests exactly this. The red-team v2 fix m1 ("discovery was not tested") was correctly replaced in the
    abstract and §4.4, but not here.
- **Fix:**
  - Abstract l. 82: "…and every evolved arm fell below no culture at the default decoder mutation SD".
  - §4.2: add "(at decoder SD 0.02; at 0.002 the evolved arm is slightly above no culture, §4.6)".
  - §4.5 l. 476–477: replace with "Discovery from scratch is tested in §4.6 (batch 48)."

---

## MINOR

### m1. P-2's dose-response wording rests entirely on the step from 0.02 to 0.01; the non-monotonicity note was dropped

- **Location:** §4.6 l. 509 ("Lower decoder load increases what the bits carry"); §4.4 l. 390.
- **Evidence (post hoc, paired, B 10000):**
  - A_bits(0.01) − A_bits(0.02) = +0.031 [+0.021, +0.041].
  - Over the three low SDs only, the slope is +0.0009 [−0.0028, +0.0045]: no trend.
  - A_bits(0.005) − A_bits(0.002) = +0.008 [−0.001, +0.016].
  - `b48_RESULTS.md` reports this ("not monotone in detail (largest at 0.005)"), but §4.6 omits it.
- **Fix:** keep the registered reading, but restore the reported line: "The gain appears between SD 0.02 and 0.01
  and does not grow further below 0.01 (slope over 0.01–0.002: +0.0009 [−0.0028, +0.0045], post hoc)." Also,
  §4.4's "lowering decoder mutation lets the bits carry a little" implies the bits carry nothing at 0.02. They carry
  the same weak sign signal there (SO 0.519 vs the key's 0.500). Only the net reward effect changes sign. Say
  "turns the bits from a small net cost into a small net gain".

### m2. The 400-generation / slower-search caveat is adequate in §4.6 but missing where the conclusion is stated

- **Location:** abstract, §4.4 summary bullet, §7.
- **Problem.** §4.6 l. 519–520 states the caveat properly. §4.4's "what this does not show" bullet lists "a longer
  run". But the headline sentences (M1) carry no time qualifier, and §7 names "within 400 generations" without the
  slowed search or the unchanged encoder SD.
- **Post hoc evidence that the caveat is live, but not imminent.** e8F's SO is still rising late at low SD (window
  means, `helpers/rederive.py`):

  | Decoder SD | SO, generations 200–299 | SO, generations 300–399 |
  |---|---|---|
  | 0.005 | 0.5212 | 0.5233 |
  | 0.002 | 0.5142 | 0.5168 |

  At SD 0.002 the arm starts slowest, which is consistent with a slower search. At roughly +0.002–0.003 per 100
  generations, reaching 0.60 would take thousands of generations.
- **Fix:** add the qualifier to the abstract and §4.4 (M1). In §7, write "lower decoder mutation alone (encoder SD
  unchanged), which also slows the search, does not yield a code within 400 generations". Optionally, report the late
  SO trend as post hoc.

### m3. The version line is incomplete in one direction and lists a change that has not been made

- **Location:** l. 13–15.
- **Problem.**
  - It omits the §4.5 pointer (l. 474–475) and §4.4's "what this does not show" bullet, both of which changed in v3.
  - It lists `reviews/redteam_v3_*`, which do not exist in `reviews/`.
- **Fix:** add "§4.5's reading (a pointer to §4.6)" and "§4.4's 'what this does not show' bullet". Add the v3 review
  and responses files before the snapshot, or drop that item. If M3 is applied, also list the abstract l. 82 and
  §4.2 qualifiers.

### m4. §7: the new sentence splits a two-sentence unit

- **Location:** §7 l. 587–589.
- **Problem.** "From scratch, lower decoder mutation does not yield a code…" sits between "the window was changed for
  batch 47 after seeing that result" and its follow-up, "Post hoc, batch 47 also passes the original window".
- **Fix:** move the batch 48 sentence after "Post hoc, batch 47 also passes the original window", or make it its own
  sub-bullet (with m2's wording).

### m5. "Reading (fixed in the prereg)" contains sentences the prereg did not fix

- **Location:** §4.6 l. 509–512; `b48_RESULTS.md`, "Reading (as fixed in the prereg)".
- **Problem.** "At SD ≤ 0.01 the bits beat the constant key, and at 0.002 the evolved arm is slightly above no
  culture" and "decoded sign accuracy stays at 0.52 at every SD" are not in the prereg's text. They are true and
  labelled. But under a "fixed in the prereg" heading they blur what was pre-committed.
- **Fix:** quote the prereg reading verbatim, then give the numbers in a separate sentence ("The numbers behind
  it: …").

### m6. "At every rate" is ambiguous

- **Location:** abstract l. 90; §4.4 l. 391.
- **Problem.** Elsewhere in both places, "rate" means the rate of world change (G). §4.4's first bullet says "at every
  rate" in exactly that sense. Here it means decoder mutation SD.
- **Fix:** write "at every decoder mutation SD".

---

## NIT

- **n1. README.**
  - "deviation notes (batches 29 and 37–40)" is stale. It omits 44, 47 and 48, whose deviations are in their
    RESULTS files, and there is no batch 40 in this paper.
  - `paper.pdf` is referenced but not shipped.
  - Both are largely pre-existing, but the README was touched for v3.
- **n2. §9.**
  - It omits `analysis/p13_v5.py`, the source of the P labels (a v2 omission).
  - It could add "reproduces e1f at the default" to the e1l entry, as §4.6 does.
- **n3. §5 could use batch 48.**
  - At lower decoder SD the trust gene collapses less (lt −1.65 → −0.38), and e8F rises to or above no culture.
  - This is the first direct, if post hoc, support for §5 l. 546 ("decoder mutation load plausibly prevents [a
    silent decoder]").
  - RESULTS reports lt; the paper does not.
- **n4. Provenance.** The deviation entry could cite the shipped evidence: identical `code_crc32` in all 27 configs.
  This makes the "git diff empty" claim checkable from the repository for the simulator, rather than resting only on
  the private repository.
- **n5. Validity bar.** P-3's bar (e8Fc − k0 CI upper < 0.25, inherited from batch 39) is so permissive that it could
  hardly miss. The observed values are reassuring (≤ +0.006 upper), so the frame clearly still blocks the prior. The
  paper could say "well inside the bar" rather than relying on the bar alone.

---

## Verdict

**MATERIAL: yes. Version 3 is not ready to snapshot as is.** The data side is clean:
- the batch 48 numbers re-derive independently;
- the scorer and simulator follow the prereg, and e1l = e1f + `--sd-d` only;
- the deviation is corroborated by shipped CRCs;
- every label resolves, the rounding is correct, and the v1–v2 numbers are unchanged.

The problems are in the wording:
- **M1:** the headline sentences in the abstract, §4.4 and §4.5 state the result more strongly than the pre-registered
  reading ("fails" for "limited", no 400-generation qualifier, "low load" when only decoder load was lowered, and
  load framed as maintenance-only despite P-2 HIT).
- **M2:** §4.6 makes a reported mechanistic claim that the seed-level data contradict.
- **M3:** two v2 statements (the abstract's "every evolved arm fell below no culture" and §4.5's "discovery … was not
  tested") now contradict §4.6.

All three are text edits that need no new runs. Once M1–M3 are fixed (ideally with m1–m4 too) and the version line
is updated, v3 is ready to snapshot.
