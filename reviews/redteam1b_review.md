# Red-team review 1b of paper 13, draft 2: "Genetic memory posing as an evolved message code"

Reviewer: independent red team (first of two fresh reviews of draft 2). I reviewed draft 2 on its own terms and read
`reviews/redteam1_review.md` for context only.

## What I did (no simulator was run)

- I copied `repro/` and `prereg/` to a scratch directory and re-ran `reproduce_numbers.py` there (it runs the frozen
  scorers, `mancheck.py` and `analysis/*.py`). It exits 0. All 596 output lines match the shipped
  `repro/numbers.txt` exactly, except the `C.sha.*.match` field. That field reads `lf` instead of `raw` because my
  Windows checkout has CRLF line endings. Every hash still matches its registered value.
- `label_check.py` (in this directory) resolves every bracketed label in `paper.md` against the regenerated
  `numbers.json`. All 74 labels resolve. I checked each quoted value and its rounding by hand (see m5).
- `rt_check.py` (in this directory; output in `rt_check_out.txt`) works straight from the `runs/j2live` logs:
  - It re-derives batch 41 with my own reader and a different bootstrap (seed 2026, B 20000). Every P-1..P-6
    verdict and the OUTCOME "no code" come out the same. Every SO CI upper bound is ≤ 0.521. Every R CI upper bound
    is ≤ −0.003. P-5 gives Q = 0.922 [0.877, 0.966].
  - It checks that all 30 frame-arm cells (batches 39 and 41, every world) lie below no culture: 0–5 of 30 seeds
    are positive in each.
  - It computes batch 38 contrasts the paper does not report: e8Rc − k8R per G, and SO by G.
  - It checks that every run's `config.json` `code_crc32` matches the shipped simulator. One CRC per simulator, all
    match the CRLF form, and all runs are complete at 400 generations.
- The batch 38 reuse check holds: `e1e_e8R_g10_b38chk_0` is cmp-identical to `e1d_e8R_b37_0` for both `log.csv`
  and `transfer.csv`.
- I read e1b, e1c, e1d, e1e (wrapper), e1f, e1g, the batch 37/38/39/41 preregs, their RESULTS files and the runner
  logs.

**Bottom line.** The numbers are sound and reproducible, and batch 41's verdict is re-derived correctly. The
cautionary half (batch 37) is well supported. The problems are in interpretation and disclosure:
1. The general half's "no code evolves", the title, and the claim that "every evolved arm falls below no culture"
   are read as facts about evolution. They are largely produced by fixed features of the e1c decoder
   architecture, which the paper does not describe.
2. Several batches ran at git commits other than their freeze commits. This is not disclosed.

---

## MAJOR

### M1. "No code evolves" is not tested against a positive control, and the decoder architecture handicaps any evolved code; title, abstract and §4.4 overreach
**Location:** title; abstract sentences 5–6; §2 "Why the frame (F) blocks genetic memory"; §4.2; §4.4; §7.

**Problem.** The paper reads batches 39 and 41 as "with genetic memory blocked, no code evolves". Two readings are
possible:
- (a) evolution fails to find a code that would pay;
- (b) no code within this encoder/decoder family pays enough to be selected.

No arm separates the two, and the architecture pushes toward (b) for reasons that have nothing to do with the frame:
- **It cannot stay silent on any feature.** `evo_decode` (e1c) and the frame branch of e1f/e1g set `mm = 1` on all
  16 rule features and `kc = C_MSG` (= 2) on all 64 items. The evolved decoder always sends a prior on every
  feature and every item. The fixed code covers only the features it actually transmits (`rule_code` returns `mm`
  for the covered features only), and uncovered features keep the no-culture prior N(0, 1). An evolved code that
  carried 8 perfect signs would still have to push 8 rule features and 64 item priors that hold no information.
- **The item-prior channel has no trust gene.** In e1c/e1d/e1f the memo prior weight is the constant C_MSG. The
  trust gene lt scales only the rule prior (`B.decode`). Whatever drift accumulates in the 64 × k memo rows of D
  goes straight into every item's value estimate, and lt cannot reduce it. Only per-item q in arm P can.
- **Mutation load.** D mutates with SD 0.02 on 80 × k genes per birth, so it random-walks unless selection holds it
  back. Founders start with D = 0 and lt = ln 10, which already means a strong prior at mean 0 (precision 10) on
  every feature, plus item priors at 0. That is worse than k0 from generation 0.
- **The frame was never tested with a code known to work.** `k8F` is rejected by construction (b39 prereg). No arm
  seeds the evolved architecture with a hand-built sign-equivariant code (bit j = sign of feature j, D = the
  matching diagonal) under F. Without it we do not know whether such a code would even beat its constant-key twin
  and k0. If it would not, "no code evolves" is close to built in. If it would, the negative concerns search or
  selection and needs that framing.

**Evidence.**
- Code: e1c `evo_decode` (`mm[:] = 1.0`, `kc[:] = C_MSG`); e1f lines with `out["mm"][:] = 1.0;
  out["kc"][:] = C.C_MSG`; e1b `decode` (lt applies only to `mm > 0` rule entries); e1b `encode` (the fixed code
  sets `mm` only on covered features).
- Data: every frame arm, including the constant-key arms, which carry no information by construction, sits 0.03–0.19
  below k0 (rt_check). The cost is shared by bits and constant key, so it is architectural, not about the code.
- Without the frame there is a cleaner negative that the paper underuses: batch 38's A_bits is about 0 at every G
  from 2 to 200. Under redraw and without the frame, dense world-general codes are allowed, and still nothing
  evolves. That is the best evidence against the objection "the frame made coding harder". It should be stated as
  such.

**Fix (text; no new batch is required to make the paper honest).**
- Scope the title. For example: "… and no code evolved in this decoder family when genes could not store the world …".
  "Only a fixed shared code pays" compares one hand design with one evolved family; say "here, only the fixed
  shared code paid".
- In §2, state the three architectural asymmetries: full coverage, a constant memo weight, and decoder mutation
  load.
- In §4.4 and §7, state that no positive control (a seeded working code under F) was run. Say the negative
  therefore cannot separate "not found" from "not worth finding".
- Optionally, register a later batch with seeded-code arms (e8F seeded diagonal vs its c twin).

### M2. §5 and the abstract over-read the trust collapse; the stated mechanism leaves out the memo channel, and the batch 41 P-6 and L observations carry less information than claimed
**Location:** abstract ("so the collapse of trust is the right response to a near-noise message"); §5 "Why this costs
fitness" and "Reading (post hoc)"; §4.3 trust-floor bullet; b41 RESULTS reading 3.

**Problem.**
- **The claim is a near-tautology.** If the decoded rule mean is noise with variance σ² that the decoder cannot
  set to zero, the best prior precision is 1/(1 + σ²) < 1. Lowering lt below 0 is the Bayes response by
  construction, and a floor of precision ≥ 1 around a noisy mean must do worse than the no-culture prior. P-6
  (prior 0.70) was close to guaranteed to fail once SO ≈ 0.5. Its reversal adds little beyond that.
- **The "right response" holds only given the architecture.** A response that actually suits a near-noise message
  is "decoder output → 0", which the D mutation load prevents (M1). Calling the collapse "the right response"
  without that qualifier invites the reading that the system behaves optimally.
- **"Under the floor the gene keeps drifting below 0 … selection does not push it back up" is uninformative.**
  Under L the phenotype is max(lt, 0). Below 0 the gene has no effect, so drift is neutral and selection has
  nothing to push on. This is a consequence of the design, not evidence.
- **"The arms fall below no culture because the decoder adds noise to the prior" leaves out half the noise.** It
  omits the 64 item priors with constant weight 2, which lt cannot discount (M1). Per-feature P gives per-item
  weights `C_MSG·exp(q_{F+i})`. That is a likely reason P helps both e8FP and e8FPc in the static world. The paper
  attributes the gain only to rule-feature trust.

**Fix.**
- Drop the "right response" clause from the abstract, or qualify it: "given a decoder whose output cannot be
  silenced".
- In §5, describe the memo channel. Delete the "selection does not push it back up" sentence or explain that the
  gene is neutral below 0.
- Keep §5 clearly post hoc, as it is now.

### M3. Batches 38 and 39 ran at commits other than the freeze commits; this is undisclosed and contradicts "No deviations"
**Location:** paper provenance box (freeze table and "Deviations"); `prereg/b38_RESULTS.md` and `b39_RESULTS.md`
("No deviations").

**Evidence (runner logs, `start … commit`):**

| Batch | Freeze commit | Commits the jobs ran at |
|---|---|---|
| 37 | 5879dda | all 42 jobs at 25d6bb2b |
| 38 | 4e0a277 | 3 jobs at 4e0a277e, then 73 at 178fdf31 (re-synced at 12:36:31, mid-batch) |
| 39 | 3482329 | 36 jobs across five commits: 178fdf31 ×1, 1b376b22 ×1, 250c5dae ×6, 11134974 ×4, 0d3386e4 ×24 (none is 3482329) |
| 41 | 4b8b2db | 4b8b2dbe throughout (clean) |

**Why it matters.**
- The batch 29 deviation (jobs on a later simulator file) was declared, so the authors treat this kind of event as
  disclosure-worthy.
- `config.json`'s `code_crc32` covers only the entry-point file. For batch 38 that is the thin wrapper e1e, which
  imports e1d/e1c/e1b. The CRC therefore does not prove the imported modules were unchanged.
- In mitigation:
  - the shipped e1b–e1g match their registered hashes;
  - the per-run CRCs match the shipped entry files;
  - batch 38's reuse check, run at 4e0a277e, is cmp-identical to batch 37.

  So the risk of a real change is low, but it is unverified.

**Fix.**
- Add a deviation entry for batches 37 (commit only), 38 and 39.
- From the private repository, state that `git diff <freeze>..<run commit> -- e1b_ratchet.py e1c_ratchet.py
  e1d_ratchet.py e1e_ratchet.py e1f_ratchet.py` is empty for every run commit, and ship the per-job commit list.
- Correct "No deviations" in the RESULTS notes.

---

## MINOR

### m1. The frame blocks sign memory, not all genetic memory (§2, §4.2, §4.3)
- Under F the decoded mean of a feature has a random sign, but its magnitude |u_f| and (in P) its precision
  exp(lt + q_f) and memo weight remain heritable and unaffected by the frame. Genes can still store which
  features or items are small or unreliable, so they can shrink them hard.
- The data fit such a leak: per-feature precision helps the constant key in a static world (e8FPc − e8Fc ≈ +0.044)
  but costs under change (G 10 e8FPc 0.631 vs e8Fc 0.648). `b41_RESULTS.md` reading 4 says this ("a per-feature
  genetic prior leaking past the frame"); the paper does not.
- It does not affect the CODE contrasts, because both twins get the leak. But §2's "the decoder genes cannot store
  the world" and "its mean is zero" should say "cannot store the rule's signs". Bring the leak sentence into §4.3.

### m2. The sign accuracies compared in §4.2 and §3.3 are not like-for-like
- In frame arms, `sign_ok` is read on what the child receives, through the mutated child decoder (`sent = out`). In
  non-frame evolved arms it is read on each agent's own bits through its own decoder.
- For the fixed code it is computed only over covered features (`cov = mm > 0`). For evolved codes it is over all
  16 features.
- So "52% with the bits … 80% with the fixed code" compares an all-feature accuracy with an accuracy over the
  transmitted features only. A perfect 8-sign evolved code would score at most about 0.75 on this metric.
- Fix: state the definitions in §4.2, or compare accuracy over the same features. This also shows that the CODE
  threshold SO ≥ 0.60 is reachable at k 8, which is reassuring and worth one sentence.

### m3. §3.3: "the lineage's bits do slight harm" is an across-population inference
- e8 and e8c are separately evolved populations. P-4 (−0.040) shows that a population evolving with a constant key
  does slightly better. It does not show that removing the bits from the e8 population would help.
- P-5 (foreign bits harm by −0.39) shows that the e8 decoders DO respond to their bits, which supports the "key"
  reading in §1 rather than "nothing at all".
- Fix: rephrase to "evolving with the bits is slightly worse than evolving with a constant key". Add that the bits
  act as a lineage key (the decoder responds to them), not as content.

### m4. Batch 38: "never beat" should read "no detectable advantage"; describe the window caveats
- A_bits at G 50 is +0.033 [−0.003, +0.069] (one-sided p = 0.035, 16/30). At G ≥ 50 the CIs are about ±0.04, so
  an effect of that size cannot be excluded. "The evolved bits never beat the constant key at any rate" (abstract)
  should read "did not detectably beat".
- With 400 generations:
  - G 200 has two epochs, and the readout window (gens 267–399) lies 67–199 generations into the second.
  - G 100's window contains a redraw (at 300).

  The step-like A_gene curve (flat about −0.1 up to G 50, then +0.04 and +0.24) is poorly summarised by a "slope
  on log2 G". The P-1 HIT is driven by G 100 and 200. Add one sentence.
- I computed the unreported e8Rc − k8R contrast. Fixed culture beats the genetic prior up to G 100 (G 100: −0.141
  [−0.179, −0.100]). At G 200 they are level: +0.031 [−0.005, +0.067]. This supports the text and could be
  labelled.

### m5. Number and rounding checks
- §4.2 P-5: "−0.312" should be **−0.311**: `Z.contrasts.P-5 e8F-k8` mean = −0.31146. The same error is in
  `b39_RESULTS.md`.
- `b38_RESULTS.md` P-4 gives the A_cult slope as +0.027; the scorer gives 0.02647, i.e. +0.026. The paper is
  correct; the RESULTS file is not.
- Some numbers are unlabelled:
  - abstract "+0.23 to +0.32 at k = 8": the batch 25 member is e8 − k8 ≈ +0.249, from `X.gains` (dR 0.457 − 0.208),
    not a registered contrast;
  - §4.1 "+0.018, 30/30 seeds" (`W.per_G.cult.2`);
  - §4.2 "+0.50 … to −0.07";
  - §5 "starting value (2.3)" (= ln 10, LT0).

  Add labels, or point to the section that carries them.
- Labels `W.slopes.gene`, `W.slopes.cult`, `W.slopes.bits` and `X.b29_d1_identical` are prefixes of the flattened
  keys (`.slope`, `.ci`, `.all`). Use `.*` for consistency with the other wildcard labels.
- Every other quoted value and CI matches `numbers.txt` at the stated precision.

### m6. Related work is missing directly relevant literatures, and the §6/§8 novelty framing of Lowe et al. is unfair
- **Lowe et al. 2019** do not recommend only sender-swap. They propose message ablation and intervention
  (positive-listening, causal influence of communication). The constant key is in effect a message ablation, i.e.
  replacing the message with a constant. The paper's contribution is narrower and real: in a heritable-decoder
  setting, the ablated receiver must be allowed to evolve under the ablation, and the ablation tests genetic memory,
  not just listening. Rephrase §6 ("the standard sender-swap control (Lowe et al.) does not") and §8 accordingly.
- **Genes vs. a moving target (directly the batch 38 pattern):**
  - Chater, Reali & Christiansen (2009, PNAS 106:1015): genes cannot track arbitrary, fast-changing conventions;
  - Kirby, Dowman & Griffiths (2007, PNAS): innateness and culture;
  - Christiansen, Reali & Chater (2011).
- **Baldwin effect / genetic assimilation:**
  - Hinton & Nowlan (1987);
  - Waddington.

  "Genetic memory posing as a code" is a form of assimilation of what culture carried.
- **Learning vs fixed behaviour under environmental change:**
  - Stephens (1991);
  - Dunlap & Stephens (2009, PNAS), experimental;
  - Wakano, Aoki & Feldman (2004);
  - Enquist, Eriksson & Ghirlanda (2007, critical social learning / Rogers' paradox).
- **Evolved signalling with heritable (innate) senders and receivers:**
  - Hurford (1989);
  - Oliphant & Batali (1997);
  - Nowak & Krakauer (1999, PNAS);
  - Cangelosi & Parisi (1998);
  - Floreano et al. (2007, Curr. Biol.);
  - the GECCO 2021 / Sci Rep 2016 works already listed in `G25_paper13.md` but dropped from §8.
- The two "we found no …" novelty statements in §8 are acceptable as "within our reading". They should cite the
  classic moving-target literature, so the rate-sweep result is framed as a replication of a known pattern
  (A_gene, A_cult) plus a new control (A_bits), not as a gap.

### m7. Residual draft 1 wording
- §3.1: "An evolved code works: the stage 1 gate passed" and the §3.1 heading "the evolved code beats the fixed
  code" still use draft 1's vocabulary. Write "the evolved encoder/decoder trained" and "beat the fixed code on
  reward".
- Elsewhere the reversal is handled consistently. The title, abstract, §1–§9 and README agree on the new reading,
  and §3.2 explicitly re-reads batch 30.

### m8. §7: "the frame makes coding harder in one specific way" understates it
List the other handicaps from M1 and m1:
- full coverage;
- the constant memo weight;
- decoder mutation load;
- the magnitude leak.

---

## NITS

- **n1.** The README lists `paper.pdf`; no PDF is shipped.
- **n2.** The prereg headers give "written from" times equal to or one second before the freeze commit (b37
  10:47:35 vs 10:47:36; b39 12:35:10 vs 12:35:10). These are evidently stamps, not writing start times. Call them
  "freeze stamp". The freeze commits are in a non-public repository, so readers can check "frozen before runs" only
  against the runner logs, which do agree: first scored jobs start after each freeze. Say so.
- **n3.** Batch 38's smoke used a scored tag (_b37s00) at 210 generations, and the "all HIT" verdict line was seen
  before freezing (disclosed). The bias went against the authors (P-2 and P-3 missed), but avoid scored tags in
  smoke runs.
- **n4.** `reproduce_numbers.py` computes `C.b37_d1_changed_lines` with `zip`, so an added or removed line would not
  be reported. Also compare line counts.
- **n5.** §4.3 "every R CI upper bound is below 0.02": they are in fact all below −0.002. "All R contrasts are
  negative" is stronger and true.
- **n6.** The paper refers to deviations D1/D2 and frozen paths as `designs/…`, while the shipped directory is
  `prereg/`. Add one line mapping the two.

---

## Answers to the specific questions

1. **Core claims.**
   - (a) **Supported.** Constant key ≥ bits (−0.040, 4/30), equal SO (0.765 vs 0.759, difference −0.006
     [−0.037, +0.026]), and the advantage vanishes under redraw. Fix the wording in m3.
   - (b) **Supported as "no detectable"**, with the window caveats in m4.
   - (c) **Supported as a statement about this architecture**, not about evolution (M1).
   - (d) **The verdict reproduces exactly.** The OUTCOME "no code" follows the prereg rule. The prereg's own
     reading ("holds for this encoder/decoder family … not explained by the single precision") is what the paper
     must keep. The title and abstract go further.
2. **Controls.**
   - Mode c is the genes through the same decoder, but evolved in a separate population (m3).
   - F blocks sign memory, not magnitude or precision memory (m1).
   - F does not obviously make linear codes much harder. By a back-of-envelope argument (not simulated), a dense
     random sign code read by a linear decoder gives roughly the same per-feature signal, about √(k/Z), with or
     without the frame. The bias toward "no code" comes mainly from the decoder architecture and the
     missing positive control (M1).
   - P and L are implemented as §4.3 says: q per input with SD 0.05 from stream seed + 7070, the memo weights
     included; L uses max(lt, 0) and stores lt unclamped. But L cannot remove the cost of a noisy mean (M2).
   - Pairing is correct: the same tags _b37s00..29, all on msi, and the comparators are the right batch 37/38/39
     cells. The G 10 reuse check is verified. The one exception is the commit issue in M3.
3. **Prereg adherence.**
   - Predictions, tests, Holm procedures and outcome rules in batches 37, 38, 39 and 41 match the frozen documents
     and scorers. Hashes verify. Batch 37's reading goes beyond its registered branch, but this is labelled and
     justified by P-4.
   - Undisclosed: the run-commit drift (M3).
4. **Post hoc material.** §5 is labelled post hoc. The "right response" reading is over-stated (M2), and the
   §4.3 "post hoc" bullet is labelled correctly.
5. **Consistency and labels.** Labels and numbers are consistent apart from m5 (one rounding error) and the
   unlabelled numbers. Little draft 1 residue remains (m7).
6. **Related work.** It is materially incomplete (m6). The novelty claim is fair only once narrowed.

## Verdict

**Yes, there are MATERIAL items to fix before a second red team. None of them requires new runs.**

- **M1:** scope the title, abstract and §4.4 to this decoder family. Describe the architectural asymmetries (full
  coverage, the constant memo weight, decoder mutation load). State that no positive control exists.
- **M2:** remove or qualify "the collapse of trust is the right response". Add the memo channel to the §5
  mechanism. Drop the uninformative "selection does not push it back up" sentence.
- **M3:** disclose that batches 37–39 ran at non-freeze commits, and certify from the private repo that the
  simulator files did not change. Correct "No deviations".

The minor items, especially m1, m2 and m6, should be fixed in the same pass. The empirical core (reproducibility,
the batch 37 control, the batch 41 verdict) holds up, and I found no number error beyond m5.

Sources consulted for related-work checks:
- [Lowe et al. 2019, arXiv 1903.05168](https://arxiv.org/abs/1903.05168v1)
- [Chater, Reali & Christiansen 2009, PNAS (PMC2633574)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2633574)
