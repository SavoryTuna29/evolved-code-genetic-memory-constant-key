# Batch 53 results: shielded decoder

_Machine-written by qalife_results.py at 2026-12-04 20:43:56 (PIT clock) from the frozen scorer's output. No LLM and no person read the values before this file was written. Any reading or interpretation belongs in a later, dated note; drafts by account 2 are in fleet/c2/work/qalife_drafts/._

**OUTCOME (registered rule): "decoder route"**

## Verdicts

| Test | Verdict |
|---|---|
| V-G | HIT |
| V-E | HIT |
| V-K | HIT |
| P-1 | HIT |
| P-2 | miss |
| P-3 | HIT |
| P-4 | miss |
| P-5 | HIT |
| P-6 | HIT |

## Tests and reported statistics (paired bootstrap, B 10000, seed 12345)

- tests.V-G.R_G1_minus_key: +0.115 [+0.098, +0.132] (pos 30/30)
- tests.V-G.SO0_G1: +0.773 [+0.655, +0.879] (pos 30/30)
- tests.V-E: +0.137 [+0.052, +0.214] (pos 22/30)
- tests.V-K: -0.080 [-0.093, -0.068] (pos 0/30)
- tests.P-1: +0.110 [+0.074, +0.146] (pos 25/30)
- tests.P-3: +0.177 [+0.128, +0.225] (pos 26/30)
- tests.P-2: +0.027 [-0.038, +0.091] (pos 21/30)
- tests.P-4: +0.033 [-0.054, +0.115] (pos 21/30)
- tests.P-5: +0.117 [+0.105, +0.130] (pos 30/30)
- tests.P-6: +0.229 [+0.197, +0.258] (pos 29/30)
- reported.shield_share_of_erosion_g400: +0.801 [+0.540, +1.665]
- reported.R_FGS_minus_FG_g400: +0.001 [-0.007, +0.007] (pos 18/30)
- reported.SOR_FGS_minus_FG1_g400: +0.021 [+0.018, +0.024] (pos 29/30)
- reported.shield_share_of_erosion_g2000: +0.843 [+0.593, +1.481]
- reported.R_FGS_minus_FG_g2000: +0.012 [-0.003, +0.030] (pos 16/30)
- reported.SOR_FGS_minus_FG1_g2000: +0.016 [+0.014, +0.019] (pos 30/30)
- reported.SO0_FGS_2000_minus_400: -0.003 [-0.029, +0.029] (pos 9/30)

## Cells (means over tags, readout window)

- e8FG_g400.R: 0.7122062736318406
- e8FG_g400.so0: 0.6353880597014926
- e8FG_g400.sor: 0.5210567288557213
- e8FG_g400.lt: -1.4040777661691544
- e8FGS_g400.R: 0.7128687388059701
- e8FGS_g400.so0: 0.7453606965174129
- e8FGS_g400.sor: 0.5207292039800995
- e8FGS_g400.lt: -1.4222427686567165
- e8FG1_g400.R: 0.8301394950248756
- e8FG1_g400.so0: 0.7726442786069653
- e8FG1_g400.sor: 0.5001025472636816
- e8FG1_g400.lt: 0.09388232338308457
- e8FG_g2000.R: 0.5890645555555556
- e8FG_g2000.so0: 0.5662557557557558
- e8FG_g2000.sor: 0.5150793888888889
- e8FG_g2000.lt: -2.3916175375375373
- e8FGS_g2000.R: 0.6006925365365366
- e8FGS_g2000.so0: 0.7428518518518518
- e8FGS_g2000.sor: 0.515971954954955
- e8FGS_g2000.lt: -2.140337184184184
- e8FG1_g2000.R: 0.8299333358358358
- e8FG1_g2000.so0: 0.7756556556556556
- e8FG1_g2000.sor: 0.4998390365365365
- e8FG1_g2000.lt: 0.11385079379379379
- e8FGSc_g400.R: 0.714674972636816
- e8FGSc_g400.so0: 0.49887810945273625
- e8FGSc_g400.sor: 0.49988288059701486
- e8FGSc_g400.lt: -1.564770039800995
- k0_g400.R: 0.7947775547263681
- k0_g400.so0: 0.5
- k0_g400.sor: 0.5
- k0_g400.lt: 2.4922977213930344

## Provenance (chain record)

- freeze_commit: "56bcff2daf5b3e5b97c457e0e37db0dcdc0b9851"
- run_commits: ["56bcff2d"]
- certify: "ok"
- pool_account: "ACCOUNT submitted 24 | completed 24 {'msi': 24} | failed 0 | missing 0"
- mancheck: "MANIPULATION CHECK PASSED"
- started: "2026-12-04 19:56:50"
- ended: "2026-12-04 20:43:56"
- host: "msi"

## Deviations

None recorded by the chain runner.
