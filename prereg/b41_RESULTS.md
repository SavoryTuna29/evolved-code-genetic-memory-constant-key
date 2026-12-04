# Batch 41 RESULTS: per-feature trust and a trust floor do not rescue the code; OUTCOME "no code"
**Note (12-03, paper 13 red-team 2b):** reading 3 is qualified in paper 13 §5 ("given a decoder that cannot silence its output"); every R contrast is negative (every CI upper < −0.002, stronger than the "< 0.02" below); R_late = generations 266–399 (erratum: was 267–399). Numbers unchanged.
(scored 17:20 PIT clock, 2026-12-03; prereg designs/b41_precision.md, frozen 4b8b2db at 15:55:59, before any b41 run)

**Gates.**
- Hashes OK (10 files).
- Strict mancheck PASSED; every pair 0 byte-identical.
- 54/54 jobs on msi, 0 failed; 30 paired seeds; comparators are the batch 39 runs (same arms, seeds and frame).
- No deviations.

## Verdicts (paired bootstrap B 10000, seed 12345; R_late = generations 267–399)
CODE(x, y) = R(x) − R(y) CI lower > 0 AND SO(x) mean ≥ 0.60 with CI lower > 0.55.

| ID | Prediction | R contrast | SO(x) | Verdict |
|---|---|---|---|---|
| P-1 (primary) | CODE(e8FP, e8FPc), static | −0.035 [−0.044, −0.026], 2/30 | 0.514 [0.511, 0.518] | **miss (clear)** |
| P-2 (primary) | CODE(e8FL, e8FLc), static | −0.027 [−0.045, −0.009], 10/30 | 0.518 [0.516, 0.521] | **miss (clear)** |
| P-3 | CODE(e8RFP, e8RFPc), G 10 or G 50 | G 10 −0.008 [−0.013, −0.003]; G 50 −0.017 [−0.026, −0.010] | 0.509 / 0.509 | **miss (clear)** |
| P-4 | CODE(e16FP, e16FPc), static | −0.067 [−0.076, −0.059], 0/30 | 0.511 [0.509, 0.514] | **miss (clear)** |
| P-5 (validity) | Q_late(e8FP) CI lower ≥ 0.25 | Q 0.921 [0.877, 0.965] | – | **HIT** |
| P-6 | R(e8FLc) − R(e8Fc) > 0, static | −0.043 [−0.059, −0.028], 5/30 | – | **miss (reversed)** |

**OUTCOME (pre-registered rule): "no code".** P-5 HIT; none of P-1..P-4 HIT; every CODE test clearly fails
(every SO CI upper < 0.55, and every R CI upper < 0.02).

**Reported contrasts (registered, no verdict)**
- **Precision genes vs batch 39's single precision (static):** e8FP − e8F +0.026 [+0.017, +0.035] (26/30);
  e16FP − e16F +0.016 [+0.009, +0.023].
  - Under change they cost: G 10 e8FP − e8F −0.021, G 50 −0.020; e16 similar.
- **Trust floor:** e8FL − e8F −0.054 (2/30) static; −0.071 at G 10; −0.069 at G 50. e8FLc − e8Fc −0.043 to −0.065.
- **Did selection shape the spread?** Q(e8FP) − Q(e8FPc) static +0.006 [−0.054, +0.072]; e16 −0.019;
  G 10 −0.027; G 50 +0.062 [+0.006, +0.119] (e8 only; e16 +0.023, CI spans 0). No consistent sign.
- **Against culture baselines (static):** e8FP − k8 −0.286 (0/30); e8FP − k0 −0.064 (0/30); e8FL − k0 −0.144;
  e8FLc − k0 −0.117.

**Cells (R_late; SO = decoded sign accuracy; lt = trust gene)**
| World | e8FP | e8FPc | e16FP | e16FPc | e8FL | e8FLc | e8F (b39) | e8Fc (b39) |
|---|---|---|---|---|---|---|---|---|
| Static | 0.673 | 0.708 | 0.602 | 0.670 | 0.593 | 0.620 | 0.647 | 0.664 |
| G 10 | 0.623 | 0.631 | 0.569 | 0.590 | 0.573 | 0.583 | 0.644 | 0.648 |
| G 50 | 0.590 | 0.607 | 0.541 | 0.565 | 0.541 | 0.557 | 0.609 | 0.614 |

Static comparators: k0 0.737, k8 0.959. SO with bits 0.507–0.518 in every evolved arm; with the constant key 0.500.
Trust gene lt stays negative in every arm (−1.0 to −2.3), including the floor arms, where the gene drifts below
the floor it cannot use.

## Reading (as fixed in the prereg)
1. **No code evolves even with per-feature trust or a trust floor.** The general negative of batch 39 holds for this
   encoder/decoder family (linear sign code, k ≤ 16, 400 generations), and it is not explained by the single
   shared decoder precision.
2. **The validity check passed, but only in the weak sense the prereg disclosed.** The precision genes spread
   across features (Q ≈ 0.9), but the bits and the constant key spread them equally, so there is no evidence that
   selection used per-feature trust to read a code.
3. **The trust floor hurts (P-6 reversed; reported in paper 13 §5).** Forcing the decoded prior to at least unit
   precision makes every arm worse, with bits or a constant key, static or changing. The trust collapse seen in
   batch 39 is therefore adaptive: the decoded message is close to noise, and discounting it is the best response.
   This contradicts the post hoc batch 39 idea that the collapse itself was the bottleneck.
4. **Post hoc (not registered):** per-feature precision helps a little in a static world (+0.026) and helps the
   constant key more (e8FPc − e8Fc +0.044), which fits a per-feature genetic prior leaking past the frame rather than
   a code. It still stays below no culture (k0) in every arm.
