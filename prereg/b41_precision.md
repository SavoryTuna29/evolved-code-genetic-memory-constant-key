# Batch 41: is the missing evolved code an architectural bottleneck? Per-feature precision and a trust floor under the shared frame. PRE-REGISTRATION
(written from 15:55:02 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b41_precision.sha256)

**Why.**
- Batch 39 (124e51c): with genetic memory blocked by the shared random frame, no code evolved at k 8 or k 16, in a
  static or a changing world. Every evolved arm fell below no culture, and the trust gene collapsed (lt about −1.6
  to −2.2).
- The e1c decoder applies ONE precision, exp(lt), to every decoded feature. Hypothesis: a partly informative code
  cannot be selected because noise in some features forces distrust of all of them. The distrust then also weakens
  the prior below the no-culture default.
- The lead (12-03) approved this test before paper 13's §4 conclusion is written, on these conditions:
  - a G25 check;
  - the §4 readings fixed in advance;
  - a "code appears" rule that needs BOTH fitness and decoded sign accuracy;
  - a validity check on the precision genes;
  - the same arms, seeds and frame as batch 39.

## G25 (2 searches, 12-03)
- **Evolved signalling and emergent communication:** no work found that evolves per-feature receiver precision or
  reliability weights. The closest are reviews of sender–receiver co-adaptation and receiver-confidence measures in
  emergent communication.
- **Iterated learning:** Griffiths & Kalish (2007) and Kirby et al. show that chains converge to learners' priors.
  Beppu & Griffiths (2009) study what is passed in a cultural ratchet. No model found evolves per-feature trust in
  received information.
- **Claim:** novelty within our reading only.

## Simulator: e1g_ratchet.py (new; a copy of e1f, frozen in batch 39, with flags P and L, legal only with F)
- **P (per-feature precision):**
  - Each agent carries a gene vector q (80 = 16 rule + 64 memo), founders 0, mutation SD 0.05 per birth from its
    own stream (seed + 7070).
  - The received rule prior on feature f has precision exp(lt + q_f); memo entry i has weight 2 · exp(q_{16+i}).
  - So the decoder can trust some features and ignore others.
  - Logged in qlog.csv: q_sd, the mean over agents of the SD of q over the 16 rule features.
- **L (trust floor):** the trust gene is used as max(lt, 0), and stored unclamped. The received prior is then never
  weaker than the no-culture default.
- **Verified before freezing:** without P and L, e1g is cmp-identical to e1f for e8F, e8RFc, e8, e8R and k8R
  (25 generations, log.csv and transfer.csv). e8P (P without F) is rejected.

## Design (paired with batch 39: tags _b37s00..29, the same frame stream, 400 generations, msi only)
| World | New arms (54 jobs) | Reused comparators |
|---|---|---|
| Static | e8FP, e8FPc, e16FP, e16FPc, e8FL, e8FLc | batch 39: e8F, e8Fc, e16F, e16Fc; batch 37: k8, k0 |
| G 10 | e8RFP, e8RFPc, e16RFP, e16RFPc, e8RFL, e8RFLc | batch 39: the same R arms |
| G 50 | the same as G 10 | batch 39: the same R arms |

## Readouts (b41_score.py; last third of generations, per seed)
R_late; SO_late (sign_ok: the share of decoded rule signs that are correct, read on what the children receive; 0.5
is chance); Q_late (q_sd, P arms only).

## Predictions (paired bootstrap B 10000, seed 12345)
**CODE(x, y)** = R(x) − R(y) > 0 with CI lower > 0, AND SO(x) mean ≥ 0.60 with CI lower > 0.55. A small edge in
fitness alone is not a code. Batch 39's e8F had SO = 0.519.

| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | CODE(e8FP, e8FPc), static | 0.25 |
| **P-2 (primary)** | CODE(e8FL, e8FLc), static | 0.15 |
| P-3 | CODE(e8RFP, e8RFPc) at G 10 or G 50 (the R contrast Holm over 2, one-sided, family α 0.025; plus the SO rule) | 0.15 |
| P-4 | CODE(e16FP, e16FPc), static | 0.25 |
| P-5 (validity) | Q_late(e8FP, static) CI lower ≥ 0.25: the precision genes differ across features | 0.95 |
| P-6 | R(e8FLc) − R(e8Fc) > 0, static: the floor removes the weak-prior cost | 0.70 |

- **Disclosure on P-5.** The smoke runs show that mutational drift alone spreads q across features quickly (q_sd
  about 0.27 by generation 30). So P-5 checks that per-feature trust was AVAILABLE to selection, not that selection
  used it.
  - Whether selection shaped the spread is read from the reported contrast Q(e8FP) − Q(e8FPc). The Pc arm has the
    same genes but a constant key.
- **Reported, not predicted:**
  - per world: e8FP − e8F, e16FP − e16F, e8FL − e8F, e8FLc − e8Fc, and Q(P) − Q(Pc);
  - static: e8FP − k8, e8FP − k0, e8FL − k0, e8FLc − k0;
  - every cell (R, SO, lt, Q).

## How paper 13's §4 reads under each outcome (fixed now; the scorer prints OUTCOME)
- **"code appears"** (P-5 HIT and any of P-1..P-4 HIT):
  - Reading: the missing code was an architectural bottleneck. With per-feature precision (P) or a trust floor (L),
    whichever hit, an evolved code carries the world.
  - The title and §4 conclusion then say that the single shared precision of the decoder, not evolution as such,
    blocked the code. §4 names which arm and which world.
- **"no code"** (P-5 HIT, none of P-1..P-4 HIT, and every CODE test CLEARLY fails: R CI upper < 0.02 or SO CI
  upper < 0.55):
  - Reading: no code evolves even with per-feature trust or a trust floor. The general negative holds for this
    encoder/decoder family (linear sign code, k ≤ 16, 400 generations) and is not explained by the single precision.
- **"indeterminate"** (anything else):
  - Includes a fitness edge without sign accuracy, sign accuracy without a fitness edge, or a failed validity check.
  - Reading: §4 states that the architectural question is unresolved, gives the numbers, and makes no general
    claim either way.
- **If P-5 misses** (the genes stay uniform), the arms did not test the idea. The outcome is "indeterminate" by
  rule, and §4 says the per-feature test was not achieved.
- **P-6** is reported in §5 (the mechanism observation), whatever the outcome.

## Manipulation check (designs/mancheck_b41.json)
- **Fields:** FRAME, PREC, FLOOR, MODE, K, REDRAW and REDRAW_G.
- **24 differ pairs.** Per world:
  - P vs Pc; L vs Lc; e16 P vs Pc;
  - each new arm vs its batch 39 counterpart (e8FP vs e8F, e8FL vs e8F, e8FLc vs e8Fc, e16FP vs e16F);
  - e8FP vs e8FL.
- No arm may be byte-identical to its pair.
- The gate is repeated, strict, on the scored runs.

**Smoke results (read before freezing; disclosed):**
- **Mancheck:** PASSED on all 54 jobs plus the reused comparators. The smoke ran 130 generations so that the trust
  floor can bind (lt starts at 2.3). 120 field checks, 24 pairs, 0 identical.
- **Scorer:** ran on the smoke data with one tag. It prints only "written". The output keys and counts were checked
  (6 keys, 32 cells, 22 reported contrasts); no verdict, OUTCOME or value was read.
