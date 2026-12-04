# Batch 38: at what rate of world change, if any, does an evolved code beat genetic memory? PRE-REGISTRATION
(written from 12:25:36 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b38_rate_sweep.sha256)

**Why.** Batch 37 (544f1ee) showed that the evolved code's static-world gain is a genetic prior stored in the decoder:
a constant key does as well as the real bits. With the world redrawn every 10 generations, the evolved code is worse
than both the fixed code and no culture. The lead (12-03) set paper 13's new form:
- **Cautionary half:** genetic memory posing as an evolved code (batches 25, 29, 30, 36, 37).
- **General half:** where, if anywhere, evolved codes win once the world changes. This batch, then batch 39 (genetic
  memory blocked by design).

## G25 (related work; 2 searches, 12-03)
- **Classic theory.** Rogers (1988), Boyd & Richerson (1985/1988) and Feldman, Aoki & Kumm (1996, Anthropol. Sci.
  104:209) predict that genetic adaptation wins when the environment changes slowly. Individual learning wins when it
  changes fast. Unbiased social learning can win in between, and cannot persist if the environment changes every
  generation.
- **Our three arms.** They map onto these strategies:
  - genes only: e8Rc, the inherited decoder with a constant key;
  - fixed-code culture plus individual learning: k8R;
  - individual learning only: k0R.
  - The new element is the evolved code (e8R), culture whose code is itself genetic, and the bits-beyond-genes
    contrast.
- **No direct precedent found.** No paper sweeps the rate of change for an evolved signalling code against a
  constant-key control. This is novelty within our reading only, and is not claimed as established.

## Simulator
- **Launcher:** e1e_ratchet.py, a new thin wrapper. It sets e1d_ratchet.REDRAW_G and calls the frozen e1d.run.
  e1d, e1c and e1b are unchanged.
- **Identity check (before freezing, PIT):** e1e with --redraw 10 is cmp-identical to e1d (arm e8R, tag _b37s00,
  30 generations; log.csv and transfer.csv).
- **Registered reuse check (msi):** the G 10 cells of e8R, k8R and k0R are batch 37's runs (same code path, same
  tags, same host). One registered job, e1e_e8R_g10_b38chk_0, reruns batch 37's e8R job 0 through e1e on msi. It must
  be cmp-identical to e1d_e8R_b37_0, or the scorer stops and the G 10 cells are rerun.

## Design
- **Seeds:** batch 37's tags _b37s00..29 for every cell, paired by seed.
- **Run:** 400 generations, msi only (intel-1 class, as batch 37).
- **Rates G:** the world is redrawn every G generations, G ∈ {2, 5, 10, 25, 50, 100, 200}.
- **Arms at every G:**
  - e8R: evolved code, k 8;
  - e8Rc: evolved decoder, constant key;
  - k8R: fixed code, k 8;
  - k0R: no culture.
- **Static-world cells** (G = ∞; batch 37's e8, e8c, k8, k0) are reported, not tested.
- **New jobs:** 75 plus the reuse check = 76, each with 10 seeds.

## Readouts and contrasts (b38_score.py)
- **Readout:** R_late, the mean training reward over generations 267–399, per seed.
- **Contrasts, per seed and G:**
  - A_gene = R(e8Rc) − R(k0R): what the genetic prior is worth;
  - A_cult = R(k8R) − R(k0R): what fixed-code culture is worth;
  - A_bits = R(e8R) − R(e8Rc): what the bits carry beyond the genetic prior;
  - A_code = R(e8R) − R(k8R): evolved code versus fixed code.
- **Bootstrap:** paired over seeds, B 10000, seed 12345.
- **Slopes:** the OLS slope of the per-G means on log2 G, bootstrapped over seeds.

## Predictions

| ID | Prediction | Test | Prior |
|---|---|---|---|
| **P-1 (primary)** | The genetic prior's value rises as change slows. | Slope of A_gene on log2 G > 0, CI excludes 0 | 0.85 |
| **P-2 (primary)** | Crossover: the fixed code beats the evolved code at fast change, and the evolved code wins at slow change. | A_code(G 2) < 0 AND A_code(G 200) > 0, both CIs exclude 0 | 0.40 |
| P-3 | The bits carry knowledge beyond the genetic prior at some rate (the general question). | A_bits > 0 at ≥ 1 G; Holm over 7 G, one-sided bootstrap p, family α 0.025 | 0.20 |
| P-4 | Fixed-code culture's value rises as change slows. | Slope of A_cult on log2 G > 0 | 0.60 |
| P-5 | A genetic prior does harm under fast change. | A_gene(G 2) < 0 | 0.60 |

- **Reported, not predicted:**
  - every cell, R and the late trust gene lt;
  - the per-G CIs of all four contrasts and the slopes of A_bits and A_code;
  - the interpolated crossover G of A_code;
  - transfer (TR) is not scored in this batch.

**Interpretation, fixed now:**
- **P-3 HIT:** an evolved code carries information beyond genes at the listed rates. This is the general half's
  positive result, and batch 39 tests whether it needs a genetic prior at all.
- **P-3 miss:** at no tested rate do the evolved bits beat the genetic prior. Paper 13's general half becomes "an
  evolved code in this model never earns its bits; culture helps only through a fixed, shared code (A_cult)". Batch
  39 then asks whether blocking genetic memory forces a code to evolve.
- **P-2:** reports whether the batch 37 static-world result reverses with the rate of change, and where. It is
  descriptive of the cautionary half.

## Manipulation check (designs/mancheck_b38.json)
- **Fields:** REDRAW_G, MODE, EVOLVED and K per cell.
- **Differ pairs:**
  - within each G: e8R vs e8Rc, e8R vs k8R, k8R vs k0R;
  - within each arm: every adjacent pair of G.
- **Smoke:** 1 seed (_b37s00), 210 generations, all 76 jobs plus the reused batch 37 arms, PIT. 210 generations so
  that G 100 and G 200 differ. Only the mancheck and a run of the scorer on the smoke data (1 tag, the scorer's
  test) were read; no readout was inspected.
- **Scored runs:** the gate is repeated, strict.

**Smoke results (read before freezing; disclosed):**
- **Mancheck:** PASSED. 112 field checks and 39 differ pairs, 0 identical.
- **Scorer:** ran end to end on the smoke data, with TAGS set to ["_b37s00"]. The reuse check passed on the smoke
  copies. The output keys and the 32 cells were present.
- **Disclosure:** the scorer prints its verdict line. With one seed every bootstrap CI collapses to a point, so the
  printed verdicts (all "HIT") carry no information. They were seen and are disclosed. No cell value or contrast was
  read.
