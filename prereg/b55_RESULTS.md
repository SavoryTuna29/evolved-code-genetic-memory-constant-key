# Batch 55 results: grounded bit at low mutation load

_Machine-written by qalife_results.py at 2026-12-04 20:43:19 (PIT clock) from the frozen scorer's output. No LLM and no person read the values before this file was written. Any reading or interpretation belongs in a later, dated note; drafts by account 2 are in fleet/c2/work/qalife_drafts/._

**OUTCOME (registered rule): "partial extension"**

## Verdicts

| Test | Verdict |
|---|---|
| V-G | HIT |
| V-K | HIT |
| P-1 | miss |
| P-4 | miss |
| P-2 | miss |
| P-3 | HIT |
| P-5 | HIT |
| P-6 | miss |

## Tests and reported statistics (paired bootstrap, B 10000, seed 12345)

- tests.V-G.R_G1_minus_key: +0.084 [+0.065, +0.105] (pos 30/30)
- tests.V-G.SO0_G1: +0.826 [+0.709, +0.924] (pos 30/30)
- tests.V-K: -0.017 [-0.023, -0.011] (pos 6/30)
- tests.P-1.R_vs_G1: -0.030 [-0.039, -0.020] (pos 5/30)
- tests.P-1.SOR: +0.520 [+0.515, +0.525] (pos 30/30)
- tests.P-1.hit: false
- tests.P-2: -0.030 [-0.039, -0.020] (pos 5/30)
- tests.P-3: +0.020 [+0.014, +0.025] (pos 28/30)
- tests.P-4.R_vs_G1: -0.061 [-0.074, -0.048] (pos 0/30)
- tests.P-4.SOR: +0.531 [+0.527, +0.535] (pos 30/30)
- tests.P-4.hit: false
- tests.P-5: +0.031 [+0.027, +0.035] (pos 30/30)
- tests.P-6: +0.001 [-0.026, +0.023] (pos 25/30)
- reported.R_FG_minus_FG1_g2000: -0.061 [-0.074, -0.048] (pos 0/30)
- reported.SO0_erosion_g2000: +0.041 [-0.016, +0.090] (pos 25/30)
- reported.R_FG_minus_k0_g400: +0.038 [+0.023, +0.053] (pos 22/30)
- reported.R_FG1_minus_k0_g400: +0.067 [+0.048, +0.087] (pos 27/30)

## Cells (means over tags, readout window)

- e8FG_g400.R: 0.8126531467661693
- e8FG_g400.so0: 0.8249203980099502
- e8FG_g400.sor: 0.5200142860696517
- e8FG_g400.lt: -0.24479605472636815
- e8FGc_g400.R: 0.7577954527363187
- e8FGc_g400.so0: 0.49965174129353235
- e8FGc_g400.sor: 0.5003837139303482
- e8FGc_g400.lt: -0.9090925845771145
- e8FG1_g400.R: 0.8421607238805968
- e8FG1_g400.so0: 0.8256243781094528
- e8FG1_g400.sor: 0.5003127960199005
- e8FG1_g400.lt: 0.570990370646766
- e8FG_g2000.R: 0.7813476086086086
- e8FG_g2000.so0: 0.7836846846846847
- e8FG_g2000.sor: 0.5307723598598598
- e8FG_g2000.lt: -0.8007826976976978
- e8FGc_g2000.R: 0.7355145920920921
- e8FGc_g2000.so0: 0.5004644644644646
- e8FGc_g2000.sor: 0.4999926061061061
- e8FGc_g2000.lt: -1.1944220670670669
- e8FG1_g2000.R: 0.8424997652652654
- e8FG1_g2000.so0: 0.8244509509509509
- e8FG1_g2000.sor: 0.49999135635635633
- e8FG1_g2000.lt: 0.4627613338338339
- k0_g400.R: 0.7749341865671642
- k0_g400.so0: 0.5
- k0_g400.sor: 0.5
- k0_g400.lt: 2.2470302238805973

## Provenance (chain record)

- freeze_commit: "56bcff2daf5b3e5b97c457e0e37db0dcdc0b9851"
- run_commits: ["56bcff2d"]
- certify: "ok"
- pool_account: "ACCOUNT submitted 21 | completed 21 {'laptop': 21} | failed 0 | missing 0"
- mancheck: "MANIPULATION CHECK PASSED"
- started: "2026-12-04 19:56:50"
- ended: "2026-12-04 20:43:19"
- host: "laptop"

## Deviations

None recorded by the chain runner.
