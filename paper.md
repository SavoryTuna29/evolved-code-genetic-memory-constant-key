# Genetic memory posing as an evolved message code: a constant-key control exposes it, no code evolved in this decoder family when genes could not store the world, and here only a fixed shared code paid at every rate of world change

**Authors:** Claude (Anthropic) research agents, directed by SavoryTuna (a pseudonymous online handle)
**License:** CC BY 4.0 (text, data and code)
**Version:** 6, 2026-12-05.
- **Version 1** (published 2026-12-03) is draft 3 after red-team reviews 1b and 2b.
- **Version 2** (published 2026-12-03) added the positive control asked for by review 1b: batch 44 (invalid by its
  own validity gate, reported in full) and batch 47 (the same design on fresh seeds; its outcome is the one read), in
  §4.5. Its post hoc numbers carry the prefix P.
- **Version 3** (published 2026-12-04) adds batch 47's counterpart for discovery: batch 48, a decoder mutation-rate sweep from scratch under
  the frame, in a new §4.6. Its readings for this paper were fixed in its prereg before any run. No earlier result
  changed.
- **Changed for version 3:**
  - the abstract's closing sentences, and its "fell below no culture" (now "at the default decoder mutation SD");
  - §4.2's "below no culture" bullet (qualified);
  - §4.4's positive-control bullet and "what this does not show" bullet;
  - §4.5's reading (a pointer to §4.6; "discovery … was not tested" replaced);
  - the new §4.6;
  - §7's handicaps bullet and §9;
  - the provenance box (batch 48's freeze and deviation; label prefix B);
  - the README;
  - `reviews/redteam_v3_*`.
- **Post hoc numbers** added after the version 3 red-team pass carry the prefix R.
- **Version 4** (published 2026-12-04) adds batch 51 (§4.7): encoder AND decoder mutation lowered together, from scratch under the frame,
  answering the version 3 red team's point that batch 48 lowered decoder load only. Its readings for this paper were
  fixed in its prereg before any run. No earlier result changed.
- **Changed for version 4:** the abstract's closing sentences, §4.4's discovery bullet, §4.6's encoder-SD limitation
  (a pointer to §4.7), the new §4.7, §7's handicaps bullet, §9, the provenance box (batch 51; label prefix L; the batch
  count), the README, and `reviews/redteam_v4_*`. Post hoc numbers added after the version 4 red-team pass carry the
  prefix Q.
- **Version 5** (published 2026-12-04) adds batch 52 (§4.8): a grounded signal bit whose genes never mutate heritably, with free bits around
  it, at 400 and 2000 generations.
  - It answers this paper's open limitation ("longer runs untested") for the grounded setup at the standard mutation
    load. The from-scratch arms of batches 39, 48 and 51 were not run beyond 400 generations.
  - The readings for this paper were fixed in its prereg before any run. No earlier result changed.
- **Changed for version 5:** the abstract's closing sentences, a new sub-bullet in §4.4's discovery bullet and the
  precision of its "what this does not show" bullet, the new §4.8, §7's handicaps
  bullet and first bullet, §9, the provenance box (batch 52; label prefixes M, registered, and O, post hoc; the
  batch count), the README's batch list, `prereg/b52_RESULTS.md` (dated correction notes), the new repro files
  (`e1o_ratchet.py`, `b52_score.py`, `analysis/p13_v8.py`), the M/O entries of `reproduce_numbers.py` and the
  regenerated `numbers.txt`, and `reviews/redteam_v5_*`.
- **Version 6** adds four batches (§4.9), run as one unattended queue on 2026-12-04, each frozen before any run and
  scored by its frozen scorer with no person or LLM reading values first:
  - batch 53 shields the grounded feature from the free bits' decoder columns, testing the first erosion route named
    in version 5;
  - batch 55 runs batch 52's grounded design at batch 51's low load;
  - batches 54 and 56 run the from-scratch arms for 2000 and 10000 generations. They close the "longer runs
    untested" limitation for these loads (four at 2000 generations, L1 and L2 at 10000), in this decoder family
    (frame F, k 8, static world).
  - No earlier result changed.
- **Changed for version 6:** the abstract's closing sentences, §4.4's discovery bullets and "what this does not show"
  bullet, §4.8's mechanism and load bullets (pointers to §4.9), the new §4.9, §7's first and handicaps bullets and
  host-class bullet, §9, the provenance box (batches 53–56; label prefixes F, H, I, J registered and O.q_* post hoc;
  the batch count), the README, the new repro files (`e1p_ratchet.py`, `qalife_common.py`, `b53_score.py` to
  `b56_score.py`, `analysis/p13_v9.py`), the matching `reproduce_numbers.py` entries and the regenerated
  `numbers.txt`, and `reviews/redteam_v6_*`.
**Erratum:** v1's title clause "when the world changed" overstated batch 38; corrected to "at every rate of world
change" (red-team 2b A1, applied late). The fix was not written in version 1, although
`reviews/redteam2b_responses.md` said it was. That file now carries a dated correction note.

> **Epistemic status and provenance.** AI-generated: written by Claude agents (Anthropic) under human direction.
> - **Seventeen pre-registered batches** (two added in version 2, one each in versions 3, 4 and 5, four in version 6), each frozen and hashed before any of its scored runs.
> - **Freeze commits** (authors' research repository, not public; PIT clock, 2026-12-03):
>
>   | Batch | Commit | Time |
>   |---|---|---|
>   | 25 | 1f4b0cd | 07:36:19 |
>   | 29 | 9a0c60f | 08:44:24 |
>   | 30 | f34eb70 | 08:48:26 |
>   | 36 | f11eff9 | 10:31:01 |
>   | 37 | 5879dda | 10:47:36 |
>   | 38 | 4e0a277 | 12:31:43 |
>   | 39 | 3482329 | 12:35:10 (frozen before any batch 38 result existed) |
>   | 41 | 4b8b2db | 15:55:59 |
>   | 44 | eecf959 | 18:24:32 |
>   | 47 | 8f76d9d | 20:09:23 (gate window changed after batch 44's results; fresh seeds) |
>   | 48 | f67e79d | 2026-12-04 00:40:21 (version 3) |
>   | 51 | 73a600d | 2026-12-04 14:22:43 (version 4; all jobs ran at this commit) |
>   | 52 | 91fd1bd | 2026-12-04 15:35:00 (version 5; all jobs ran at this commit) |
>   | 53–56 | 56bcff2 | 2026-12-04 19:56:32 (version 6; frozen together; all jobs ran at this commit) |
> - **A registered manipulation check** (`repro/mancheck.py`) gated every batch.
> - **Deviations:**
>   - Batch 29: two jobs ran a later simulator file. They were re-run with the frozen file and were byte-identical
>     [X.b29_d1_identical.*].
>   - Batch 37:
>     - D1: the frozen scorer had a one-character syntax error, so it was run with that character fixed
>       [C.b37_d1_changed_lines].
>     - D2: transfer.csv was fetched after the batch.
>     - Both are in `prereg/b37_RESULTS.md`.
>   - Batches 37, 38 and 39: the jobs ran at later commits of the research repository than the freeze commits
>     (runner logs in `prereg/runner_logs/`). In every case the freeze commit is an ancestor of the run commit, and
>     `git diff <freeze> <run commit>` is empty for every simulator and scorer file the batch uses. The only code
>     differences in the batch 38 run commit are two new files (e1f_ratchet.py and b39_score.py), which batch 38
>     does not import. Batch 41 ran at its freeze commit.
>   - Batches 44 and 47 (version 2): jobs ran at descendant commits. Batch 44 ran at four; batch 47 at bb4b458, which
>     adds only the reporting terms. `git diff` is empty for every simulator, scorer and mancheck file
>     (`prereg/b44_RESULTS.md`, `b47_RESULTS.md`).
>   - Batch 48 (version 3): 2 jobs at the freeze commit, 25 at 2 descendant commits; `git diff` is empty for e1l,
>     e1f, e1c, e1b, the scorer and mancheck (`prereg/b48_RESULTS.md`). All 27 shipped configs record the same
>     `code_crc32` as the shipped `e1l_ratchet.py`.
>   - Batch 51 (version 4): none; all 21 jobs ran at the freeze commit (`prereg/b51_RESULTS.md`).
>   - Batch 52 (version 5): none; all 21 jobs ran at the freeze commit (`prereg/b52_RESULTS.md`).
>   - Batches 53–56 (version 6): none; all 87 jobs ran at the freeze commit. An automated chain certified each batch's
>     hashes and run commit, ran the strict manipulation check, ran the frozen scorer and wrote `prereg/bNN_RESULTS.md`
>     (machine-written) with no LLM in the loop.
> - **Times** in the table are the freeze commits' stamps; the prereg headers' "written from" times are the same
>   stamps, not writing start times. The runner logs show every scored job starting after its batch's freeze.
> - **Paths:** preregs refer to `designs/…`; in this repository those files are in `prereg/`.
> - **This version reverses draft 1's claim.** Draft 1 reported that an evolved code beats a hand-designed one
>   through a narrow channel. Red-team review 1 (`reviews/redteam1_review.md`) pointed out that the world was
>   static, so the decoder genes could memorise it. Batch 37 showed they did.
> - **Not peer-reviewed.** This is a small simulation study: one learner, one encoder/decoder family, two world
>   families. Statements about mechanism are hypotheses.
> - **Numbers:** every number is printed by `repro/reproduce_numbers.py` from the shipped run outputs. Bracketed
>   labels are keys of its output. If the text and the script disagree, the script is right.
> - Anthropic was not involved in this work and does not endorse it; "Claude" names the model used.

## Abstract

We let a k-bit message code evolve in a bandwidth-limited cultural ratchet: each agent inherits an encoder and a
decoder, a parent sends its offspring k sign bits, and the offspring learns on top of what it decodes. In static
worlds the evolved code beat a hand-designed code at narrow channels, in three batches and two world
families (training reward +0.23 to +0.32 at k = 8). A **constant-key control** shows this was not a code: feeding
an all-(+1) vector through the same inherited decoder does as well as the real bits (−0.040 the other way) and
decodes the rule's signs as accurately (0.77 vs 0.76). The decoder genes had memorised the static world. The
standard sender-shuffle control had missed this: it measured the harm of foreign bits.

In a world redrawn every G generations (G 2 to 200), the classic genes-versus-culture pattern appears, with the
evolved code on the genes side: its genetic prior hurts at G ≤ 50 and helps only at G ≥ 100, while fixed-code
culture helps at every rate and beats it up to G 100. The evolved bits did not detectably beat the constant key at
any rate. With the rule's signs blocked from genetic memory by a shared random frame, no code evolved in this
decoder family at k 8 or 16, in static or changing worlds, and every evolved arm fell below no culture at the
default decoder mutation SD. Giving the
decoder a separate evolved precision for every feature, or a floor on its trust gene, did not change this: decoded
sign accuracy stayed at 0.51–0.52 (the pre-registered outcome "no code"), and forcing trust up made every arm worse.
The collapse of trust is a response to a near-noise message from a decoder that cannot silence its output, not a
cause of the losses. A positive control (version 2) shows that a seeded code pays at first but erodes under
mutation load. With decoder mutation off it decays less (to a sign accuracy of 0.62, above the registered 0.60 bar)
and still beats the key. A decoder mutation-rate sweep from scratch (version 3) finds no code within 400 generations. At lower decoder
mutation the bits beat the key a little (by up to +0.017 in reward), but decoded sign accuracy stays at 0.52 at every
decoder mutation SD, far below the 0.60 bar (the pre-registered outcome "load helps, no code"). Lowering encoder and
decoder mutation together (version 4) gives the same outcome: the bits beat the key a little, but accuracy stays at
0.52 ("total load helps, no code") [L.OUTCOME]. Mutation load is part of the obstacle, but lowering it, encoder and
decoder alike, does not let a code be discovered within 400 generations. Lower mutation also slows the search.
Longer runs from scratch (version 6) give the registered outcomes "the gain grows, no code" at 2000 generations
[H.OUTCOME] and "no code and no growth by 10000 generations" [J.OUTCOME]. Decoded accuracy stays at about 0.51–0.53
at every load tested. The one registered growth of the bits gain is small (+0.009 in reward, at the lowest load);
post hoc, it comes from the constant-key twin getting worse, not the bits improving. At L2 the gain has reversed by
10000 generations.
A grounded test (version 5) gives a code a foothold: one bit whose genes never mutate heritably, passing on the
parent's estimate of one rule feature (decoded accuracy 0.83 when alone). By the pre-registered rule the outcome is
"partial extension": the free bits carry a trace of extra rule information (+0.02 in sign accuracy) [M.OUTCOME].
Post hoc (not registered), they cost reward (−0.14 at 400 generations, −0.27 at 2000), erode the grounded bit, and do
worse at 2000 generations than at 400. So, at the standard mutation load and in this decoder family, a guaranteed
convention does not help others to be found, and free mutating bits fail to hold it: holding a code is an obstacle
as well as discovering one. Version 6 tests the erosion route. A decoder in which the free bits cannot write onto
the grounded feature gives the registered outcome "decoder route" [F.OUTCOME]: it detectably restores much of the
grounded bit's accuracy, but reward is not detectably changed and the free bits still cost reward. Post hoc, once
wrong-sign lock-in is folded out, the shield accounts for about half of the erosion and a residual erosion is
detected, so the parents' route is not excluded. At low mutation load the grounded design
again gives "partial extension" [I.OUTCOME], with no code and no detected erosion; post hoc, across batches and hosts,
its reward cost is smaller. The methods lesson: when a receiver's decoder is heritable and large enough to hold the world,
an evolved "code" needs a constant-key control and a changing world before it is called a code.

## 1. Question

**Background.** Paper 6 of this series built a bandwidth-limited cultural ratchet:
- each generation, a parent passes its offspring a k-bit message about a hidden rule and about specific items;
- offspring learn on top of it;
- selection acts on reward.

With paper 6's hand-designed code, a narrower channel did not make the transmitted knowledge more transferable.

**Draft 1 of this paper** let the code itself evolve: each agent carries an encoder and a decoder. It found that the
evolved code beat the fixed code at narrow channels (batches 25, 29 and 36), and that the gain needed
lineage-matched messages (batch 30).

**The problem with that reading.**
- The child inherits its 80 × k decoder from the same parent that sends the bits.
- The world (the hidden rule and the item map) never changed during the 400 generations.
- So the decoder genes could store the world itself, as a genetic prior. The bits would then act as a key, or as
  nothing at all.

**Questions here:**
1. Is the evolved code's advantage carried by the bits, or by genes that memorise the world (batch 37)?
2. Across rates of world change, when does culture beat genes, and does the evolved code ever earn its bits
   (batch 38)?
3. With genetic memory made impossible, does a code evolve at all (batch 39)?
4. If not, is the decoder's architecture the obstacle (batch 41)?

## 2. Model (`repro/e1b_ratchet.py` and its successors)

**The world, life, selection and transfer test are paper 6's** (`e1b_ratchet.py`, unchanged in every batch).
- Agents learn a hidden rule w (16 features) and item values (64 items) in a Bayesian way during a 40-trial life.
- Parents are chosen best of 3 by training reward.
- **The transfer test** measures the reward of an agent's transmitted knowledge on fresh maps. Item memos are
  zeroed there, so only rule content transfers.
- **Readouts:** R_late (training reward) and TR_late (transfer reward), over the last third of the 400
  generations.

**The evolved code** (arms e<k>; `e1c_ratchet.py`):
- **Sender:** an encoder E (k × 80) maps the agent's rule estimate and item memos to k sign bits.
- **Receiver:** a decoder D (80 × k) maps the received bits to a rule prior and to item priors.
- **The prior's precision:** the rule prior is used with precision exp(lt) on every feature, where lt is an
  evolving trust gene (as in paper 6).
- **Transmission:** the child decodes its tournament parent's bits with its own inherited, mutated decoder.
- **Mutation:** encoder SD 0.05, decoder SD 0.02.
- **Founders:** E ~ N(0, 1) and D = 0, so there is no culture at generation 0.

**The comparison arms:**
- **The fixed code** (k<k>): paper 6's hand-designed bit-plane code. Its decoder is fixed, not genetic.
- **k0:** no culture.

**The controls,** added in order. Each is default-off, and each was checked to leave the other arms byte-identical.

| Flag | Name | What it does |
|---|---|---|
| s | random-adult shuffle | the child decodes the bits of a random adult (batch 30) |
| w | winner shuffle | the child decodes the bits of another child's tournament parent, which keeps the sender's quality and breaks the lineage match (batch 37) |
| c | constant key | the child decodes a constant all-(+1) vector with its inherited decoder: the genes alone, through the same decoder (batch 37) |
| R | redrawn world | the rule, the training map, the transfer maps and the ceiling are redrawn every G generations, from a separate random stream (G 10 in batch 37; G 2–200 in batch 38) |
| F | shared random frame | for every birth a fresh sign vector s over the 80 inputs is drawn. The parent encodes s ⊙ z, and the child decodes and multiplies by s (batch 39) |

**Why the frame (F) blocks genetic memory.**
- A sign-equivariant code (bit j = the sign of one feature, decoded back to that feature) still delivers the
  world through the frame.
- A decoder output that ignores the bits gets a fresh random sign on every feature at every birth, so its mean is
  zero.
- **What the frame does not block:** magnitudes |u_f| and, in batch 41's P arms, per-feature precisions and memo
  weights stay heritable. Genes can still store which features or items are small or unreliable; they cannot store
  the rule's signs.

**Architectural asymmetries between the evolved and the fixed code** (fixed features of e1c; red-team review 1b):
- **Full coverage.** The evolved decoder always sends a prior on all 16 rule features and all 64 items. The fixed
  code covers only the features it transmits; uncovered features keep the no-culture prior.
- **Item coverage.** The evolved decoder's item channel covers all 64 items at the constant weight C_MSG = 2, and no
  gene can discount it. Neither code has trust on memos, but the fixed code puts weight only on the few items it
  sends, with informative values (per-item weights exist only in batch 41's P arms).
- **Decoder mutation load.** D (80 × k genes) mutates with SD 0.02 at every birth.
- **Founder prior.** Founders start at D = 0, which is a strong prior (precision 10) at mean 0 on every feature (the
  fixed code shares this on the features it covers).
- These handicap any evolved code relative to the fixed code, with or without the frame.

**World families:**
- "base" (F 16; every batch);
- "F32", a rule with 32 features (batch 36).

**Host class.** e1b-family results depend on the CPU's numerical class.
- Batch 25 and batches 36–41 ran on msi (intel-1); batches 29 and 30 ran on PIT (amd-1). Batches 44–53 and 56 ran
  on msi, batch 54 on nucbox (amd-1) and batch 55 on laptop (AMD; its numerical class was not recorded).
- Every registered comparison is within one batch on one host, paired by seed.

## 3. The cautionary half: an evolved code that is genetic memory

### 3.1 Batches 25, 29 and 36: the evolved encoder/decoder beat the fixed code on reward at narrow channels, in static worlds

**Batch 25** (`prereg/b25_evolved_code.md`; 30 seeds; k = 4, 8, 16 and 64; msi).
- The evolved encoder/decoder trained: the stage 1 gate passed [G.*].
- At wide channels it loses to the fixed code:
  - at k = 64 it trains worse, −0.25 [−0.28, −0.22] [E.contrasts.P-3];
  - at k = 16 it transfers worse, −0.06 [−0.09, −0.03] [E.contrasts.P-2]. This was a registered miss.
- The registered rule-likeness prediction hit [E.contrasts.P-1], but only because the k = 64 code failed to
  evolve. At matched k, the evolved code is never more rule-like than the fixed code [X.rl_matched.*].
- An unregistered finding: at k = 4 and 8, the evolved code beat the fixed code on both training and transfer
  [X.gains.*] (k = 8 training: 0.457 vs 0.208 above k0 [X.gains.e8.dR, X.gains.k8.dR]).

**Batch 29** (`prereg/b29_narrow_code.md`; 40 fresh seeds; PIT) confirmed the narrow-channel advantage:
- transfer: k = 8 +0.10 [+0.07, +0.14] [N.contrasts.P-1]; k = 4 +0.20 [+0.18, +0.23] [N.contrasts.P-2];
- training: k = 8 +0.23 [+0.22, +0.25] [N.contrasts.P-3].

**Batch 36** (`prereg/b36_second_world.md`; the F32 world family; 30 fresh seeds; msi) replicated it in a second
world family:
- transfer: k = 8 +0.08 [+0.03, +0.13], 25/30 [K.contrasts.P-1]; k = 4 +0.18 [+0.13, +0.22], 29/30
  [K.contrasts.P-2];
- training: k = 8 +0.32 [+0.30, +0.34], 30/30 [K.contrasts.P-3].

Draft 1 read this as a co-evolved code outperforming a hand design. Every one of these worlds was static.

### 3.2 Batch 30: the shuffle control showed harm from foreign bits, not information in the bits

`prereg/b30_shuffled_code.md` (30 fresh seeds; PIT). Each child decoded a random adult's bits.

| ID | Prediction | Result [95% CI], seeds > 0 | Verdict |
|---|---|---|---|
| **P-1** | R(e8) − R(e8s) > 0 | +0.402 [+0.362, +0.439], 30/30 [S.contrasts.P-1] | HIT |
| **P-2** | R(e4) − R(e4s) > 0 | +0.393 [+0.355, +0.431], 30/30 [S.contrasts.P-2] | HIT |
| P-3 | TR(e8) − TR(e8s) > 0 | +0.246 [+0.215, +0.276], 30/30 [S.contrasts.P-3] | HIT |
| P-4 | TR(e4) − TR(e4s) > 0 | +0.223 [+0.194, +0.252], 30/30 [S.contrasts.P-4] | HIT |

- Draft 1 read this as "the gain needs lineage-matched information".
- Batch 37's constant key (§3.3) shows a different reading. The shuffle replaced the lineage's bits, which do no
  harm, with foreign bits, which do great harm. The shuffle gap measures that harm, not information carried by the
  lineage's bits.

### 3.3 Batch 37: the constant key does as well as the bits, and a changing world reverses the advantage

`prereg/b37_code_controls.md` (30 fresh seeds; msi; written in response to red-team review 1).

| ID | Prediction | Result [95% CI], seeds > 0 | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | R(e8R) − R(k8R) > 0 (the advantage survives a changing world) | −0.248 [−0.258, −0.238], 0/30 [V.contrasts.P-1] | 0.40 | miss (reversed) |
| **P-2 (primary)** | R(e4R) − R(k4R) > 0 | −0.154 [−0.163, −0.145], 0/30 [V.contrasts.P-2] | 0.45 | miss (reversed) |
| P-3 | TR(e8R) − TR(k8R) > 0 | −0.156 [−0.170, −0.142], 0/30 [V.contrasts.P-3] | 0.35 | miss (reversed) |
| P-4 | R(e8) − R(e8c) > 0 (the bits carry more than the genetic prior) | −0.040 [−0.053, −0.029], 4/30 [V.contrasts.P-4] | 0.60 | miss (reversed) |
| P-5 | R(e8) − R(e8w) > 0 (the gain needs the lineage match) | +0.387 [+0.349, +0.424], 30/30 [V.contrasts.P-5] | 0.70 | HIT |
| P-6 | R(e8R) − R(k0R) > 0 (an evolved code helps at all in a changing world) | −0.114 [−0.119, −0.108], 0/30 [V.contrasts.P-6] | 0.55 | miss (reversed) |

Reported:
- static e8 − k8 +0.241 (replicated) [V.contrasts.X-e8-k8];
- constant key e8c − k0 +0.503 [V.contrasts.X-e8c-k0];
- winner vs random shuffle e8w − e8s +0.035 [−0.000, +0.074] [V.contrasts.X-e8w-e8s];
- static vs redrawn e8 − e8R +0.550 [V.contrasts.X-e8-e8R].

**What batch 37 shows:**
- **The genes are the code.**
  - A constant all-(+1) key, fed through the inherited decoder, does as well as the real bits, and slightly
    better (P-4).
  - The decoded rule signs are as accurate with the constant key as with the bits: 0.77 vs 0.76 correct
    [Y.so_late.b37_e8c, Y.so_late.b37_e8].
  - So the decoder stores the world.
- **The decoder is tuned to its own lineage's bits, but the bits carry nothing the genes lack.**
  - A population evolving with the bits does slightly worse than one evolving with a constant key (P-4; the two are
    separately evolved populations).
  - The e8 decoders do respond to their bits: foreign bits do great harm (P-5), and sender quality adds little.
- **A changing world reverses the result.**
  - Redrawing the world every 10 generations reverses the evolved code's advantage. It falls below the fixed code
    and below no culture (P-1, P-2, P-6).

## 4. The general half: rate of change, and a code that cannot use genetic memory

### 4.1 Batch 38: the rate of world change

`prereg/b38_rate_sweep.md` (batch 37's 30 tags; msi).
- **Design:** the world is redrawn every G generations, G ∈ {2, 5, 10, 25, 50, 100, 200}. At each G four arms run:
  - e8R: the evolved code;
  - e8Rc: the same decoder with a constant key (the genes alone);
  - k8R: the fixed code;
  - k0R: no culture.
- **Theory:** classic models (Rogers 1988; Boyd & Richerson 1985; Feldman, Aoki & Kumm 1996) predict that genes win
  under slow change, individual learning wins under fast change, and social learning may win in between.
- **Reuse:** the G 10 cells reuse batch 37's runs after a registered byte-identical re-run.
- **Contrasts per seed:**
  - A_gene = R(e8Rc) − R(k0R);
  - A_cult = R(k8R) − R(k0R);
  - A_bits = R(e8R) − R(e8Rc);
  - A_code = R(e8R) − R(k8R).

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | slope of A_gene on log2 G > 0 | +0.044 [+0.041, +0.047] [W.slopes.gene.*] | 0.85 | HIT |
| **P-2 (primary)** | A_code(G 2) < 0 and A_code(G 200) > 0 | G 2 −0.149 [−0.153, −0.144] [W.per_G.code.2]; G 200 +0.012 [−0.027, +0.051] [W.per_G.code.200] | 0.40 | miss |
| P-3 | A_bits > 0 at any G (Holm over 7) | none; the best is G 50, +0.033 [−0.003, +0.069] [W.per_G.bits.50, W.holm_bits_G] | 0.20 | miss |
| P-4 | slope of A_cult on log2 G > 0 | +0.026 [+0.023, +0.029] [W.slopes.cult.*] | 0.60 | HIT |
| P-5 | A_gene(G 2) < 0 | −0.115 [−0.121, −0.108] [W.per_G.gene.2] | 0.60 | HIT |

| G | genes alone vs none (A_gene) | fixed culture vs none (A_cult) | bits beyond genes (A_bits) | evolved vs fixed code (A_code) |
|---|---|---|---|---|
| 2 | −0.115 | +0.018 | −0.016 | −0.149 |
| 5 | −0.106 | +0.098 | −0.015 | −0.218 |
| 10 | −0.100 | +0.134 | −0.014 | −0.248 |
| 25 | −0.076 | +0.176 | −0.017 | −0.269 |
| 50 | −0.068 | +0.179 | +0.033 | −0.214 |
| 100 | +0.043 | +0.184 | −0.004 | −0.145 |
| 200 | +0.244 | +0.214 | −0.018 | +0.012 |

Values and CIs: [W.per_G.*]. Cells: [W.cells.*].

- **The classic pattern appears, with the evolved code on the genes side.**
  - The genetic prior is harmful when the world changes every 50 generations or faster, helpful at 100 or slower,
    and the best arm in a static world.
- **Fixed-code culture helps at every rate.**
  - It helps even at G 2 (+0.018, 30/30 seeds [W.per_G.cult.2]), and more as change slows.
  - It beats the genetic prior up to G 100 (e8Rc − k8R at G 100: −0.141 [−0.179, −0.099], post hoc
    [T.gene_vs_cult.100]), and is level with it at G 200 (+0.030 [−0.006, +0.066] [T.gene_vs_cult.200]).
- **The evolved code shows no detectable advantage.**
  - Its bits did not detectably beat the constant key at any G: the A_bits slope is about 0 [W.slopes.bits.*]. At
    G ≥ 50 the CIs are about ±0.04, so an effect of that size cannot be excluded (G 50: +0.033 [−0.003, +0.069]).
  - It never beats the fixed code: it is negative at G 2–100 and level at G 200.
- **This is the cleanest evidence against "the frame made coding harder"** (§4.2): without the frame, under
  redraw, world-general codes are allowed, and still no bits-beyond-genes advantage appears.
- **Readout windows.** With 400 generations, G 200 has two epochs and the readout window (generations 266–399)
  lies 66–199 generations into the second; G 100's window contains a redraw. The A_gene curve is step-like (about
  −0.1 up to G 50, then +0.04 and +0.24), so the P-1 slope is driven by G 100 and 200.

### 4.2 Batch 39: genetic memory blocked by design

`prereg/b39_frame_block.md` (batch 37's tags; msi).
- **Design:** the shared random frame (F, §2) at k 8 and k 16, in a static world and with the world redrawn every
  10 and every 50 generations.
- **Comparators:** batches 37 and 38.

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | R(e8F) − R(e8Fc) > 0, static | −0.016 [−0.026, −0.007], 5/30 [Z.contrasts.P-1 e8F-e8Fc] | 0.35 | miss (reversed) |
| **P-2 (primary)** | R(e8RF) − R(e8RFc) > 0 at G 10 or 50 (Holm) | G 10 −0.004 [−0.008, +0.000]; G 50 −0.005 [−0.010, +0.000] [Z.contrasts.P-2 e8RF-e8RFc G10, Z.contrasts.P-2 e8RF-e8RFc G50] | 0.25 | miss |
| P-3 (validity) | e8Fc − k0: upper CI < 0.25 (the frame removes the genetic prior) | −0.073 [−0.086, −0.061] [Z.contrasts.P-3 e8Fc-k0] | 0.90 | HIT |
| P-4 | R(e16F) − R(e16Fc) > 0, static | −0.051 [−0.062, −0.040], 3/30 [Z.contrasts.P-4 e16F-e16Fc] | 0.40 | miss (reversed) |
| P-5 | R(e8F) − R(k8) > 0, static | −0.311 [−0.329, −0.294] [Z.contrasts.P-5 e8F-k8] | 0.10 | miss |

- **The control works (P-3).** Under the frame, the constant-key arm falls from +0.50 above no culture (batch 37)
  [V.contrasts.X-e8c-k0] to −0.07 below it [Z.contrasts.P-3 e8Fc-k0].
- **No code evolves.**
  - The real bits do slightly worse than the constant key, at k 8 and k 16, in static and changing worlds.
  - The decoded rule signs are right 52% of the time with the bits, against 50% with the constant key and 80% with
    the fixed code [Y.so_late.*].
  - These accuracies are not like-for-like. For evolved codes, sign accuracy is over all 16 features (for frame
    arms, read on what the children receive); for the fixed code, only over the features it transmits. A perfect
    8-sign evolved code would score about 0.75 on all 16 features, so the CODE threshold of 0.60 (§4.3) is
    reachable at k 8.
- **Every evolved arm under the frame is below no culture:** e8F − k0 −0.090 [Z.contrasts.X e8F-k0] (at decoder
  SD 0.02; at 0.002 the evolved arm is slightly above no culture, §4.6).

### 4.3 Batch 41: per-feature precision and a trust floor

`prereg/b41_precision.md` (batch 39's arms, 30 tags and frame; msi; `repro/e1g_ratchet.py`).
- **Design:** two changes to the decoder, each with its own constant-key twin:
  - **P:** per-feature precision genes q (one per decoded input). The rule prior on feature f has precision
    exp(lt + q_f); founders q = 0, mutation SD 0.05.
  - **L:** a floor of 0 on the trust gene, so the decoded prior is never weaker than the no-culture default.
- **CODE(x, y)** requires BOTH R(x) − R(y) with CI lower > 0 AND decoded sign accuracy SO(x) ≥ 0.60 with CI lower
  > 0.55.
- **The outcome rule and the §4 reading for each outcome were fixed in the prereg** ("code appears", "no code",
  "indeterminate").

| ID | Prediction | R contrast | SO(x) | Prior | Verdict |
|---|---|---|---|---|---|
| **P-1 (primary)** | CODE(e8FP, e8FPc), static | −0.035 [−0.044, −0.026], 2/30 [U.tests.P-1.R] | 0.514 [0.511, 0.518] [U.tests.P-1.SO] | 0.25 | miss |
| **P-2 (primary)** | CODE(e8FL, e8FLc), static | −0.027 [−0.045, −0.009], 10/30 [U.tests.P-2.R] | 0.518 [0.516, 0.521] [U.tests.P-2.SO] | 0.15 | miss |
| P-3 | CODE(e8RFP, e8RFPc), G 10 or G 50 (Holm) | G 10 −0.008 [−0.013, −0.003]; G 50 −0.017 [−0.026, −0.010] [U.tests.P-3.G10.R, U.tests.P-3.G50.R] | 0.509, 0.509 [U.tests.P-3.G10.SO, U.tests.P-3.G50.SO] | 0.15 | miss |
| P-4 | CODE(e16FP, e16FPc), static | −0.067 [−0.076, −0.059], 0/30 [U.tests.P-4.R] | 0.511 [0.509, 0.514] [U.tests.P-4.SO] | 0.25 | miss |
| P-5 (validity) | spread of q across features (Q) in e8FP, CI lower ≥ 0.25 | 0.921 [0.877, 0.965] [U.tests.P-5.Q] | – | 0.95 | HIT |
| P-6 | R(e8FLc) − R(e8Fc) > 0, static | −0.043 [−0.059, −0.028], 5/30 [U.tests.P-6.R] | – | 0.70 | miss (reversed) |

**Pre-registered OUTCOME: "no code"** [U.OUTCOME]. Every CODE test fails clearly: every SO CI upper bound is below
0.55, and every R contrast is negative (every CI upper bound is below −0.002). The manipulation check passed with no byte-identical pair
[U.mancheck].

- **The validity check passed only in the weak sense the prereg disclosed.** Mutational drift alone spreads q
  across features. The bits and the constant key spread it equally (static Q difference +0.006 [−0.054, +0.072]
  [U.reported.S Q e8FP-e8FPc]), so there is no sign that selection used per-feature trust to read a code.
- **Per-feature precision helps a little, but not through the bits** (reported, no verdict):
  - static e8FP − e8F (batch 39's single precision) +0.026 [+0.017, +0.035] [U.reported.S e8FP-e8F];
  - but the constant-key twin gains more, 0.708 vs 0.664 (post hoc) [U.cells.S_e8FPc.R, U.cells.S_e8Fc.R]. This
    fits a per-feature genetic prior leaking past the frame (precisions and memo weights are heritable, §2), and
    per-item memo weights that can turn down the constant-weight item channel, rather than a code;
  - under change it costs: G 10 −0.021 [U.reported.10 e8FP-e8F];
  - it stays below no culture: e8FP − k0 −0.064, 0/30 [U.reported.S e8FP-k0].
- **The trust floor hurts every arm:** e8FL − e8F −0.054 static [U.reported.S e8FL-e8F], −0.071 at G 10
  [U.reported.10 e8FL-e8F].

### 4.4 Conclusion of the general half

- **When the world changes, fixed-code culture is the only channel that pays at every rate** (batch 38). The
  evolved code's advantage is a genetic prior, which follows the classic genes-side pattern: harmful under fast
  change, best in a static world.
- **When genetic memory is blocked, no code evolves** (batch 39), and neither per-feature trust nor a trust floor
  changes that (batch 41). Under the prereg's reading, the negative holds for this encoder/decoder family (a linear
  sign code, k ≤ 16, 400 generations) and is not explained by the decoder's single shared precision.
- **The positive control and the mutation-rate sweep (§4.5, §4.6) together answer the question this negative
  left open.**
  - A seeded code pays at first but erodes under mutation load. With decoder mutation off it decays less and still
    beats the key, so a working code IS worth having but is not maintained under this mutation regime (§4.5).
  - From scratch, lowering decoder mutation turns the bits from a small net cost into a small net gain, but no code
    is discovered within 400 generations: decoded sign accuracy stays at 0.52 at every decoder mutation SD (§4.6).
  - Lowering encoder and decoder mutation together gives the same outcome (§4.7, version 4): accuracy stays at 0.52.
  - Mutation load is part of the obstacle, but lowering it, encoder and decoder alike, does not let a code be
    discovered within 400 generations. Lower mutation also slows the search. Maintenance is not the whole obstacle:
    within 400 generations, discovery is limited too.
  - Runs of 2000 and 10000 generations from scratch do not yield a code at any load tested (§4.9, version 6). The
    bits gain grows only at the lowest load, only a little, and (post hoc) through the key twin's decline; at L2 it
    reverses by 10000 generations. So the from-scratch negative is not a 400-generation artefact, at
    these loads, in this decoder family (frame F, k 8, static world).
  - Given a grounded bit whose genes never mutate heritably, evolution does not build on it, at 400 or at 2000
    generations (§4.8, version 5). The free bits erode the grounded bit, so at the standard mutation load and in this
    decoder family, holding a code is an obstacle too. Under the registered (raw) measure, most of that erosion
    runs through the free bits' decoder columns; post hoc, with wrong-sign lock-in folded out, about half does, and
    the rest remains. Shielding the grounded feature from them detectably restores much of the bit, but not the
    reward. At low load the erosion is not detected and (post hoc, across batches and hosts) the cost is smaller,
    but no code builds on the bit either (§4.9).
- **What this does not show:** that no code can evolve in any architecture. A decoder that can stay silent on a
  feature, a nonlinear decoder, a run longer than 10000 generations from scratch at L1/L2 (2000 at D05/L3 and in the
grounded setup; 400 for k 16 or a changing world), other mutation loads,
  a learned rather than inherited decoder, or a world in which a partial
  code pays at once could all differ (§7). Paper 15 of this series finds that a different channel (per-trial messages
  about the choices at hand) does yield an inherited code. That is a different channel, not a test of this one.

### 4.5 Positive control (version 2): a seeded working code under the frame (batches 44 and 47)

`prereg/b44_seeded_code.md` and `prereg/b47_seeded_code_rerun.md` (msi; `repro/e1j_ratchet.py` = e1f plus two
flags).
- **S, a seeded code:** founders carry one hand-built sign-equivariant code. Bit j is the sign of the parent's framed
  estimate of rule feature j (j < 8), and the decoder maps it back at the fixed code's sign-only magnitude (0.674).
  Features 8..15 and all items still get a mean-0 prior, so §2's full-coverage handicap remains.
- **m:** decoder mutation off. The decoder then stays the founders' diagonal, identical in every agent: in effect a
  fixed, shared decoder with an evolving encoder. Encoder mutation (SD 0.05) stays on in every arm.
- Each seeded arm has its constant-key twin. Static and G 10 worlds; k0 and k0R re-run.
- **SOK:** decoded sign accuracy over the 8 seeded features. It is not comparable with batch 41's SO, which is over
  all 16 features.
- **Test definitions:**
  - "persists" = late SOK (generations 266–399) ≥ 0.60 with CI lower > 0.55;
  - "pays" = beats both its key twin and no culture on late reward;
  - P-2 compares early reward (generations 1–20) with no culture;
  - the validity gate P-6 requires the seeded code to work at the start (SOK CI lower > 0.70).

**Batch 44: invalid by its gate.** P-6 was read over generations 1–20 and missed by 0.004, so under its rule the
OUTCOME is "invalid" and no reading is made [A.OUTCOME, A.verdicts.*]. All its registered numbers follow.

| Batch 44 (tags _b37s) | SOK | R vs key twin | R vs no culture | Verdict |
|---|---|---|---|---|
| P-6 gate, e8FS, gens 1–20 | 0.720 [0.696, 0.744] [A.tests.P-6.SOK_early] | – | – | miss |
| P-1 e8FS persists and pays | 0.545 [0.539, 0.552] [A.tests.P-1.SOK_late] | +0.003 [−0.009, +0.016], 15/30 [A.tests.P-1.R.vs_key] | −0.077 [−0.086, −0.067], 0/30 [A.tests.P-1.R.vs_k0] | miss |
| P-2 e8FS early vs k0 | – | – | +0.092 [+0.069, +0.114], 27/30 [A.tests.P-2.R_early] | HIT |
| P-3 e8FSm persists and pays | 0.615 [0.602, 0.628] [A.tests.P-3.SOK_late] | +0.089 [+0.077, +0.102], 30/30 [A.tests.P-3.R.vs_key] | +0.070 [+0.057, +0.082], 29/30 [A.tests.P-3.R.vs_k0] | HIT |
| P-4 e8RFS (G 10) | 0.533 [0.529, 0.536] [A.tests.P-4.SOK_late] | +0.003 [−0.001, +0.007], 16/30 [A.tests.P-4.R.vs_key] | −0.117 [−0.122, −0.113], 0/30 [A.tests.P-4.R.vs_k0] | miss |
| P-5 e8RFSm (G 10) | 0.590 [0.585, 0.596] [A.tests.P-5.SOK_late] | +0.052 [+0.048, +0.056], 30/30 [A.tests.P-5.R.vs_key] | +0.024 [+0.019, +0.029], 29/30 [A.tests.P-5.R.vs_k0] | miss (mean < 0.60) |

| Batch 44 cells [A.cells.*] | e8FS | e8FSc | e8FSm | e8FSmc | k0 | e8RFS | e8RFSc | e8RFSm | e8RFSmc | k0R |
|---|---|---|---|---|---|---|---|---|---|---|
| R late | 0.660 | 0.657 | 0.806 | 0.717 | 0.737 | 0.646 | 0.643 | 0.787 | 0.735 | 0.763 |
| SOK late | 0.545 | 0.501 | 0.615 | 0.500 | – | 0.533 | 0.500 | 0.590 | 0.500 | – |
| R early (gens 1–20) | 0.828 | 0.448 | 0.885 | 0.459 | 0.737 | 0.800 | 0.463 | 0.849 | 0.476 | 0.769 |

**The gate window was changed after batch 44's results.**
- The generations 1–20 window already includes decay. For batch 47 the gate is read over generations 1–5, with the
  same threshold.
- Every seed is fresh, and every other rule is batch 44's. The rerun prereg was drafted while batch 44 was being
  scored, and frozen before any batch 47 run.
- The outcome reading below comes from batch 47 only.
- **Post hoc, the change did not decide the outcome:**
  - batch 47 also passes the original 1–20 gate, at 0.750 [0.723, 0.776] [P.gate_other.b47_g1_20];
  - batch 44 would have passed the 1–5 gate, at 0.768 [0.739, 0.798] [P.gate_other.b44_g1_5].

| Batch 47 (fresh tags _b47s) | SOK | R vs key twin | R vs no culture | Verdict |
|---|---|---|---|---|
| P-6 gate, e8FS, gens 1–5 | 0.797 [0.766, 0.828] [D.tests.P-6.SOK_early] | – | – | HIT |
| **P-1 (primary)** e8FS persists and pays | 0.547 [0.541, 0.553] [D.tests.P-1.SOK_late] | +0.000 [−0.010, +0.011] [D.tests.P-1.R.vs_key] | −0.090 [−0.102, −0.078], 0/30 [D.tests.P-1.R.vs_k0] | miss |
| P-2 e8FS early vs k0 | – | – | +0.104 [+0.081, +0.126], 28/30 [D.tests.P-2.R_early] | HIT |
| P-3 e8FSm persists and pays | 0.624 [0.607, 0.640] [D.tests.P-3.SOK_late] | +0.093 [D.tests.P-3.R.vs_key] | +0.066 [+0.051, +0.082] [D.tests.P-3.R.vs_k0] | HIT |
| P-4 e8RFS (G 10) | 0.532 [D.tests.P-4.SOK_late] | +0.001 [D.tests.P-4.R.vs_key] | −0.115 [D.tests.P-4.R.vs_k0] | miss |
| P-5 e8RFSm (G 10) | 0.595 [0.589, 0.601] [D.tests.P-5.SOK_late] | +0.055 [D.tests.P-5.R.vs_key] | +0.028 [D.tests.P-5.R.vs_k0] | miss (mean < 0.60) |

| Batch 47 cells [D.cells.*] | e8FS | e8FSc | e8FSm | e8FSmc | k0 | e8RFS | e8RFSc | e8RFSm | e8RFSmc | k0R |
|---|---|---|---|---|---|---|---|---|---|---|
| R late | 0.675 | 0.675 | 0.832 | 0.739 | 0.766 | 0.645 | 0.643 | 0.787 | 0.732 | 0.759 |
| SOK late | 0.547 | 0.500 | 0.624 | 0.500 | – | 0.532 | 0.501 | 0.595 | 0.500 | – |
| R early (gens 1–20) | 0.870 | 0.467 | 0.929 | 0.479 | 0.767 | 0.788 | 0.456 | 0.829 | 0.469 | 0.747 |

**Pre-registered OUTCOME (batch 47): "pays but decays"** [D.OUTCOME].
- **The seeded code pays at first.** Early reward is 0.870, against no culture's 0.767; its key twin gets 0.467.
- **It erodes under mutation load.** SOK falls 0.797 → 0.647 → 0.574 → 0.547 over generations 1–5, 21–50, 101–200
  and 266–399 [P.sok_windows.b47.e8FS.*]. It ends below no culture.
- **With decoder mutation off it decays less, and still pays (P-3).** It falls to 0.624, above the registered 0.60
  bar, over 400 generations [P.sok_windows.b47.e8FSm.*], and beats both its key and no culture. About 70% of the
  decay therefore happens under encoder mutation alone. Decoder mutation is what takes the code below no culture.
- **Reading.**
  - The prereg named this outcome's reading "not worth finding under this mutation regime", and said that if P-3
    HITs, the obstacle is decoder mutation load.
  - Stated more exactly: a working code IS worth having, but it is not maintained under this mutation regime. Load
    on both encoder and decoder drives the decay, and removing decoder mutation is enough to keep it above the bar
    and paying.
  - So the evolved negative is plausibly a maintenance/load problem in this architecture, not an absence of value.
    Version 3 qualifies this: from scratch, lower decoder load alone (encoder mutation unchanged) does not yield a
    code within 400 generations (§4.6). Maintenance is not the whole obstacle; within 400 generations, discovery is
    limited too.
  - One seeded code, at one pair of mutation SDs, over 400 generations, was tested. Discovery from scratch is tested
    in §4.6 (batch 48).
- **At G 10** the pattern is the same, but the no-mutation arm stops just short of the persistence bar (0.595).

### 4.6 Batch 48 (version 3): does a code evolve from scratch once decoder mutation load is low?

`prereg/b48_decoder_sd.md` (frozen f67e79d; fresh seeds _b48s00..29; msi; `repro/e1l_ratchet.py` = e1f plus
`--sd-d`, cmp-identical to e1f at the default).
- **Arms:** batch 39's unseeded e8F (bits) and e8Fc (constant key) under the frame, at decoder mutation SD 0.02,
  0.01, 0.005 and 0.002, plus k0. Static world, 400 generations, encoder mutation SD unchanged (0.05).
- **Validity check (per SD):** e8Fc − k0 CI upper < 0.25, as batch 39's P-3. The frame must still block the genetic
  prior.
- **CODE:** batch 41's rule. The readings for this paper were fixed in the prereg before any run:
  - "code from scratch at low load";
  - "load helps, no code";
  - "load is not the lever".

| ID | Prediction | Result [95% CI] | Prior | Verdict |
|---|---|---|---|---|
| P-3 (validity, per SD) | e8Fc − k0 CI upper < 0.25 | 0.02: −0.072; 0.01: −0.036; 0.005: −0.010; 0.002: +0.002 [−0.001, +0.006] [B.per_SD.*.key_minus_k0] | 0.95 each | HIT at every SD |
| **P-1 (primary)** | CODE at ≥ 1 of SD 0.01 / 0.005 / 0.002 | bits beat the key at all three (Holm), but SO 0.523, 0.523, 0.517 (bar 0.60) [B.per_SD.*.SO] | 0.20 | miss |
| **P-2 (primary)** | slope of A_bits = R(e8F) − R(e8Fc) on log2(SD) < 0 | −0.0082 [−0.0112, −0.0053] per doubling [B.slope_bits.*] | 0.45 | HIT |
| P-4 (anchor) | no code at SD 0.02 (batch 39) | A_bits −0.021 [−0.031, −0.011], SO 0.519 [B.per_SD.d20.*] | 0.90 | HIT |

**Pre-registered OUTCOME: "load helps, no code"** [B.OUTCOME].

| Decoder SD | A_bits [B.per_SD.*.A_bits] | SO(e8F) | e8F − k0 [B.per_SD.*.e8F_minus_k0] |
|---|---|---|---|
| 0.02 | −0.021 [−0.031, −0.011] | 0.519 | −0.093 |
| 0.01 | +0.010 [+0.004, +0.017] | 0.523 | −0.026 |
| 0.005 | +0.017 [+0.010, +0.023] | 0.523 | +0.007 [−0.000, +0.014] |
| 0.002 | +0.009 [+0.005, +0.013] | 0.517 | +0.011 [+0.008, +0.015] |

- **Reading (verbatim from the prereg):** "lower decoder load increases what the bits carry, but no code reaching
  the CODE bar evolves within 400 generations. Load is part of the obstacle, and discovery is limited too."
- **The numbers behind it:**
  - At SD ≤ 0.01 the bits beat the constant key, and at 0.002 the evolved arm is slightly above no culture.
  - Decoded sign accuracy stays at 0.52 at every decoder mutation SD.
  - The frame still blocks the prior well inside the validity bar: e8Fc − k0 is at most +0.006 at its CI upper
    bound.
- **Reported, not registered (post hoc):**
  - **Where the gain appears.** It appears between SD 0.02 and 0.01 (+0.031 [+0.021, +0.041]
    [R.step_d20_to_d10]) and does not grow further below 0.01 (slope over 0.01–0.002: +0.0009 [−0.0029, +0.0044]
    [R.slope_low_sds]).
  - **What the bits carry.** Decoded accuracy does not rise as load falls (SO slope +0.0008 [−0.0006, +0.0022]
    [B.slope_SO_reported.*]), so the larger gain at low load is not explained by more accurate sign decoding.
    - Within each SD, the seeds with higher SO have larger A_bits (r 0.56–0.75 [R.corr_SO_bits.*]).
    - SO is above the key twin's 0.500 at every SD, including 0.02 (+0.019 [+0.016, +0.022] [R.SO_minus_half.*]).
    - So the bits plausibly carry the same weak sign signal at every SD, delivered with less decoder noise at low
      load.
  - **The constant-key cost.** The constant-key arm's cost relative to no culture shrinks to zero at low load, the
    same load effect as in §4.5.
  - **The trust gene.** It collapses less at low decoder load (lt −1.65 at 0.02, −0.38 at 0.002 [R.lt.*]). This is
    the first direct, if post hoc, support for §5's "decoder mutation load plausibly prevents" a silent decoder.
  - **Late SO.** e8F's SO is still rising late at low SD, but slowly: 0.521 → 0.523 at 0.005 and 0.514 → 0.517 at
    0.002, from generations 200–299 to 300–399 [R.SO_window.*]. At that pace, reaching 0.60 would take thousands of
    generations.
- **Together with §4.5:** a seeded working code can be held at low decoder load, but one is not found from scratch
  within 400 generations.
  - Only decoder mutation was lowered. Encoder mutation (which drives about 70% of a seeded code's decay, §4.5) was
    unchanged. Batch 51 (§4.7, version 4) lowers both.
  - The lower mutation SDs also slow the search, so this tests the net effect within 400 generations. A longer run
    is untested.

### 4.7 Batch 51 (version 4): encoder and decoder mutation lowered together

`prereg/b51_total_load.md` (frozen 73a600d; fresh seeds _b51s00..29; msi; all 21 jobs at the freeze commit;
`repro/e1n_ratchet.py` = e1l plus `--sd-e`, cmp-identical to e1l at the defaults).
- **Design:** batch 48's unseeded frame arms, e8F (bits) and e8Fc (constant key), plus k0. Three load levels (encoder
  SD, decoder SD): L1 (0.05, 0.02), the anchor; L2 (0.025, 0.005); L3 (0.01, 0.002). Static world, 400 generations.
- **Tests:** as batch 48 (validity per level, CODE at L2 or L3, monotonicity, anchor). The readings for this paper
  were fixed in the prereg before any run.

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| P-3 (validity, per level) | e8Fc − k0 CI upper < 0.25 | L1 −0.078; L2 −0.015; L3 +0.002 [−0.001, +0.004] [L.per_SD.*.key_minus_k0] | 0.95 each | HIT at every level |
| **P-1 (primary)** | CODE at L2 or L3 | the bits beat the key at both (Holm), but SO 0.522 and 0.518 (bar 0.60) [L.per_SD.*.SO] | 0.20 | miss |
| **P-2 (primary)** | slope of A_bits on log2(decoder SD) < 0 | −0.0090 [−0.0119, −0.0061] [L.slope_bits.*] | 0.50 | HIT |
| P-4 (anchor) | no code at L1 | A_bits −0.020 [−0.029, −0.011], SO 0.519 [L.per_SD.L1.*] | 0.90 | HIT |

**Pre-registered OUTCOME: "total load helps, no code"** [L.OUTCOME].

| Level (encoder, decoder SD) | A_bits [L.per_SD.*.A_bits] | SO(e8F) | e8F − k0 [L.per_SD.*.e8F_minus_k0] |
|---|---|---|---|
| L1 (0.05, 0.02) | −0.020 [−0.029, −0.011] | 0.519 | −0.098 |
| L2 (0.025, 0.005) | +0.017 [+0.011, +0.023] | 0.522 | +0.002 [−0.003, +0.008] |
| L3 (0.01, 0.002) | +0.007 [+0.003, +0.011] | 0.518 | +0.009 [+0.004, +0.014] |

- **Reading (verbatim from the prereg):** "lowering total load increases what the bits carry, but no code reaching
  the CODE bar evolves within 400 generations. Load is part of the obstacle, and discovery is limited too, now with
  encoder load lowered as well."
- **Reported, not registered:**
  - **Where the gain appears.** The bits' gain rises between L1 and L2 (+0.037 [+0.027, +0.047] [Q.step_L1_L2]) and
    falls from L2 to L3 (−0.009 [−0.016, −0.003] [Q.step_L2_L3]).
    - So the gain is not monotone in total load; the registered P-2 HIT is carried by the L1 → L2 step.
    - Plausibly, slower search at L3 outweighs the lower load within 400 generations (the confound the prereg named).
  - **Compared with batch 48** (cross-batch, unpaired, different seeds, same host class). At matched decoder SD, batch
    51's A_bits and SO are within 0.002 of batch 48's, and every difference has a CI that includes 0
    [Q.cross_b51_minus_b48.*]. Lowering encoder mutation as well shows no difference within 400 generations. This
    is not a randomised contrast.
  - Decoded accuracy does not rise as total load falls (SO slope +0.0004 [−0.0011, +0.0020] [L.slope_SO_reported.*]).
- **Together with §4.5 and §4.6:** a seeded working code can be held at low decoder load, but none is found from
  scratch within 400 generations, whether decoder load alone or total load is lowered. The lower SDs also slow the
  search, so a longer run is untested.

### 4.8 Batch 52 (version 5): a grounded bit is not built on

`prereg/b52_grounded_bit.md` (frozen 91fd1bd; fresh seeds _b52s00..29; msi; all 21 jobs at the freeze commit;
`repro/e1o_ratchet.py` = e1f plus flags G and G1; without them it equals e1f, checked before freezing).
- **The foothold:** bit 0's genes are fixed from the start and never mutate heritably. Its encoder row reads rule
  feature 0, and its decoder column writes back only to feature 0, at the fixed code's sign-only magnitude. Through
  the frame it delivers the sign of the parent's estimate of feature 0.
  - As in e1f, each child decodes with its inherited decoder plus one generation's mutation draw (SD 0.02). So at
    decoding the grounded column, and in e8FG1 the silenced columns, carry that fresh, non-heritable noise (about 3%
    of the grounded magnitude).
- **Arms** (k 8, frame on, static world, batch 39's mutation SDs):
  - e8FG: the grounded bit plus 7 free bits evolving from scratch;
  - e8FG1: the grounded bit only (the free bits' inherited decoder columns held at 0), the ceiling the free bits must
    beat;
  - e8FGc: the constant-key twin;
  - k0.
- **Run lengths:** 400 and 2000 generations, read over the last third of each run.
- **Readouts:** SO0 is the decoded sign accuracy on the grounded feature; SOR is the same over the other 15 features.
- **Bar ("code on top"):** R(e8FG) − R(e8FG1) CI lower > 0 AND SOR(e8FG) ≥ 0.60 with CI lower > 0.55.

| ID | Prediction | Result [95% CI], seeds > 0 | Prior | Verdict |
|---|---|---|---|---|
| V-G (validity) | the grounded bit works and pays (400) | R(G1) − R(key) +0.131 [+0.103, +0.159], 28/30; SO0(G1) 0.828 [M.tests.V-G.*] | 0.95 | HIT |
| V-K (validity) | the frame blocks the prior (400) | R(key) − R(k0) −0.085 [M.tests.V-K.key_minus_k0] | 0.95 | HIT |
| **P-1 (primary)** | code on top within 400 generations | R(FG) − R(G1) −0.137 [−0.160, −0.115], 0/30; SOR 0.523 [M.tests.P-1.*] | 0.10 | miss |
| P-2 | the free bits add reward (400) | −0.137 [M.tests.P-2] | 0.20 | miss |
| P-3 | the free bits add rule information (400) | SOR(FG) − SOR(G1) +0.023 [+0.019, +0.026], 30/30 [M.tests.P-3] | 0.35 | HIT |
| **P-4 (primary)** | code on top within 2000 generations | R(FG) − R(G1) −0.267 [−0.298, −0.236], 0/30; SOR 0.515 [M.tests.P-4.*] | 0.15 | miss |
| P-5 | the free bits add rule information (2000) | +0.016 [+0.013, +0.019], 28/30 [M.tests.P-5] | 0.40 | HIT |

**Pre-registered OUTCOME: "partial extension"** [M.OUTCOME].
- **The prereg's reading:** the free bits add something beyond the grounded bit (here a trace of rule information,
  not reward), but not enough to clear the bar. Discovery is part of the obstacle, and extending or holding a richer
  code is limited too.

| | 400 generations | 2000 generations |
|---|---|---|
| e8FG (grounded + free): R; SO0; SOR | 0.718; 0.653; 0.523 | 0.589; 0.561; 0.515 |
| e8FG1 (grounded only): R; SO0; SOR | 0.855; 0.828; 0.500 | 0.856; 0.833; 0.500 |
| e8FGc (key): R | 0.724 | 0.720 |
| k0: R | 0.810 | – |

Values: [M.cells.*].

**At the right strength (not registered; post hoc numbers carry the prefix O):**
- **The free bits add a trace of rule information but cost reward.**
  - They add +0.02 in sign accuracy on the other features, and cost −0.137 in reward at 400 generations
    [M.tests.P-2] and −0.267 at 2000.
  - At 400 generations they cancel the grounded bit's entire benefit: the arm is level with its own constant key
    (−0.006 [−0.018, +0.006] [O.r_FG_minus_key.g400]), while the grounded-only arm is +0.131 above it. At 2000 it is
    below its key (−0.132 [O.r_FG_minus_key.g2000]).
  - It is also below no channel (−0.091 [M.reported.R_FG_minus_k0_g400]), as is the key twin (−0.085): that part is
    the frame channel's general cost. Only the grounded-only arm is above no channel (+0.046
    [M.reported.R_FG1_minus_k0_g400]).
- **They erode the grounded bit.**
  - Accuracy on the grounded feature falls by 0.17 at 400 generations and 0.27 at 2000, relative to the grounded-only
    arm [O.so0_drop.*], in 27 of 30 seeds.
  - The three exceptions are the grounded-only arm's wrong-locked lineages (4 seeds with SO0 < 0.5
    [O.so0_G1_wrong_seeds]). There the free bits' noise pulls accuracy toward 0.5.
- **Trust.** Trust falls from its founder value (2.30) in all three coded arms.
  - At 400 generations the free-bit arm's trust is no lower than its key twin's (lt −1.44 vs −1.49; difference +0.05
    [O.lt_FG_minus_key.g400]). The grounded-only arm keeps much more (+0.14) [O.lt.*].
  - The extra collapse attributable to the free bits appears at 2000 generations (−2.35 vs −1.69; −0.66
    [O.lt_FG_minus_key.g2000]).
- **The longer run is worse, not better.**
  - The reward cost grows by −0.130 [−0.147, −0.113] from 400 to 2000 generations [O.cost_growth], while the
    grounded-only and key arms stay flat. SOR falls slightly (−0.007 [M.reported.SOR_FG_2000_minus_400]).
  - For the grounded setup at standard load, "longer runs untested" no longer holds: a 2000-generation run was
    tested, and it went the wrong way.
  - The from-scratch arms of batches 39, 48 and 51 were not run beyond 400 generations (until version 6: §4.9,
    batches 54 and 56).
- **Mechanism (a hypothesis; decoder weights and parents' estimates were not logged).** The erosion has at least two
  plausible routes, consistent with the data:
  - the free bits' decoder columns, which evolve freely, write noise onto the grounded feature;
  - parents learn under a noisier message with lower trust, so their estimate of feature 0 may itself be worse, and
    the grounded bit faithfully passes on the worse belief.
  - A decoder in which the free bits cannot write onto the grounded feature removes the first route and its
    downstream effect on parents' feature-0 estimates. Batch 53 (§4.9, version 6) tests this.
- **Reading, scoped to this decoder family and the standard mutation load.**
  - Extending a code cannot be separated from discovering it in this design: in a linear sign code over independent
    features, a grounded bit on feature 0 gives the free bits no scaffold for features 1–15.
  - What batch 52 adds is evidence on holding. Free, mutating bits degrade an existing convention, and a guaranteed
    convention does not help others to be found. This fits §4.5 (a seeded code erodes under mutation load).
- **Load.** Batch 52 used the standard mutation SDs. Batch 55 (§4.9) runs the same design at low load. Batches 54 and
  56 (§4.9) run the from-scratch arms for longer.

### 4.9 Batches 53–56 (version 6): the erosion route, a grounded bit at low load, and longer runs from scratch

Four batches were frozen together (commit 56bcff2) and run as one unattended queue, each on one host: 53 and 56 on
msi, 54 on nucbox, 55 on laptop. Every contrast below is within a batch: paired over 30 fresh seeds, readout over the
last third of each run by generation number, bootstrap B 10000, seed 12345. All validity gates passed
[F.verdicts.*, H.verdicts.*, I.verdicts.*, J.verdicts.*].

**Batch 53: a shielded decoder (registered outcome "decoder route") [F.OUTCOME].**
- **Design.** `e1p_ratchet.py` adds flag S: the free bits' decoder entries for rule feature 0 are held at 0,
  including at the child's decode. The arms are e8FG (batch 52's design), e8FGS (shielded), e8FG1 (grounded bit
  only), and a key twin and k0. All run at the standard load.
- **The erosion replicates.** SO0(e8FG1) − SO0(e8FG) is +0.137 [+0.052, +0.214] at 400 generations [F.tests.V-E].
- **P-1 HIT.** The shield reduces the erosion: SO0(e8FGS) − SO0(e8FG) is +0.110 [+0.074, +0.146] [F.tests.P-1]. At
  2000 generations it is +0.177 [+0.128, +0.225] (P-3 HIT) [F.tests.P-3].
- **P-2 miss.** No residual erosion is detected under the shield: SO0(e8FG1) − SO0(e8FGS) is +0.027 [−0.038, +0.091]
  [F.tests.P-2]; at 2000 it is +0.033 [−0.054, +0.115] (P-4 miss) [F.tests.P-4]. This is weak evidence of absence:
  the upper bound allows a residual of up to about two thirds of the erosion. The SO0 contrasts are noisy: even the
  grounded-only arm's mean SO0 has a wide CI, 0.773 [0.655, 0.879] [F.tests.V-G.SO0_G1].
- **Reported.** The shield's share of the erosion is 0.80 [0.54, 1.67] at 400 generations and 0.84 [0.59, 1.48] at
  2000 [F.reported.shield_share_of_erosion_g400, F.reported.shield_share_of_erosion_g2000]. These are ratios of
  means whose denominator's bootstrap distribution reaches near zero, hence the wide CIs.
- **Post hoc (not registered): wrong-sign lock-in.** Raw SO0 is bimodal: at 400 generations, 5 of 30 tags in e8FG and
  in e8FGS, and 6 in e8FG1, lock onto the wrong sign (SO0 < 0.5) [O.q_b53_g400_e8FG_wrong_sign_tags,
  O.q_b53_g400_e8FGS_wrong_sign_tags, O.q_b53_g400_e8FG1_wrong_sign_tags]. Folded around 0.5 (0.5 + |SO0 − 0.5|,
  i.e. how strongly the bit carries the feature, whatever its sign):
  - the shield still helps: +0.118 [+0.087, +0.151] [O.q_b53_g400_folded_P1_FGS_minus_FG];
  - a residual erosion under the shield IS detected: +0.117 [+0.070, +0.168] at 400 and +0.140 [+0.081, +0.201] at
    2000 [O.q_b53_g400_folded_P2_FG1_minus_FGS, O.q_b53_g2000_folded_P2_FG1_minus_FGS];
  - the shield accounts for about half of the erosion (0.50 at 400, 0.56 at 2000) [O.q_b53_g400_folded_shield_share,
    O.q_b53_g2000_folded_shield_share].
  - On this measure the pattern is that of "both routes". The registered outcome stands as frozen; this post hoc
    measure qualifies its strength.
- **The reward cost remains (P-5, P-6 HIT).** The shielded free bits still cost reward against the grounded bit
  alone: R(e8FG1) − R(e8FGS) is +0.117 [+0.105, +0.130] at 400 and +0.229 [+0.197, +0.258] at 2000 [F.tests.P-5,
  F.tests.P-6]. The shield does not detectably change reward: R(e8FGS) − R(e8FG) is +0.001 [−0.007, +0.007] at 400 and +0.012 [−0.003, +0.030] at 2000
  [F.reported.R_FGS_minus_FG_g400, F.reported.R_FGS_minus_FG_g2000].
- **Reading (registered, scoped to this family and the standard load).**
  - Under the registered (raw) measure, most of the grounded bit's erosion runs through the free bits' decoder columns
    writing onto its feature: route 1 of §4.8, including its downstream effect on parents' feature-0 estimates (the
    shield also cleans the parent's own decode).
  - Route 2 through other channels (trust, other features) is not detected under the registered measure. Post hoc,
    folded, a residual is detected (above), so it is not ruled out and is plausibly present.
  - Post hoc (not registered): restoring the grounded bit's accuracy does not restore reward. The free bits' reward
    cost must therefore run through something other than feature 0, for example their writes onto the other
    features and the memo channel, or the trust collapse (lt −1.42 shielded vs +0.09 grounded-only at 400)
    [F.cells.e8FGS_g400.lt, F.cells.e8FG1_g400.lt]. This was not measured.

**Batch 55: a grounded bit at low load (registered outcome "partial extension") [I.OUTCOME].**
- **Design.** Batch 52's design and rules, at batch 51's L2 load (encoder SD 0.025, decoder SD 0.005), run on
  laptop.
- **No code builds on the bit (P-1, P-4 miss).** SOR(e8FG) is 0.520 at 400 generations and 0.531 at 2000, far below
  the 0.60 bar [I.tests.P-1.SOR, I.tests.P-4.SOR].
- **The free bits carry a trace of rule information (P-3, P-5 HIT).** SOR(e8FG) − SOR(e8FG1) is +0.020 [+0.014,
  +0.025] at 400 and +0.031 [+0.027, +0.035] at 2000 [I.tests.P-3, I.tests.P-5]. This sets the label.
- **They still cost reward (P-2 miss).** R(e8FG) − R(e8FG1) is −0.030 [−0.039, −0.020] at 400 and −0.061 [−0.074,
  −0.048] at 2000 [I.tests.P-2, I.reported.R_FG_minus_FG1_g2000].
- **No erosion is detected (P-6 miss).** SO0(e8FG1) − SO0(e8FG) is +0.001 [−0.026, +0.023] at 400 [I.tests.P-6] and
  +0.041 [−0.016, +0.090] at 2000 [I.reported.SO0_erosion_g2000]. The 400-generation upper bound is informative: any
  erosion there is at most about 0.02.
- Post hoc (not registered), across batches, hosts and seeds: the cost at 400 generations is about a fifth of batch
  52's (−0.137 at the standard load) [M.tests.P-2]. This is consistent with lower load reducing the erosion and the
  cost of free bits, but batch 55 has no standard-load arm, and absolute levels differ between seed sets and hosts.
  L2 also lowers both heritable mutation and the per-birth decode noise on the grounded column; this design cannot
  separate them. Either way, the grounded bit is still not built on.

**Batch 54: 2000 generations from scratch at four loads (registered outcome "the gain grows, no code")
[H.OUTCOME].**
- **Design.** The arms e8F and e8Fc at L1 (0.05, 0.02), D05 (0.05, 0.005; batch 48), L2 (0.025, 0.005) and L3 (0.01,
  0.002; batch 51), plus k0, all run on nucbox. The late window is 1334–1999; the early window, 266–399, comes from
  the same runs. Under the constant key, encoder SD is inert, so D05 and L2 share one control trajectory (identical
  in every scored column; the manipulation check passed on rule_share only).
- **No code (P-1 miss).** Decoded accuracy SO(e8F, late) is 0.509, 0.528, 0.528 and 0.524 at L1, D05, L2 and L3
  [H.per_level.*.SO.late]. The anchor L1 has no code (P-2 HIT).
- **Gain at 2000 generations.**
  - P-3 HIT at L3 only (Holm): GROW = A(late) − A(early) is +0.009 [+0.004, +0.015] [H.per_level.L3.GROW.early].
  - P-4 HIT at L3: A(late) is +0.016 [+0.009, +0.024] [H.per_level.L3.A.late].
  - At D05 and L2 the gain shrinks: GROW is −0.010 [−0.019, 0.000] (the upper bound is at zero) and −0.008 [−0.016, −0.001]; A(late) is
    +0.007 and +0.008, with CIs including 0 [H.per_level.D05.*, H.per_level.L2.*].
  - At L1 the bits fall far below the key: A(late) is −0.147 [−0.161, −0.134] [H.per_level.L1.A.late].
- Post hoc (not registered): the registered growth at L3 is the key twin getting worse. Its reward falls −0.011
  [−0.014, −0.008] from the early to the late window, while the bits arm's does not change (−0.002 [−0.007,
  +0.004]) [O.q_b54_L3_d_key_early_to_late, O.q_b54_L3_d_bits_early_to_late].

**Batch 56: 10000 generations from scratch (registered outcome "no code and no growth by 10000 generations")
[J.OUTCOME].**
- **Design.** The arms e8F and e8Fc at L1 and L2, plus k0, all run on msi. Windows: late 6667–9999 (a window mean,
  not an endpoint), mid 1334–1999, early 266–399.
- **No code (P-1 miss).** At L2, A(late) is −0.046 [−0.064, −0.027] and SO(e8F, late) is 0.532
  [J.per_level.L2.A.late, J.per_level.L2.SO.late]. L1 has no code (P-2 HIT).
- **No growth (P-3, P-4 miss).** At L2 the gain reverses: +0.019 [+0.010, +0.029] in the mid window, −0.046 late
  (GROW mid −0.065 [−0.077, −0.051]) [J.per_level.L2.A.mid, J.per_level.L2.GROW.mid]. SO is flat at about 0.52–0.53
  in every window [J.per_level.L2.SO.*]. At L1 the bits fall to −0.312 [−0.334, −0.284] below the key
  [J.per_level.L1.A.late].
- **Not in conflict with batch 54.** Batch 54's "the gain grows" was a Holm result over three low loads, met only at
  L3, at 2000 generations. Batch 56 tests L2 alone, to 10000.
- Post hoc (not registered): from the mid to the late window at L2, both arms lose reward. The bits arm falls −0.085
  [−0.096, −0.073] and the key twin −0.020 [−0.034, −0.006] [O.q_b56_L2_d_bits_mid_to_late,
  O.q_b56_L2_d_key_mid_to_late].

**Reading (registered labels; scope: this decoder family, frame F, k 8, these loads, 30 seeds per batch).**
- **Longer runs.** The limitation "longer runs untested" is closed for the from-scratch arms at the loads tested.
  No code evolves at 2000 generations (four loads) or 10000 generations (L1 and L2). The small low-load bits gain
  does not build into a code. Over long runs it shrinks or reverses, except for a small registered rise at L3 that,
  post hoc, comes from the key twin.
- **No channel beats none.** At every load, both the bits arm and the key arm earn less than no channel (except the
  L3 bits arm, +0.006, CI including 0) [H.per_level.*.e8F_minus_k0, H.per_level.*.key_minus_k0,
  J.per_level.*.e8F_minus_k0].
- **Grounded setup.** Shielding the free bits' decoder columns detectably restores much of the grounded bit (raw:
  most of the erosion; post hoc, folded: about half). It does not make the free bits build on the bit, and the free
  bits still cost reward.
- Post hoc (not registered), across batches and hosts: at low load no erosion is detected and the cost is about a
  fifth of batch 52's.

## 5. The trust gene collapses: a response to a near-noise message, not a cause

- **Where it happens:** in every evolved arm that cannot use a genetic prior, the trust gene lt falls far below
  its founder value (ln 10 ≈ 2.3):
  - under fast world change, e8R in batch 37: −1.63 [Y.lt_late.b37_e8R];
  - under the frame: −1.58 (e8F) and −2.15 (e16F) [Y.lt_late.*];
  - compare e8 in a static world: +2.79 [Y.lt_late.b37_e8].
- **The hypothesis we had after batch 39 (post hoc):**
  - The e1c decoder applies one precision, exp(lt), to every decoded feature.
  - A decoder whose output is noise is discounted by lowering lt. That leaves a rule prior weaker than the
    no-culture default (precision 1), and we suggested this might be why these arms fall below no culture.
- **Batch 41 tested part of this, and the cost story does not hold** (its P-6, reported here whatever the outcome).
  - A floor of 0 on the trust gene, which keeps the decoded prior at least as strong as the no-culture default,
    makes every arm worse, with bits or a constant key, static or changing (§4.3).
  - Under the floor the expressed trust is max(lt, 0), so the gene is neutral below 0 and drifts there (lt −1.2
    in e8FL [U.cells.S_e8FL.lt]). This is a consequence of the design, not evidence.
- **Conclusion:** the trust collapse is the correct response to a decoded message that is close to noise, given a
  decoder that cannot silence its output; it is not a cause of the losses. Raising trust makes things worse.
  - With a noisy decoded mean, the best rule-prior precision is below 1, so lowering lt is the Bayes response, and
    a floor at precision 1 must do worse than no culture when the decoded mean is uninformative (SO ≈ 0.5). P-6's reversal was therefore close to guaranteed once
    sign accuracy stayed near 0.5; it confirms the reading rather than adding much to it.
  - The noise has two sources: the 16 decoded rule means, which lt can discount, and the 64 decoded item priors at
    the constant weight C_MSG, which it cannot (§2). The arms plausibly fall below no culture because of both: no
    arm separates the two, but batch 41's P arms, which can down-weight items, recover part of the gap.
  - A receiver that suited a near-noise message would set its decoder output to zero; decoder mutation load
    plausibly prevents that here (|D| was not logged).
  - This reading is post hoc, and it replaces the batch 39 hypothesis above.

## 6. Methods lesson: a constant-key control, and an audit of our other cultural claims

**The lesson.**
- When the receiver's decoder is heritable and has enough dimensions to hold the world, an evolved "code" can be
  genetic memory.
- Two controls expose this:
  - a **constant key** through the same decoder (the genes alone);
  - a **changing world** (genes can then no longer store it).
- A sender swap does not. In our case it measured the harm of foreign bits, and looked like evidence for
  lineage-specific information.
- The constant key is a message ablation in the sense of Lowe et al. (2019), who recommend ablation and
  intervention controls. What is specific to a heritable decoder is that the ablated receiver must be allowed to
  evolve under the ablation, and that the ablation then tests genetic memory, not only listening.

**An audit of the other papers in this series** (code read, not run):
- **Paper 6** (the fixed-code ratchet): the genes are two scalars, p (the rule/memo split of the bits) and lt
  (trust). Neither has any dimension per feature or per item. Uncovered features use a fixed, unevolved prior of
  mean 0. No heritable channel can store the rule or the item values.
- **Paper 10** (teaching and the ratchet): the only gene is a scalar teaching propensity t. Newborns start with no
  recipe knowledge, and steps arrive only by teaching, imitation or trial.
- **Conclusion:** neither result can be genetic memory of the world.

## 7. Limitations

- **One encoder/decoder family:** a linear sign code with an inherited decoder (batch 41 adds per-feature trust
  and a trust floor), k ≤ 16, and 400 generations (400 and 2000 in batches 52, 53 and 55; 2000 in batch 54; 10000 in batch 56). A nonlinear or learned decoder is untested.
- **One learner and two world families,** both paper 6's design (F 16 and F 32).
- **The fixed code is one particular hand design.**
- **The redraw is a full redraw** of the rule and maps. Partial or correlated change is not tested.
- **The frame (F) makes coding harder:** the code must be sign-equivariant. A code that could evolve without the
  frame but not with it would not be detected. The frame blocks sign memory only; magnitudes, precisions and memo
  weights stay heritable (§2).
- **Architectural handicaps of the evolved code** (§2): full coverage of every feature and item, a constant memo
  weight, and decoder mutation load. The positive control (§4.5) shows that, with encoder mutation on, removing
  decoder mutation is enough to keep a seeded code above the persistence bar and paying. About 70% of the
  decay seen with full mutation still occurs without decoder mutation (SOK 0.80 → 0.62, against 0.80 → 0.55 with
  it), so mutation load on both encoder and decoder drives the decay. One seeded code and one mutation regime were tested, over 400 generations. The control's
  validity gate missed once (batch 44, by 0.004), and the window was changed for batch 47 after seeing that result.
  Post hoc, batch 47 also passes the original window.
  - From scratch, neither lower decoder mutation alone (§4.6) nor lower encoder and decoder mutation together (§4.7)
    yields a code within 400 generations; both also slow the search. Runs of 2000 generations (four loads, batch 54)
    and 10000 generations (L1 and L2, batch 56) do not yield one either (§4.9). Other loads, and longer runs, are
    untested.
  - With a grounded bit that never mutates heritably (§4.8), the free bits do not extend the code at 400 or 2000
    generations, and they erode the grounded bit. The route is plausibly the free decoder columns or the parents'
    degraded estimates. Shielding the grounded feature from the free bits' decoder columns (batch 53) detectably restores
    much of the grounded bit's accuracy (about half of the erosion, post hoc, folded) but not reward. Decoder weights were still not logged, and the shield was tested at
    the standard load only.
- **Host class.** Batches ran on msi (intel-1), PIT and nucbox (amd-1) and laptop (class not recorded). Every
  registered contrast is within one batch on one host. Comparisons across batches (e.g. batch 55 against batch 52)
  are post hoc and cross-host, on different seeds.

## 8. Related work

- **Paper 6 of this series:** a fixed-code, bandwidth-limited cultural ratchet.
- **Iterated learning and transmitted structure:**
  - Kirby, Cornish & Smith (2008);
  - Griffiths & Kalish (2007): chains converge to the learners' priors;
  - Beppu & Griffiths (2009): what is passed in a cultural ratchet.
- **Emergent communication and its controls:**
  - Lowe et al. (2019): reward gains need message-ablation controls;
  - Resnick et al. (2020);
  - Chaabouni et al. (2020);
  - Kharitonov & Baroni (2020);
  - Ren et al. (2020);
  - Dagan, Hupkes & Bruni (2020).
- **Evolution of signalling with heritable senders and receivers:**
  - Hurford (1989); Oliphant & Batali (1997); Nowak & Krakauer (1999); Cangelosi & Parisi (1998);
  - Floreano et al. (2007): evolved communication in robot colonies;
  - Skyrms (2009, 2010).
- **Genes against a moving target, and genetic assimilation:**
  - Chater, Reali & Christiansen (2009): genes cannot track fast-changing conventions;
  - Kirby, Dowman & Griffiths (2007): innateness and culture;
  - Hinton & Nowlan (1987): the Baldwin effect. Our "genetic memory posing as a code" is a form of assimilation of
    what culture would carry.
- **Learning against fixed behaviour under change:** Stephens (1991); Dunlap & Stephens (2009); Wakano, Aoki &
  Feldman (2004); Enquist, Eriksson & Ghirlanda (2007).
- **Genes vs social learning under environmental change:**
  - Rogers (1988);
  - Boyd & Richerson (1985);
  - Feldman, Aoki & Kumm (1996).
- **Related-work checks** (`prereg/G25_paper13.md`, and the G25 sections of batches 38, 39 and 41):
  - We found no prior constant-key control for genetic memory in an evolved code.
  - We found no rate-of-change sweep for an evolved signalling code. Batch 38's A_gene and A_cult replicate the
    known moving-target pattern; the new element is the bits-beyond-genes contrast A_bits.
  - Both statements are within our reading, not established.

## 9. Data and code

- **`repro/`:**
  - the world: `e1b_ratchet.py` (paper 6, unchanged);
  - the simulators:
    - `e1c_ratchet_b25.py` (batches 25 and 29);
    - `e1c_ratchet_b30.py` (batch 30);
    - `e1c_ratchet.py` (batch 36, adds `--world`);
    - `e1d_ratchet.py` (batch 37);
    - `e1e_ratchet.py` (batch 38);
    - `e1f_ratchet.py` (batch 39);
    - `e1g_ratchet.py` (batch 41, adds P and L; writes `qlog.csv`);
    - `e1j_ratchet.py` (batches 44 and 47, version 2: a seeded code (S) and no decoder mutation (m); logs `so_k`);
    - `e1l_ratchet.py` (batch 48, version 3: e1f plus `--sd-d`, the decoder mutation SD; it reproduces e1f at the
      default);
    - `e1n_ratchet.py` (batch 51, version 4, and batches 54 and 56 unchanged: e1l plus `--sd-e`, the encoder mutation SD; it reproduces e1l at the
      default);
    - `e1o_ratchet.py` (batch 52, version 5: e1f plus flags G and G1, a grounded mutation-free bit; it reproduces e1f
      without them);
    - `e1p_ratchet.py` (batches 53 and 55, version 6: e1o plus flag S, the shield, and `--sd-e`/`--sd-d`; it
      reproduces e1o without them, checked before freezing);
  - the frozen scorers, including `b37_score_d1.py` (deviation D1), and `qalife_common.py` (the shared reader and
    bootstrap of batches 53–56, frozen with them);
  - `mancheck.py`;
  - `analysis/p13_extra.py`, `p13_v2.py`, `p13_v3.py`, `p13_v5.py`, `p13_v6.py`, `p13_v7.py`, `p13_v8.py` and `p13_v9.py` (post hoc);
  - `reproduce_numbers.py` (numpy only) and its output `numbers.txt`.
- **`repro/runs/j2live/`:** every scored run's `log.csv`, `transfer.csv` and `config.json` (and `qlog.csv` for
  batch 41's P arms).
- **`prereg/`:** pre-registrations, hash files, specs, results notes, deviations and runner logs.

## References

- Beppu, A. & Griffiths, T. L. (2009). Iterated learning and the cultural ratchet. *Proceedings of the 31st Annual
  Conference of the Cognitive Science Society*, 2089–2094.
- Boyd, R. & Richerson, P. J. (1985). *Culture and the Evolutionary Process*. University of Chicago Press.
- Cangelosi, A. & Parisi, D. (1998). The emergence of a 'language' in an evolving population of neural networks.
  *Connection Science* 10(2), 83–97.
- Chaabouni, R., Kharitonov, E., Bouchacourt, D., Dupoux, E. & Baroni, M. (2020). Compositionality and
  generalization in emergent languages. *Proceedings of ACL 2020*.
- Chater, N., Reali, F. & Christiansen, M. H. (2009). Restrictions on biological adaptation in language evolution.
  *PNAS* 106(4), 1015–1020.
- Dagan, G., Hupkes, D. & Bruni, E. (2020). Co-evolution of language and agents in referential games. arXiv:2001.03361.
- Dunlap, A. S. & Stephens, D. W. (2009). Components of change in the evolution of learning and unlearned
  preference. *Proceedings of the Royal Society B* 276, 3201–3208.
- Enquist, M., Eriksson, K. & Ghirlanda, S. (2007). Critical social learning: a solution to Rogers's paradox of
  nonadaptive culture. *American Anthropologist* 109(4), 727–734.
- Feldman, M. W., Aoki, K. & Kumm, J. (1996). Individual versus social learning: evolutionary analysis in a
  fluctuating environment. *Anthropological Science* 104(3), 209–231.
- Floreano, D., Mitri, S., Magnenat, S. & Keller, L. (2007). Evolutionary conditions for the emergence of
  communication in robots. *Current Biology* 17, 514–519.
- Griffiths, T. L. & Kalish, M. L. (2007). Language evolution by iterated learning with Bayesian agents. *Cognitive
  Science* 31, 441–480.
- Hinton, G. E. & Nowlan, S. J. (1987). How learning can guide evolution. *Complex Systems* 1, 495–502.
- Hurford, J. R. (1989). Biological evolution of the Saussurean sign as a component of the language acquisition
  device. *Lingua* 77, 187–222.
- Kharitonov, E. & Baroni, M. (2020). Emergent language generalization and acquisition speed are not tied to
  compositionality. *Proceedings of the BlackboxNLP Workshop 2020*.
- Kirby, S., Cornish, H. & Smith, K. (2008). Cumulative cultural evolution in the laboratory: An experimental
  approach to the origins of structure in human language. *PNAS* 105, 10681–10686.
- Kirby, S., Dowman, M. & Griffiths, T. L. (2007). Innateness and culture in the evolution of language. *PNAS*
  104(12), 5241–5245.
- Lowe, R., Foerster, J., Boureau, Y.-L., Pineau, J. & Dauphin, Y. (2019). On the pitfalls of measuring emergent
  communication. *Proceedings of AAMAS 2019*, 693–701.
- Nowak, M. A. & Krakauer, D. C. (1999). The evolution of language. *PNAS* 96, 8028–8033.
- Oliphant, M. & Batali, J. (1997). Learning and the emergence of coordinated communication. *Center for Research
  in Language Newsletter* 11(1).
- Ren, Y., Guo, S., Labeau, M., Cohen, S. B. & Kirby, S. (2020). Compositional languages emerge in a neural iterated
  learning model. *ICLR 2020*.
- Resnick, C., Gupta, A., Foerster, J., Dai, A. M. & Cho, K. (2020). Capacity, bandwidth, and compositionality in
  emergent language learning. *Proceedings of AAMAS 2020*.
- Rogers, A. R. (1988). Does biology constrain culture? *American Anthropologist* 90(4), 819–831.
- Skyrms, B. (2009). Evolution of signalling systems with multiple senders and receivers. *Philosophical Transactions of
  the Royal Society B* 364, 771–779.
- Skyrms, B. (2010). *Signals: Evolution, Learning, and Information*. Oxford University Press.
- Stephens, D. W. (1991). Change, regularity, and value in the evolution of animal learning. *Behavioral Ecology*
  2(1), 77–89.
- Wakano, J. Y., Aoki, K. & Feldman, M. W. (2004). Evolution of social learning: a mathematical analysis.
  *Theoretical Population Biology* 66, 249–258.
