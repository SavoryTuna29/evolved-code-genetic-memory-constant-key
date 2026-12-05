# Batch 54 results: longer runs at low load, from scratch (2000 generations)

_Machine-written by qalife_results.py at 2026-12-04 21:02:24 (PIT clock) from the frozen scorer's output. No LLM and no person read the values before this file was written. Any reading or interpretation belongs in a later, dated note; drafts by account 2 are in fleet/c2/work/qalife_drafts/._

**OUTCOME (registered rule): "the gain grows, no code"**

## Verdicts

| Test | Verdict |
|---|---|
| VAL.L1 | HIT |
| VAL.D05 | HIT |
| VAL.L2 | HIT |
| VAL.L3 | HIT |
| P-1 | miss |
| P-2 | HIT |
| P-3 | HIT |
| P-4 | HIT |

## Tests and reported statistics (paired bootstrap, B 10000, seed 12345)

- holm_P1: ["L3"]
- code_P1: []
- holm_P3: ["L3"]
- per_level.L1.A.late: -0.147 [-0.161, -0.134] (pos 0/30)
- per_level.L1.A.early: -0.026 [-0.033, -0.018] (pos 3/30)
- per_level.L1.SO.late: +0.509 [+0.508, +0.511] (pos 30/30)
- per_level.L1.SO.early: +0.517 [+0.515, +0.519] (pos 30/30)
- per_level.L1.GROW.early: -0.122 [-0.133, -0.110] (pos 0/30)
- per_level.L1.key_minus_k0: -0.068 [-0.097, -0.038] (pos 6/30)
- per_level.L1.e8F_minus_k0: -0.215 [-0.239, -0.192] (pos 0/30)
- per_level.L1.valid: true
- per_level.L1.code: false
- per_level.D05.A.late: +0.007 [-0.004, +0.019] (pos 17/30)
- per_level.D05.A.early: +0.016 [+0.011, +0.022] (pos 25/30)
- per_level.D05.SO.late: +0.528 [+0.523, +0.532] (pos 30/30)
- per_level.D05.SO.early: +0.521 [+0.516, +0.525] (pos 30/30)
- per_level.D05.GROW.early: -0.010 [-0.019, -0.000] (pos 10/30)
- per_level.D05.key_minus_k0: -0.033 [-0.040, -0.025] (pos 2/30)
- per_level.D05.e8F_minus_k0: -0.026 [-0.035, -0.017] (pos 5/30)
- per_level.D05.valid: true
- per_level.D05.code: false
- per_level.L2.A.late: +0.008 [-0.001, +0.017] (pos 16/30)
- per_level.L2.A.early: +0.016 [+0.012, +0.021] (pos 28/30)
- per_level.L2.SO.late: +0.528 [+0.524, +0.531] (pos 30/30)
- per_level.L2.SO.early: +0.523 [+0.519, +0.526] (pos 30/30)
- per_level.L2.GROW.early: -0.008 [-0.016, -0.001] (pos 12/30)
- per_level.L2.key_minus_k0: -0.033 [-0.040, -0.025] (pos 2/30)
- per_level.L2.e8F_minus_k0: -0.025 [-0.032, -0.018] (pos 3/30)
- per_level.L2.valid: true
- per_level.L2.code: false
- per_level.L3.A.late: +0.016 [+0.009, +0.024] (pos 23/30)
- per_level.L3.A.early: +0.007 [+0.003, +0.012] (pos 20/30)
- per_level.L3.SO.late: +0.524 [+0.519, +0.530] (pos 30/30)
- per_level.L3.SO.early: +0.513 [+0.508, +0.518] (pos 30/30)
- per_level.L3.GROW.early: +0.009 [+0.004, +0.015] (pos 21/30)
- per_level.L3.key_minus_k0: -0.011 [-0.015, -0.006] (pos 5/30)
- per_level.L3.e8F_minus_k0: +0.006 [-0.000, +0.013] (pos 15/30)
- per_level.L3.valid: true
- per_level.L3.code: false

## Cells (means over tags, readout window)

- e8F_L1_late.R: 0.48562375425425425
- e8F_L1_late.sign_ok: 0.509484503003003
- e8F_L1_late.lt: -2.7088274079079073
- e8F_L1_early.R: 0.6028181243781094
- e8F_L1_early.sign_ok: 0.5170331417910449
- e8F_L1_early.lt: -1.582921699004975
- e8F_D05_late.R: 0.6745933923923922
- e8F_D05_late.sign_ok: 0.527757595095095
- e8F_D05_late.lt: -1.0350552122122123
- e8F_D05_early.R: 0.7005083084577115
- e8F_D05_early.sign_ok: 0.5205417661691543
- e8F_D05_early.lt: -0.5367998009950249
- e8F_L2_late.R: 0.6756041511511512
- e8F_L2_late.sign_ok: 0.5275205755755755
- e8F_L2_late.lt: -0.9985879894894893
- e8F_L2_early.R: 0.7002644726368159
- e8F_L2_early.sign_ok: 0.5226314477611941
- e8F_L2_early.lt: -0.5937796666666666
- e8F_L3_late.R: 0.7064753853853852
- e8F_L3_late.sign_ok: 0.5244757647647648
- e8F_L3_late.lt: -0.4982946286286287
- e8F_L3_early.R: 0.7080966019900496
- e8F_L3_early.sign_ok: 0.513432512437811
- e8F_L3_early.lt: -0.24701325373134328
- e8Fc_L1_late.R: 0.6328738918918918
- e8Fc_L1_late.sign_ok: 0.5000922112112112
- e8Fc_L1_late.lt: -1.7911246481481484
- e8Fc_L1_early.R: 0.6284897562189056
- e8Fc_L1_early.sign_ok: 0.49996266417910445
- e8Fc_L1_early.lt: -1.4917178159203976
- e8Fc_D05_late.R: 0.6678704089089088
- e8Fc_D05_late.sign_ok: 0.49992950400400404
- e8Fc_D05_late.lt: -1.1251969794794796
- e8Fc_D05_early.R: 0.6841980746268657
- e8Fc_D05_early.sign_ok: 0.4996994626865671
- e8Fc_D05_early.lt: -0.715060355721393
- e8Fc_L2_late.R: 0.6678704089089088
- e8Fc_L2_late.sign_ok: 0.49992950400400404
- e8Fc_L2_late.lt: -1.1251969794794796
- e8Fc_L2_early.R: 0.6841980746268657
- e8Fc_L2_early.sign_ok: 0.4996994626865671
- e8Fc_L2_early.lt: -0.715060355721393
- e8Fc_L3_late.R: 0.6899867862862864
- e8Fc_L3_late.sign_ok: 0.4998806991991991
- e8Fc_L3_late.lt: -0.6943337607607607
- e8Fc_L3_early.R: 0.7007410621890546
- e8Fc_L3_early.sign_ok: 0.5002502164179105
- e8Fc_L3_early.lt: -0.3521741119402986
- k0_late.R: 0.7006105330330332
- k0_early.R: 0.7003448208955224

## Provenance (chain record)

- freeze_commit: "56bcff2daf5b3e5b97c457e0e37db0dcdc0b9851"
- run_commits: ["56bcff2d"]
- certify: "ok"
- pool_account: "ACCOUNT submitted 27 | completed 27 {'nucbox': 27} | failed 0 | missing 0"
- mancheck: "MANIPULATION CHECK PASSED"
- started: "2026-12-04 19:56:50"
- ended: "2026-12-04 21:02:24"
- host: "nucbox"

## Deviations

None recorded by the chain runner.
