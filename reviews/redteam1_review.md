# Red-team review (first pass): paper 13, "An evolved message code beats a hand-designed one through a narrow channel…"

Reviewer: independent red team, first pass. Date: 2026-12-03.
Scope: `repo/paper.md`, `repo/prereg/*`, `repo/repro/*`. No simulator was run. All analysis used the shipped CSV/JSON.

**Helper scripts** (in this directory; none imports the authors' scorers):
- `rederive.py`: independent re-derivation of every registered number.
- `early.py`: early-generation R, R5 and lt per arm.
- `slopes.py`: whether the runs had converged in the scoring window.
- `r5.py`: late newborn reward (R5, TR5) per arm.

Run each as `python <script> repo/repro/runs/j2live`.

`reproduce_numbers.py` was also run, from a scratch copy of `repro/`. It reproduces `numbers.txt` exactly, except the hash-match mode noted in n3.

---

## 0. Summary of the checks

| Check | Result |
|---|---|
| Registered hashes (all three batches) | All match, in raw or LF-normalised form. |
| Batch 25 gate | +0.4283 [+0.3868, +0.4649], n 6, PASS. Exact match. |
| Batch 25 P-1..P-3 and cells, including RL and the undefined-RL handling | Exact match. Undefined RL: e64 `_b25s03` and `_b25s14`, dropped, so P-1 has n = 28. |
| Matched-k RL table and gains (`X.*`) | Exact match. |
| Batch 29 P-1..P-4 and cells | Means and counts match exactly. CIs agree to ±0.001; the authors' scorer reuses one bootstrap stream across contrasts. |
| Batch 30 P-1..P-4, shuffled vs k0, cells | Means and counts match exactly. CIs agree to ±0.001. |
| D1 re-run | Done as registered (see 2.1). log.csv and transfer.csv are byte-identical (`cmp`). |
| Labels | Every bracketed label exists in `numbers.txt` and supports its number. A few numbers are unlabelled (m6). |
| References | All six exist, with correct authors, years and venues. Page ranges are missing for four (n5). |

**There are no numerical mismatches.** Every problem below concerns design, interpretation or reporting.

---

## MAJOR

### M1. The evolved arms have a wide genetic channel from parent to child that the fixed arms lack. "Beats a hand-designed one through a narrow channel" is therefore not a like-for-like comparison, and the most likely mechanism is an evolved prior that the bits merely index.

**Location:** title; Abstract ("Reading"); §2 "The evolved code"; §3 "unregistered finding"; §4; §6.

**Problem: what the code does.**
- In `e1c_ratchet.py` (lines 85–89 and 110–111), the child inherits `D[par]` and `E[par]` from the same tournament parent whose bits it decodes.
- The decoder holds 80 × k real-valued genes, and its output `u = D·bits` is used directly as the rule prior and the item priors.
- The world never changes. `w` and the training map `(X, v)` are drawn once per seed (lines 66–67) and stay fixed for all agents in all 400 generations. The transfer maps share the same `w`.
- So the decoder genes can store the rule and the item values of the training map, and the k bits need only act as a lineage-consistent key.
- With k = 4, the decoded prior can take at most 2⁴ = 16 values, and **every one of those values is a genetically stored vector**.
- The fixed arms (`k<k>`) have no such store. Their only genes are `p` and `lt`, and all content must come through the k bits.

**Evidence from the shipped data** (`r5.py`; late means over gens ≥ 266, batch 25):

| arm | newborn R5 (first 5 trials) | transfer TR5 |
|---|---|---|
| k0 | 0.233 | 0.303 |
| k4 (4 bits, fixed) | 0.569 | 0.564 |
| k16 (16 bits, fixed) | 1.029 | 0.939 |
| k64 (64 bits, fixed) | 1.222 | 1.107 |
| **e4 (4 bits, evolved)** | **1.174** | **0.996** |
| e8 | 1.176 | 0.990 |
| e16 | 1.137 | 0.901 |
| e64 | 0.936 | 0.779 |

- **Newborns are nearly as good as the 64-bit code.** A 4-bit evolved message gives newborns 96% of the reward the 64-bit fixed message gives (1.174 vs 1.222). It beats a 16-bit fixed message (1.03), which carries 4 times as many bits of learned content.
  - Four sign bits cannot carry that much learned information about 16 continuous rule weights and 64 item values.
  - The content must be in the inherited decoder.
- **Performance does not grow with width.** Evolved performance is flat or falling as k grows: R is 1.20, 1.19, 1.16 and 0.96 at k = 4, 8, 16 and 64.
  - A bandwidth-limited cultural channel should improve with k, as the fixed code does (R 0.87 → 1.21).
  - A genetically stored prior with a lineage key, whose mutational load rises with k (see M3), predicts exactly the flat-then-falling pattern seen.
- **Batches 29 and 30 show the same pattern.** For example, in batch 29 e4 has R5 1.17, while k8 has 0.76.

**Consequences.**
- The headline comparison is a k-bit cultural channel against a k-bit channel plus 160k inherited genes, in a static world that genes can memorise.
- "Through a narrow channel" and "bandwidth-limited" do not describe the evolved arms.
- The paper also never states that the world is static across generations.

**Fix.**
- Add a control that separates genetic from cultural content, for example:
  - a "constant key" arm: the child decodes a fixed bit vector, or the parent's encoder applied to a naïve z;
  - a re-drawn world: `w` and/or the training map change every G generations;
  - a report of how much of the decoded prior's variance comes from the bits (decoder output across all 2^k bit patterns, compared with across lineages).
- Until then:
  - retitle;
  - drop "through a narrow channel";
  - describe the evolved arms as "a k-bit key plus an inherited 80 × k decoder";
  - state in §2 that the world is static.

### M2. Batch 30 does not show "lineage-specific information". The shuffled arm changes more than the message source, and what the data support is lineage-specific *code*.

**Location:** Abstract ("Its advantage comes from lineage-specific information, not from a learned prior"); §2 shuffled control ("keeps the bit statistics and the decoder's evolution"); §5 final bullets.

**Problem 1: the information is not lineage-specific.** Every agent learns about the **same** `w` and the **same** training map (M1). Nothing is specific to a lineage's life history except which E/D pair it carries. "Knowledge acquired in the lineage's own life history" (§5) is about a world shared by the whole population.

**Problem 2: the shuffled arm changes at least four things besides the source of the bits.**
1. **The sender is no longer selected.** In e<k>, the sender is the best-of-3 tournament winner; in e<k>s, it is a uniformly random adult. Part of e − es could come from sender quality.
2. **Selection on the encoder is removed.** An adult's encoder no longer affects its own offspring's reward, so encoders drift under no selection. "Keeps the bit statistics" is therefore false. The late encoder structure differs (`rederive.py`):
   - rule_share: e4 0.214 vs e4s 0.347; e64 0.258 vs e64s 0.107;
   - decoded sign_ok: e4 0.750 vs e4s 0.589.
3. **The decoder evolves under different selection**, and the trust gene goes the other way (`early.py`). By gen 399, lt is:
   - +3.43 (e4) vs −0.26 (e4s);
   - −0.63 (e8s);
   - −2.23 (e64s).

   The shuffled populations evolve to ignore messages.
4. **The transfer test measures a different object.** For evolved arms, TR uses each agent's *own* bits through its *own* decoder (line 88). In e<k>s, that is not the message children receive. So P-3/P-4 compare transfer of a self-decoded message in e<k> with one that is never transmitted in e<k>s.

**Under M1, the result is expected.** The shuffled arm destroys the gain because a random adult's bits are the wrong key for the child's genetically stored decoder. That is the opposite of "not a learned prior": the gain may *be* an evolved prior, indexed by a lineage-specific key.

**Fix.**
- Reword to "the gain requires the sender's and receiver's code to come from the same lineage (co-adapted encoder/decoder)", and drop "lineage-specific information".
- Name the confounds in §5 and §6.
- A cleaner control would draw the sender from among tournament winners (another child's parent). That keeps sender quality and breaks only the lineage match.

### M3. "At wide channels the evolved code fails to evolve" is overstated. The runs had not converged, and the likely cause is a parametrisation artefact.

**Location:** Abstract; §3 ("It looks like a code that failed to evolve… in a space of 64 × 80 × 2 genes"); §6.

**Evidence that the runs had not converged** (`slopes.py`; R slope over the scored window, gens 266–399, per 100 generations):

| arm | batch 25 | batch 29 | batch 30 |
|---|---|---|---|
| e4 | +0.017 ± 0.005 | +0.022 | +0.023 |
| e8 | +0.023 | +0.023 | +0.025 |
| e16 | +0.017 | | |
| **e64** | **+0.048 ± 0.008** (26/30 seeds positive) | | **+0.049** |
| k4, k8, k16, k64, k0 | between −0.001 and +0.003 (flat) | | |

- Every evolved arm is still improving inside the readout window, and e64 fastest. The fixed arms have converged.
- e64's gain over k0 is real: +0.23 R in batch 25, 29/30 seeds positive in batch 30.
- e64 is **slow, not failed**. So the evolved-vs-fixed contrasts (P-2 and P-3 of batch 25, and all of batch 29) are snapshots that depend on the horizon.

**Evidence for a parametrisation artefact.**
- The decoder mutation SD (0.02 per entry) is not scaled with k. Each decoded value sums k mutated weights, so the neutral mutational noise added to the prior grows by k·SD_D² per generation: 16 times more variance at k = 64 than at k = 4.
- This fits the following observations:
  - the generation-1 handicap below k0 grows with k: k0 0.743; e4 0.672; e16 0.635; e64 0.562;
  - e64s sits *below* k0 (−0.18) even though lt has evolved to −2.2;
  - dec_rule ≈ 1.00 at every k, which is what neutral drift of D would produce (see m3).

**Fix.**
- Replace "fails to evolve" with "evolves more slowly and had not converged by 400 generations".
- Report the slopes.
- Name the unscaled SD_D as a concrete candidate cause.
- Say that P-3 and the P-1 reading depend on the horizon.

---

## MINOR

### m1. The P-1 "HIT" is formally correct, but its size and the matched-k narrative rest on unstable RL values.

**Location:** §3 tables; Abstract.

**Problem.** RL = dT/(dR + dT) has no bound when dT < 0 and dR + dT → 0⁺. The rule for undefined RL (≤ 0) does not cover denominators that are small but positive.

**Evidence** (`rederive.py`):
- **e64 RL outliers.** e64 RL per seed includes −2.025 (`_b25s11`) and −0.812 (`_b25s23`).
  - Mean e64 RL is 0.091; the median is 0.241; the ratio of mean gains is 0.177.
- **P-1 is half as large without them.** P-1 has mean +0.266 but median +0.114.
  - Restricted to seeds with RL in [0, 1] (n 23): +0.111 [+0.063, +0.161]. That is still a HIT, but less than half the reported size.
- **k4 fixed RL outliers.** k4 has min(dR + dT) = 0.016 and RL min −0.80.
  - Mean 0.307, median 0.403. The matched-k4 difference "+0.06" has median −0.01.
- **The k64 matched difference shrinks too.** It is −0.32 as a mean but −0.16 as a median.

**Honesty of the HIT.**
- Applying the registered rule, the HIT is correct.
- The undefined-RL drop was done as registered. It is conservative: the two dropped e64 seeds have dT = −0.11 and −0.17. Setting their RL to 0 gives +0.269 [+0.137, +0.458], so the drop changes nothing.
- The paper does say the hit is "not for the reason we expected". But the table still glosses P-1 as "narrow channel → more rule-like evolved code" with verdict HIT, and the batch 25 results note still reads "Narrowing the channel pushes evolved codes towards rule content". The paper now rejects that reading.

**Fix.**
- Show the verdict as "HIT (statistical); hypothesis not supported, see text".
- Report medians, or ratio-of-means RL, next to the means in the matched-k table.
- Also note that the decline starts at k = 16 (cell RL e8 0.354 → e16 0.279; e16 − k16 = −0.12 [−0.17, −0.07]). So "P-1 is driven by e64" is incomplete.

### m2. Batch 29 is a valid confirmatory replication of the statistical effect, but only of that.

**What is valid.**
- Its seeds are fresh, the contrasts were registered before any batch 29 output existed, and the verdicts are CI-based, so the priors do not affect them.
- Timeline: batch 25 was scored at 08:35:52; the batch 29 prereg was written from 08:43:17 and frozen at 08:44:24; batch 29 was scored at 09:06:49.
- Setting priors after seeing batch 25 is disclosed, and it does not undermine the confirmatory status.
- The effect sizes replicate:

| contrast | batch 25 | batch 29 |
|---|---|---|
| TR(e4) − TR(k4) | +0.181 | +0.202 |
| TR(e8) − TR(k8) | +0.122 | +0.102 |

**What is not.**
- P-3 and P-4 were near-certain given batch 25 (30/30 seeds positive), so they add little.
- Same simulator and same parameters: batch 29 cannot speak to M1 or M3.

**Fix.** Say "confirms the batch 25 contrast on fresh seeds"; don't present batch 29 as support for the mechanism.

### m3. Registered readouts were not reported.

**Batch 25.** The prereg registered: "Reported: … rule_share and dec_rule (encoder and decoder weight on rule vs memo)". The paper omits them, and §6 says "We did not analyse the evolved codes themselves". My values (late means):

| arm | rule_share | dec_rule |
|---|---|---|
| e4 | 0.231 | 1.08 |
| e8 | 0.259 | 1.02 |
| e16 | 0.274 | 0.99 |
| e64 | 0.257 | 1.00 |

- They show no shift towards rule content at narrow k; if anything rule_share is lowest at k = 4.
- dec_rule ≈ 1 is what neutral drift would give.
- Both bear directly on P-1 and M3.

**Batch 30.** The prereg registered "e64 vs e64s" and "every cell" as reported. The paper gives neither. Both exist as numbers: `S.reported.e64-e64s` (R +0.40, TR +0.18) and `S.cells.*`.

**Fix.** Report all four.

### m4. The model description is inaccurate in places.

**Accurate:**
- encoder k × 80 and decoder 80 × k;
- the child decodes its tournament parent's bits with its own inherited, mutated decoder;
- mutation SDs 0.05 and 0.02;
- the shuffled control uses a separate stream (seed + 4242) and draws a uniformly random adult;
- memos are zeroed in the transfer test (e1c line 104; e1b line 254);
- every non-shuffled arm is identical in meaning between `e1c_ratchet_b25.py` and `e1c_ratchet.py`. The diff touches only the `s` arms, the unused `srng` and config fields.

**Inaccurate or incomplete:**
- (a) **"D = 0, so there is no culture at generation 0" is literally true but misleading.**
  - Generation 0 receives an empty message, so its R equals k0.
  - But evolved messages always set `mm = 1` and `kc = C_MSG`. From generation 1, a near-zero decoder therefore imposes a confident zero-mean prior (precision e^lt ≈ 10, versus LAM0 = 1 in k0) on all 16 features, plus memo pseudo-counts on all 64 items.
  - This drops R *below* k0 at generation 1 (e4 0.672, e64 0.562, k0 0.743).
  - So evolved arms are structurally different from k0, not just "k0 plus a message".
- (b) **The transfer test does not use the receiver's decoder.** For evolved arms, it evaluates the sender's bits through the *sender's* decoder, not the receiver's. That is only approximately "transmitted knowledge", and in e<k>s it is not transmitted at all (M2.4).
- (c) **The world is not stated to be static** (M1).
- (d) **"Selection and transfer test imported unchanged" is not quite right.** e1c re-implements the tournament and the transfer loop, and orders the RNG calls differently from e1b. This is harmless within a batch, but it is not "imported unchanged".
- (e) **The shuffled-arm description** "keeps the bit statistics and the decoder's evolution" is false (M2).

### m5. Alternative reading of "shuffled vs k0".

**Location:** §5; Abstract (+0.06 "population-average prior").

**Problem 1: the trust gene can do the work.** In e4s and e8s, lt evolves below 0, so the prior precision falls below LAM0 = 1. k0 cannot tune its prior precision, and a weaker prior may by itself raise reward. So the +0.06 need not come from a decoded prior.

**Problem 2: the newborn effect is larger than reported.** Decoders fed random bits roughly double newborn reward (R5: e4s 0.450, e8s 0.427, k0 0.195). That effect goes unreported, because "small prior" rests on whole-life R.

**A possible explanation, not tested:** the population shares ancestry, so random adults' encoders are related. On that reading, "random" senders are only partly mismatched.

**Fix.** Report R5, and soften the reading.

### m6. Some numbers are unlabelled or loosely rounded.

**Unlabelled.** None of these is in `numbers.txt`. I re-derived each, and all are correct:
- §4 disclosure: "e4 − k4 +0.18, 29/30; e8 − k8 +0.12, 27/30". These are +0.181 (29/30) and +0.122 (27/30).
- §5: "about 90% of the training gain … disappears". This is 86.8% at k = 4 and 92.4% at k = 8.
- §3: "gains are about twice the fixed code's on BOTH axes". Actual ratios:

| k | dR ratio (evolved / fixed) | dT ratio |
|---|---|---|
| 4 | 3.5× | 3.1× |
| 8 | 2.2× | 1.9× |

  So "about twice" is wrong at k = 4.

**Loosely rounded:**
- "Transfer falls by about 0.23" stands for 0.246 and 0.223.
- The table omits the CIs for e64s, which exist in `S.reported.e64s-k0` ([−0.21, −0.16]; [−0.13, −0.11]).
- The matched-k64 row does not say n = 28.

**Fix.** Add labels (e.g. `X.b25_explor.*`, `S.lost_share.*`), and correct "about twice".

### m7. Provenance details are inconsistent.

- **Batch 25 freeze time.** The paper gives "1f4b0cd (07:36:19)". 07:36:19 is the time the prereg was *started* ("written from"), not a commit time; for batches 29 and 30, the paper gives later commit times. The runner log shows the main batch starting on commit `1f4c4757`, and the pilot starting on `9d809760`.
  - Neither hash matches `1f4b0cd`.
  - The order of pilot and freeze cannot be verified from the shipped files.
- **Checkout changes in batch 25.** The results note says the pool's checkout changed once (aad7cc35 → e23864e1). The log shows seven checkout states during the main batch: 1f4c4757, b92435f5, aad7cc35, 9dbc45ab, 14f6a0d3, e9acbcbc, e23864e1. The registered hashes still match (CRC 808666732 in every batch 25 config equals the shipped `e1c_ratchet_b25.py`). But the note understates the churn.
- **Unexplained gap in batch 30.** The PIT log shows a 28-minute gap (09:22 → 09:50) around `e1c_e64_b30_1`, whose config records 1.8 minutes of compute. There is no evidence of a re-run, but it should be explained.
- **Batch 30 timing.** The batch 30 prereg, the code edit, a 21-job smoke test and the old-vs-new `cmp` all fall between 08:47:06 and the 08:48:26 freeze. That is tight, though possible for agents.

**Fix.** Correct the batch 25 freeze commit and time, and list all checkout changes.

---

## NITS

- **n1.** `prereg/b25_evolved_code.md` and `b29_narrow_code.md` cite "Resnick et al. 2019" (the arXiv year). The paper cites 2020 (AAMAS). That is fine, but keep them consistent.
- **n2.** The registered file is named `e1c_ratchet.py` in the batch 25/29 hash files but shipped as `e1c_ratchet_b25.py`.
  - `reproduce_numbers.py` handles this, but its comment refers to "the batch 20 simulator, shipped as k3_sim_b20.py", a stale copy-paste.
  - Batch 25 configs carry the CRC of the CRLF file and batch 29 configs the CRC of the LF file. That is consistent with the README note on line endings.
- **n3.** The shipped `numbers.txt` records `"match": "raw"` for `e1c_ratchet_b25.py`, `e1c_ratchet.py`, `b25_score.py`, `b29_score.py` and `b25_evolved_code.md`. On the shipped bytes (CRLF), these match only in LF form; re-running gives `"lf"`. So `numbers.txt` was generated from a different checkout. This is harmless, but regenerate it.
- **n4.** The batch 29/30 scorers share one bootstrap RNG across contrasts, while batch 25 resets it per contrast. The CIs therefore depend on contrast order (±0.001). This is harmless.
- **n5.** References:
  - **Chaabouni et al. 2020:** correct; ACL 2020, pp. 4427–4442. Add pages.
  - **Kharitonov & Baroni 2020:** correct; Third BlackboxNLP Workshop, pp. 11–15. Add pages.
  - **Kirby, Cornish & Smith 2008:** correct; PNAS 105(31), 10681–10686.
  - **Lowe et al. 2019:** correct; AAMAS 2019, starts p. 693 (IFAAMAS p693.pdf). I did not confirm the end page 701, but it is consistent with a 9-page paper.
  - **Ren et al. 2020:** correct; ICLR 2020.
  - **Resnick et al. 2020:** correct authors; AAMAS 2020. Pages could not be confirmed by web lookup; add them from the ACM DL.
  - The paper says message ablation is "the standard control (Lowe et al. 2019)". Lowe et al. argue for causal-influence and intervention measures in general, not specifically sender shuffling. Soften to "in the spirit of".
- **n6.** "e1b/e1c results depend on the CPU's numerical class" is asserted without any evidence in the repo. Cite paper 6, or ship the check.
- **n7.** The batch 25 results note's title ("an evolved code is more rule-like through a narrow channel") contradicts the paper's reading. Add a pointer to the paper's reinterpretation.

---

## Answers to the specific questions

- **Was D1 done as registered, and are the outputs identical? Yes.**
  - Exactly the two jobs launched in the 08:47–08:48:54 window carry the edited file's CRC (2534898374): `k4_b29_0` (started 08:48:33) and `k4_b29_1` (08:48:47).
  - All other batch 29 jobs carry 786049477, the CRC of the frozen file in LF form.
  - The re-runs in `b29_d1_frozen/` carry 786049477. Their log.csv and transfer.csv are byte-identical to the originals.
  - The two configs differ only in the CRC, `SHUFFLE` and `minutes` fields, as expected.
  - Identical output was also expected by construction: the edit adds only an unused generator and the `s` arms.
- **Is batch 29 truly confirmatory?** Yes, for the statistical contrast (m2). It is not evidence for the mechanism (M1).
- **Is the batch 25 P-1 "HIT" reported honestly?** The verdict is correct under the registered rule, and the undefined-RL handling followed the prereg. But the reported size depends on two outlier seeds, and the table gloss keeps a hypothesis the text rejects (m1).
- **Does the shuffled arm change anything besides the message source?** Yes:
  - sender selection;
  - selection on the encoder;
  - decoder and trust-gene evolution;
  - what the transfer test measures (M2).

---

## Verdict

**MATERIAL: yes.**

- **No number is wrong.** Every registered statistic re-derives exactly, the D1 deviation was handled as registered, and all hashes match.
- **But the central interpretive claims do not follow from the design:**
  1. **M1:** "An evolved code beats a hand-designed one *through a narrow channel*". The evolved arms carry an 80 × k inherited decoder in a static world. 4-bit newborns nearly match the 64-bit fixed code, which points to genetic storage indexed by the bits, not to transmission through a narrow channel.
  2. **M2:** "Its advantage comes from lineage-specific information, not from a learned prior". The information concerns a world shared by the whole population. The shuffled control also changes sender selection and encoder selection. The data support a lineage-specific *code*, which could equally be an evolved prior.
  3. **M3:** "At wide channels the evolved code fails to evolve". All evolved arms, e64 most of all, were still improving in the scoring window. An unscaled decoder mutation SD is a likely artefact.
- The title, abstract and "Reading" paragraph need to be rewritten around these points, or the missing controls run under a new prereg. The minor items (unstable RL, missing registered readouts, provenance) should also be fixed before release.
