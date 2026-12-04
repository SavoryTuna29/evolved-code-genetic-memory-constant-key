# Red-team review 2b (second and final pass) of paper 13, draft 3: "Genetic memory posing as an evolved message code"

Reviewer: independent red team. I read draft 3 against review 1b (`reviews/redteam1b_review.md`) and the responses
(`reviews/redteam1b_responses.md`). No simulator was run and nothing in `./repo` was modified.

## What I did

- **Reproduction.** I copied `repo/repro` and `repo/prereg` to `scratch/` and ran `reproduce_numbers.py` there.
  First I checked that the scorers, `mancheck.py` and `analysis/*.py` import no simulator; they only mention one in
  docstrings.
  - The script exits 0 and prints 604 lines, the same count as the shipped `numbers.txt`.
  - Every line is identical except 14 `C.sha.*.match` fields, which read `lf` instead of `raw` because this checkout
    has CRLF line endings. All 66 hash checks report `matches_registered: true`.
  - Every mancheck passed with 0 byte-identical pairs, and `U.OUTCOME` is "no code".
  - New in draft 3: `C.b37_d1_line_counts` = [68, 68] (n4) and `T.gene_vs_cult.*` are present.
- **Labels.** `label_check.py` (in this directory) resolves every bracketed label in `paper.md` against the
  regenerated output. **All 81 labels resolve.** I checked each quoted value, CI, seed count and rounding by hand,
  including the unlabelled values in the §4.1 table (sourced as [W.per_G.*]).
- **Code reading only.** I read e1b, e1c, e1d, e1f and e1g, `analysis/p13_v3.py` and `b38_score.py` to check the
  new §2 text and the T contrast.
- **Extra checks.** `rt2_check.py` (output in `rt2_check_out.txt`) works straight from the shipped batch 38 logs. It
  computes e8R − k0R for every G and reads the readout window from the logs' `gen` column.
- **Runner logs.** I tallied the run commits per batch:
  - b37: 42 jobs at 25d6bb2b;
  - b38: 3 at 4e0a277e, 73 at 178fdf31;
  - b39: 36 jobs across five commits;
  - b41: 54 at 4b8b2dbe.

  These match the provenance text.
- **References.** I web-searched every reference added in draft 3 (sources at the end).

**Bottom line.**
- The numbers are exact and every label resolves.
- The responses to M1–M3 are in the paper.
- The new post hoc contrast is computed correctly and labelled post hoc.
- The §2 text matches the code, and the §5 Bayes argument is correct in substance.
- One headline problem remains, in the title's last clause (A1).
- The other findings are wording, consistency of the RESULTS notes, one off-by-one, and one reference venue.

---

## MAJOR

### A1. The title's last clause is contradicted by the paper's own batch 38 data at slow change
**Location:** title (paper.md line 1 and README line 1): "… and here only a fixed shared code paid when the world
changed".

**Problem.** In batch 38 the world changes at every G, and at slow change the evolved arm pays against no culture:

| G | e8R − k0R | Seeds > 0 |
|---|---|---|
| 100 | +0.038 [+0.012, +0.066] | 21/30 |
| 200 | +0.226 [+0.194, +0.257] | 30/30 |

Source: `rt2_check_out.txt`, same bootstrap as the scorers. The paper's own numbers say the same:
- A_gene is +0.043 at G 100 and +0.244 at G 200 [W.per_G.gene.*].
- The abstract says the genetic prior "helps only at G ≥ 100".
- At G 200 the evolved arm is level with the fixed code (A_code +0.012 [W.per_G.code.200]; T.gene_vs_cult.200
  +0.030).

So the title, read as "paid = beat no culture", disagrees with the abstract and §4.1. The careful statement is in
§4.4: "fixed-code culture is the only channel that pays **at every rate**".

A defensible reading exists ("code" = the bits; what pays at G ≥ 100 is genetic memory, not a code). But a title
should not depend on that reading. The title clause was rewritten in response to M1, so this is new in draft 3.

**Fix (text only).** Change the clause to "… and here only a fixed shared code paid at every rate of world change",
or to "… paid under fast change". Make the same change in the README title.

---

## MINOR

### m1. The RESULTS notes still carry readings the paper has superseded (consistency, task 6)
The paper was corrected, but the dated RESULTS notes, which ship with it and are cited from it, still contain
readings that review 1b asked to change:

| File | Wording still present | Superseded by |
|---|---|---|
| `prereg/b38_RESULTS.md` | Heading: "the evolved bits **never** beat the genetic prior at any rate". Reading 2: "carry nothing beyond the genetic prior at any rate". | m4 changed this to "did not detectably beat" |
| `prereg/b38_RESULTS.md` | Reading 3: the trust collapse "is an architectural cost … Paper 13 should state it" | Paper §5 rejects this cost story |
| `prereg/b39_RESULTS.md` | Reading 3: the same superseded cost story | Paper §5 |
| `prereg/b39_RESULTS.md` | Reading 4: "an evolved encoder/decoder never becomes a code"; "Culture pays only through a fixed, shared code" | Unscoped (M1) |
| `prereg/b41_RESULTS.md` | Reading 3: the collapse "is therefore adaptive … discounting it is the best response" | Exactly the unqualified claim M2 asked to qualify ("given a decoder that cannot silence its output") |
| `prereg/b41_RESULTS.md` | "every R CI upper < 0.02" | n5 corrected this in the paper only |
| `prereg/b37_RESULTS.md` | Reading on P-5: "the lineage's own bits do slight harm … the decoder has evolved to tolerate its own lineage's bits" | The across-population inference m3 corrected in the paper |

**Fix.** Do not rewrite the dated records. Add one line at the top of each file, such as: "Readings superseded by
paper 13 draft 3 §§3.3, 4.1, 5 (red-team 1b M2, m3, m4); numbers unchanged." The b38 and b39 notes already carry
errata in this style.

### m2. Readout window off by one (§4.1; also the b39 and b41 RESULTS headers)
- **Paper:** "the readout window (generations 267–399) lies 67–199 generations into the second [epoch]".
- **Logs:** `gen` runs 0–399. The scorers take `rs[2*400//3:]`, i.e. generations **266–399** (134 generations).
  The window is therefore **66–199** generations into the second epoch. Redraws happen at g % G == 0, so the G 200
  epoch starts at 200.
- **Fix:** write 266–399 and 66–199, in §4.1 and in `b39_RESULTS.md` and `b41_RESULTS.md` ("R_late = generations
  267–399").
- No number changes.

### m3. §5: two causal sentences are stronger than the evidence (post hoc section)
- **"The arms fall below no culture because of both"** (rule-mean noise and item-prior noise). No arm separates the
  two channels.
  - The supporting evidence is indirect: batch 41's per-item weights lift the constant key from 0.664 to 0.708
    [U.cells.S_e8Fc.R, U.cells.S_e8FPc.R].
  - Fix: "plausibly both: batch 41's P arms, which can down-weight items, recover part of the gap".
- **"decoder mutation load prevents that"** (silencing the decoder). |D| is not logged, so this is untested.
  - The drift scale makes it plausible: SD 0.02 × √400 ≈ 0.4 per entry if unselected.
  - Fix: "plausibly prevents".
- §5 is labelled post hoc and carries the right qualifier, so this does not change any conclusion.

### m4. §5 Bayes argument: correct, with one unstated condition
I checked it against the code:
- The rule is w_f ~ N(0, 1) (`e1b.new_world`, sign × |N(0, 1)|).
- The no-culture prior has precision LAM0 = 1 at mean 0.
- The culture prior has precision exp(lt) at the decoded mean m.

If m is independent of w with variance σ², the calibrated precision is 1/(1 + σ²) < 1, so lowering lt is the Bayes
response. Under the floor, precision ≥ 1 around m does worse than N(0, 1), because E(m − w)² = 1 + σ² > 1. As a check,
e8Fc's lt of −1.71 implies precision 0.18, which fits σ² ≈ 4.5.

The unstated condition is that "must do worse" holds only when m carries essentially no information about w (and
|m| is not shrunk by D). At SO 0.51–0.52 that is very nearly true, but it is the premise, and the text should say so.

**Fix:** "… a floor at precision 1 must do worse than no culture when the decoded mean is uninformative (SO ≈ 0.5)".

### m5. §2 "No trust on the item channel" is not itself an asymmetry
- The fixed code's memo entries also enter at the constant weight C_MSG, with no trust gene (`e1b.encode`, `kc =
  C_MSG`).
- The real asymmetry is coverage and content:
  - the fixed code puts weight only on the few items it transmits, with informative ±DELTA·C_MSG values;
  - the evolved code puts weight C_MSG on all 64 items, including uninformative ones.
- In the same list, "founders start at D = 0 with a strong prior (precision 10)" sits under "decoder mutation load",
  but it is a separate point. It is also shared with the fixed code on the features that code covers (both start at
  lt = ln 10).
- **Fix:**
  - Reword the item bullet as "the item channel covers all 64 items at the constant weight C_MSG = 2, and no gene
    can discount it (both codes lack trust on memos; only the fixed code limits it to the items it sends)".
  - Make the founder prior its own short clause.

### m6. Reference error: Oliphant & Batali (1997)
- The publisher is UCSD's **Center for Research in Language** (CRL Newsletter 11(1), February 1997), not "Center
  for Research on Language".
- Every other added reference checks out as cited:
  - Chater et al. 2009, PNAS 106(4):1015–1020;
  - Kirby, Dowman & Griffiths 2007, PNAS 104(12):5241–5245;
  - Hinton & Nowlan 1987, Complex Systems 1:495–502;
  - Stephens 1991, Behav. Ecol. 2(1):77–89;
  - Dunlap & Stephens 2009, Proc. R. Soc. B 276:3201–3208. The paper correctly has Proc. R. Soc. B; review 1b's
    "PNAS" was wrong.
  - Wakano, Aoki & Feldman 2004, TPB 66:249–258;
  - Enquist, Eriksson & Ghirlanda 2007, Am. Anthropol. 109(4):727–734;
  - Hurford 1989, Lingua 77:187–222;
  - Cangelosi & Parisi 1998, Connection Science 10(2):83–97;
  - Floreano et al. 2007, Curr. Biol. 17:514–519;
  - Nowak & Krakauer 1999, PNAS 96:8028–8033;
  - Skyrms 2010, OUP.
- **Optional:** add issue numbers where the other entries have them: Hurford 77(2), Nowak & Krakauer 96(14),
  Dunlap & Stephens 276(1670).

---

## NITS

- **n1 (provenance, M3).** "The only differences in the batch 38 run commit are two new files (e1f_ratchet.py and
  b39_score.py)".
  - Batch 39 was frozen (3482329, 12:35:10) between batch 38's freeze and the 12:36:31 re-sync to 178fdf31. The
    diff 4e0a277..178fdf31 therefore almost certainly also contains batch 39's prereg, hash file and mancheck spec.
  - Write "the only code differences …".
  - The git-diff certification itself cannot be checked from this repository (the research repository is private).
    It is consistent with everything that can be checked: hashes, per-run CRCs, and the cmp-identical reuse check.
- **n2 (README).** "deviation notes (batches 29 and 37)": batches 38 and 39 now also carry deviation entries in their
  RESULTS notes.
- **n3 (§3.3).** "The bits act as a lineage key, not as content." P-4 shows that the bits are not needed at all. The
  b37 RESULTS note itself says "not needed as an index either". "Key" suggests access. A more exact phrase is "the
  decoder is tuned to its own lineage's bits (foreign bits harm it, P-5), but the bits carry nothing the genes lack".
- **n4 (§5, response m5).** The responses say "LT0 is named", but §5 writes "ln 10 ≈ 2.3" without naming LT0. That
  is fine as derived arithmetic; just make the response match.
- **n5 (§8, optional).** Review 1b also suggested Christiansen, Reali & Chater (2011) and Waddington, and the GECCO
  2021 and Sci Rep 2016 works listed in `prereg/G25_paper13.md`. Their omission is acceptable; §8's "within our
  reading" covers it.

---

## Response-by-response check (task 1)

| Item | Status | Note |
|---|---|---|
| M1 scope / architecture / positive control | **Fixed** | Title scoped to "this decoder family"; §2 lists the asymmetries; abstract, §4.4 and §7 state that no positive control was run; §4.1 uses A_bits ≈ 0 against the frame objection. The rewritten title adds A1. |
| M2 trust collapse | **Fixed in paper; partly elsewhere** | The abstract and §5 are qualified; the memo channel, the Bayes argument and the neutral-below-0 point are added. `b41_RESULTS.md` reading 3 still says "best response" without the qualifier (m1). |
| M3 run commits | **Fixed (disclosed)** | Provenance box, b37 addendum, b38/b39 deviation lines. The certification cannot be verified externally; wording nit n1. |
| m1 sign memory only | Fixed | §2, §4.3 and §7. Matches e1f/e1g: magnitudes, q and memo weights stay heritable. |
| m2 SO definitions | Fixed | §4.2. Matches the code (`sent = out` for frame arms; `cov = mm > 0`). The ≈0.75 bound is right because mutated D is never exactly 0. |
| m3 across-population | Fixed in paper | Still in b37 RESULTS (m1); "lineage key" wording, n3. |
| m4 "did not detectably beat", windows, T contrast | Fixed, with one error | Window off by one (m2); b38 RESULTS heading not updated (m1). |
| m5 numbers and labels | Fixed | −0.311 and the +0.026 erratum verified; the new labels resolve; `.*` used. |
| m6 related work, Lowe framing | Fixed | §6 credits message ablation and narrows the claim fairly. One venue slip (m6 above). |
| m7 draft 1 wording | Fixed | |
| m8 §7 handicaps | Fixed | Includes the magnitude leak. |
| n1–n6 | Fixed or noted | n4: `C.b37_d1_line_counts` [68, 68] present. n5: fixed in paper, not in b41 RESULTS. |

## Claims at stated strength (task 2)

- **The abstract, §4.4, §5 and §7 are now consistently scoped:**
  - this decoder family (linear sign code, k ≤ 16, 400 generations);
  - no positive control, so "not found" and "not worth finding" are not separated;
  - §5 is post hoc;
  - §4.3's leak reading is marked post hoc.
- **"Every evolved arm fell below no culture" (abstract) is correctly limited to frame arms.** I checked all 30
  frame cells against k0/k0R: every one is below.
- **Nothing is under-claimed.** The cautionary half (batch 37) is stated at full strength, which the data support:
  - constant key ≥ bits (4/30 seeds);
  - equal decoded sign accuracy;
  - reversal under redraw.
- **The only internal inconsistency is A1** (title against abstract and §4.1 at G ≥ 100).

## New text against the code (task 3)

- **§2 asymmetries.**
  - Full coverage: `evo_decode` sets `mm = 1` and `kc = C_MSG` on all items. Correct.
  - Constant item weight: correct, but not an asymmetry as worded (m5).
  - Mutation load: SD_D 0.02 on all Z × k entries per birth. Correct.
  - Founder prior: D = 0 with lt = LT0 = ln 10, so precision 10 at mean 0. Correct.
- **Frame.** s ∈ {±1}^80 is drawn per birth (seed + 6060). The sender encodes s ⊙ z; the decoded u is mapped back
  as s ⊙ u, so a constant key gives a random sign with heritable |u_f|.
- **P and L.** P: precision exp(lt + q_f), memo weight C_MSG·exp(q_{F+i}), SD_Q 0.05, seed + 7070. L: max(lt, 0).
- **"Sign memory only" is accurate.** The frozen e1f docstring still says "the decoder genes cannot store the
  world". That is a frozen file, so leave it; the paper is right.
- **T.gene_vs_cult.**
  - Uses the same cells as `b38_score.py`, including batch 37's k8R at G 10 and batch 38's e8Rc at every G.
  - Uses the same last-third window and the same bootstrap (B 10000, seed 12345, paired over the 30 tags).
  - Its means equal A_gene − A_cult at every G (for example G 100: 0.043 − 0.184 = −0.141).
  - It is labelled "post hoc" in §4.1, in the script docstring and in the `reproduce_numbers.py` header.
  - Correct.
- **§5 Bayes argument.** Correct; it needs the stated premise (m4).

## Verdict

**One item is MATERIAL, and it is a text fix: A1.**
- **The problem:** the title's last clause, "here only a fixed shared code paid when the world changed", contradicts
  the paper's own abstract and batch 38 results, where the evolved arm beats no culture at G 100 and G 200.
- **The fix:** change it, in paper.md and the README, to "… paid at every rate of world change", matching §4.4.

The minor items are quick and should go in the same pass, especially m1 and m2:
- **m1:** one-line superseded notes at the top of the RESULTS files.
- **m2:** the window is gens 266–399, not 267–399.

**Snapshot.** With A1 fixed, draft 3 is ready to snapshot for publication. No new runs are needed.
- The numbers reproduce exactly and every label resolves.
- The pre-registered verdicts stand.
- The responses to review 1b are substantively implemented.
- The claims are scoped to what was tested.

---

Helper files in this directory: `label_check.py` (label resolver), `rt2_check.py` and `rt2_check_out.txt` (e8R − k0R
per G and the readout window, from the shipped logs), and `scratch/numbers_rerun.txt` (regenerated output).

Sources consulted for reference checks:
- [Dunlap & Stephens 2009 (UMSL record)](https://profiles.umsl.edu/en/publications/components-of-change-in-the-evolution-of-learning-and-unlearned-p/)
- [Wakano, Aoki & Feldman 2004 (author research page)](https://joewakano.sakura.ne.jp/research/)
- [Floreano et al. 2007 (EPFL Infoscience)](https://infoscience.epfl.ch/record/99661)
- [Enquist, Eriksson & Ghirlanda 2007 (Scilit)](https://scilit.com/publications/66ce8fffbf70fc53bbe5bfa2ccce0b73)
- [Hurford 1989 (Scilit)](https://scilit.com/publications/5e0e5d2ecb99da5f642d5538e760e90d)
- [Cangelosi & Parisi 1998 (Scilit)](https://scilit.com/publications/87413a66c4773b44e38a466a609f21d4)
- [Stephens 1991 (Scilit)](https://scilit.com/publications/7d28cead326d5918284edc783fad0111)
- [Kirby, Dowman & Griffiths 2007 (PMC1829293)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1829293)
- [Chater, Reali & Christiansen 2009 (PMC2633574)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2633574)
- [Oliphant & Batali 1997 (CRL Newsletter 11-1)](https://crl.ucsd.edu/newsletter/11-1)
- [Hinton & Nowlan 1987 (Complex Systems)](https://www.complex-systems.com/?p=1656)
- [Nowak & Krakauer 1999 (cited in PMC1692897)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1692897)
