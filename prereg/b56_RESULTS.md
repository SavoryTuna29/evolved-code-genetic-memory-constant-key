# Batch 56 results: very long runs from scratch (10000 generations)

_Machine-written by qalife_results.py at 2026-12-04 23:55:55 (PIT clock) from the frozen scorer's output. No LLM and no person read the values before this file was written. Any reading or interpretation belongs in a later, dated note; drafts by account 2 are in fleet/c2/work/qalife_drafts/._

**OUTCOME (registered rule): "no code and no growth by 10000 generations"**

## Verdicts

| Test | Verdict |
|---|---|
| VAL.L1 | HIT |
| VAL.L2 | HIT |
| P-1 | miss |
| P-2 | HIT |
| P-3 | miss |
| P-4 | miss |

## Tests and reported statistics (paired bootstrap, B 10000, seed 12345)

- per_level.L1.A.late: -0.312 [-0.334, -0.284] (pos 1/30)
- per_level.L1.A.mid: -0.131 [-0.148, -0.114] (pos 1/30)
- per_level.L1.A.early: -0.014 [-0.022, -0.005] (pos 9/30)
- per_level.L1.SO.late: +0.506 [+0.504, +0.509] (pos 30/30)
- per_level.L1.SO.mid: +0.514 [+0.512, +0.517] (pos 30/30)
- per_level.L1.SO.early: +0.518 [+0.515, +0.521] (pos 30/30)
- per_level.L1.GROW.mid: -0.181 [-0.199, -0.161] (pos 1/30)
- per_level.L1.GROW.early: -0.299 [-0.320, -0.270] (pos 1/30)
- per_level.L1.key_minus_k0: -0.063 [-0.106, -0.024] (pos 8/30)
- per_level.L1.e8F_minus_k0: -0.375 [-0.422, -0.328] (pos 0/30)
- per_level.L1.valid: true
- per_level.L1.code: false
- per_level.L2.A.late: -0.046 [-0.064, -0.027] (pos 6/30)
- per_level.L2.A.mid: +0.019 [+0.010, +0.029] (pos 22/30)
- per_level.L2.A.early: +0.015 [+0.009, +0.020] (pos 26/30)
- per_level.L2.SO.late: +0.532 [+0.528, +0.535] (pos 30/30)
- per_level.L2.SO.mid: +0.533 [+0.529, +0.538] (pos 30/30)
- per_level.L2.SO.early: +0.522 [+0.519, +0.526] (pos 30/30)
- per_level.L2.GROW.mid: -0.065 [-0.077, -0.051] (pos 2/30)
- per_level.L2.GROW.early: -0.061 [-0.079, -0.041] (pos 2/30)
- per_level.L2.key_minus_k0: -0.064 [-0.082, -0.046] (pos 4/30)
- per_level.L2.e8F_minus_k0: -0.110 [-0.127, -0.092] (pos 1/30)
- per_level.L2.valid: true
- per_level.L2.code: false

## Cells (means over tags, readout window)

- e8F_L1_late.R: 0.47702354205420555
- e8F_L1_late.sign_ok: 0.5064373161316132
- e8F_L1_late.lt: -3.0959497387738777
- e8F_L1_mid.R: 0.6115411866866866
- e8F_L1_mid.sign_ok: 0.5140954284284285
- e8F_L1_mid.lt: -2.3324382512512516
- e8F_L1_early.R: 0.7459295771144279
- e8F_L1_early.sign_ok: 0.517873184079602
- e8F_L1_early.lt: -1.6412820373134331
- e8F_L2_late.R: 0.7421941410141013
- e8F_L2_late.sign_ok: 0.5317553306330634
- e8F_L2_late.lt: -1.6557220530053003
- e8F_L2_mid.R: 0.827129177177177
- e8F_L2_mid.sign_ok: 0.5330408603603604
- e8F_L2_mid.lt: -1.049503084084084
- e8F_L2_early.R: 0.8514364975124378
- e8F_L2_early.sign_ok: 0.5220175472636815
- e8F_L2_early.lt: -0.6574406592039801
- e8Fc_L1_late.R: 0.789045894789479
- e8Fc_L1_late.sign_ok: 0.4999908454845484
- e8Fc_L1_late.lt: -1.9713489604960495
- e8Fc_L1_mid.R: 0.7428173758758759
- e8Fc_L1_mid.sign_ok: 0.500034502002002
- e8Fc_L1_mid.lt: -1.9587592272272272
- e8Fc_L1_early.R: 0.7594446293532339
- e8Fc_L1_early.sign_ok: 0.4996492388059702
- e8Fc_L1_early.lt: -1.628248992537313
- e8Fc_L2_late.R: 0.7882074009400939
- e8Fc_L2_late.sign_ok: 0.5000924544454446
- e8Fc_L2_late.lt: -1.572831223822382
- e8Fc_L2_mid.R: 0.8081029764764766
- e8Fc_L2_mid.sign_ok: 0.5000511526526527
- e8Fc_L2_mid.lt: -1.2544062507507507
- e8Fc_L2_early.R: 0.8368404726368159
- e8Fc_L2_early.sign_ok: 0.49991128606965174
- e8Fc_L2_early.lt: -0.8256973208955226
- k0_late.R: 0.8518789707970796
- k0_mid.R: 0.852101051051051
- k0_early.R: 0.8518710298507464

## Provenance (chain record)

- freeze_commit: "56bcff2daf5b3e5b97c457e0e37db0dcdc0b9851"
- run_commits: ["56bcff2d"]
- certify: "ok"
- pool_account: "ACCOUNT submitted 15 | completed 15 {'msi': 15} | failed 0 | missing 0"
- mancheck: "MANIPULATION CHECK PASSED"
- started: "2026-12-04 20:43:56"
- ended: "2026-12-04 23:55:55"
- host: "msi"

## Deviations

None recorded by the chain runner.
