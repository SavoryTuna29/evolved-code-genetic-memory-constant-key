# Red team: paper 13 v6, changed material only (account 2, 2026-12-05)

**Method.** I checked the v6 changes against the frozen preregs, RESULTS files, `numbers.txt`, score JSONs, run logs and the earlier batch red teams. My helpers only read logs: `probe.py` and `fold53.py` (bootstrap B 10000, seed 12345). No simulator was run.

**What passes.**
- Every number and label in §4.9, the abstract's v6 sentences and §4.4 matches `numbers.txt`. All four OUTCOMEs are quoted exactly, lead their blocks and follow the frozen cascades. Every HIT/miss is correct, and so is the batch count (17).
- **Code:** with line endings normalised, the `e1p_ratchet.py` − `e1o_ratchet.py` diff is only the S flag (`Dn[:, 0, 1:] = 0` comes after the full mutation draw, so the streams are unchanged), `--sd-e`/`--sd-d` (defaulting to `C.SD_E`/`C.SD_D`) and the config fields. Without S and at the defaults, the code path is e1o's, as the prereg's identity claim says.

## MAJOR

**M1. "Most of the erosion" and "preserves the grounded bit" depend on raw SO0. The batch 53 red team's M1 was not taken.**
- *Where:* abstract l.155–156 ("it preserves the grounded bit's accuracy"); §4.4 l.469–470 ("Most of that erosion… preserves the bit"); §4.9 l.772 and l.834–835; §7 l.911.
- *Evidence (`fold53.py`, post hoc):* raw SO0 is bimodal from wrong-sign lock-in (400 generations: 6/30 tags in e8FG1, 5/30 in e8FGS and in e8FG). Folded around 0.5, P-2 is +0.117 [+0.070, +0.166] at 400 and +0.140 [+0.082, +0.200] at 2000: a detected residual erosion. The folded shield share is 0.118/0.235 ≈ 0.50, not 0.80.
- *Fix:* keep "decoder route".
  - In §4.4 and §4.9, write "Under the registered (raw) SO0, most of…".
  - Add to batch 53's block: "Post hoc (not registered): SO0 is bimodal (wrong-sign lock-in in 5–6 of 30 tags per arm). Folded around 0.5, residual erosion under the shield is detected (+0.117 [+0.070, +0.166] at 400), and the shield accounts for about half."
  - In the abstract, §4.4 and l.835, replace "preserves" with "detectably restores much of".

**M2. Cross-batch, cross-host inferences appear without a flag, including inside a "registered" reading.**
- *Where:*
  - §4.9 l.834–835, under "Reading (registered labels…)": "Shielding them, **or lowering the load**, preserves the bit".
  - §4.4 l.470–471: "At low load, the erosion is not detected and **the cost is smaller**".
  - abstract l.157–158: "post hoc and across batches" (hosts are not mentioned).
  - §4.9 l.793: "Lower load reduces the erosion and the cost" (a causal claim).
- *Evidence:*
  - Batch 55 has no standard-load arm. Its P-6 is a miss, which is not preservation relative to anything.
  - "Smaller" compares laptop on seeds _b55 with msi on seeds _b52.
  - Absolute levels move a lot between seed sets on identical configs: k0 R (266–399) is 0.700 in batch 54 and 0.852 in batch 56 (`probe.py`). Paired differences are less exposed to this, but not immune.
  - L2 also lowers the per-birth decode noise on the grounded column (batch 55 red team M-3), so "load" is two manipulations.
- *Fix:*
  - Drop "or lowering the load" from l.834–835 and add a separate bullet: "Post hoc (not registered), across batches and hosts: at low load no erosion is detected and the cost is about a fifth of batch 52's."
  - In §4.4 and the abstract, write "(post hoc, across batches and hosts)".
  - In l.793, write "consistent with lower load reducing…" and add: "L2 lowers both heritable mutation and per-birth decode noise on the grounded column; this design cannot separate them."

**M3. The provenance box gives the wrong job count.**
- *Where:* l.102, "all 93 jobs".
- *Evidence:* the queues have 24 + 27 + 21 + 15 = **87** jobs. The RESULTS `pool_account` lines and the 87 shipped run directories agree.
- *Fix:* change it to "all 87 jobs".

## MINOR

**m1. "The gain grows" is still read as progress in the abstract and §4.4. The batch 54 red team's M1 was only half taken.**
- *Where:* abstract l.146 and §4.4 l.465.
- *Evidence:* §4.9 l.809–811 shows, post hoc, that the L3 rise is the key twin falling (−0.011) while the bits arm stays flat (−0.002).
- *Fix:*
  - In the abstract, after "(+0.009 in reward, at the lowest load)", add "; post hoc, it comes from the constant-key twin getting worse, not the bits improving".
  - In §4.4, change the text to "only at the lowest load, only a little, and (post hoc) through the key twin's decline".

**m2. The longer-runs limitation is closed only partly, and the scope does not say so.**
- *Where:* version line l.47–48; §4.4 l.465–466 and l.473; §4.9 l.830.
- *Evidence:* the 10000-generation runs cover L1 and L2 only. L3, the only level with a registered gain, and D05 stop at 2000. Batch 39's k 16 and changing-world arms are still at 400.
- *Fixes:*
  - **Scope:** add "frame F, k 8, static world" wherever "these loads, in this decoder family" appears.
  - **§4.4 l.473:** write "a run longer than 10000 generations at L1/L2, or 2000 at D05/L3 and in the grounded setup; k 16 or a changing world beyond 400 generations".

**m3. "Four loads" are three distinct controls. The batch 54 red team's M2 was not taken.**
- *Evidence (`probe.py`):* the e8Fc logs at D05 and L2 are identical in R, R5, O, lt, sign_ok and dec_rule, and differ only in rule_share. The cells are equal (0.66787) and so are the O.q key values. The manipulation check passed only on rule_share.
- *Fix:* add one sentence to batch 54's Design: "Under the constant key, encoder SD is inert, so D05 and L2 share one control trajectory (identical in every scored column)."

**m4. The shield does not isolate route 1.**
- *Where:* §4.8 l.737; §4.9 l.772–774.
- *Evidence:* S also zeroes those decoder entries at the parent's own decode, when the parent was a child (code l.118–119). So parents learn under a clean feature-0 prior. P-1 therefore includes the part of route 2 that runs through feature-0 noise. P-2 tests only the rest of route 2 (trust, other features).
- *Fix:* replace l.737 "would remove only the first route" with "removes the first route and its downstream effect on parents' feature-0 estimates". In l.774, write "Route 2 through other channels (trust, other features) is not detected…".

**m5. Stale statements.**
- **§4.8 l.731:** "The from-scratch arms of batches 39, 48 and 51 were not run beyond 400 generations." Add "(until version 6: §4.9, batches 54 and 56)".
- **§9 l.968:** `e1n_ratchet.py` is listed for batch 51 only. Add "also batches 54 and 56, unchanged".
- **§2 l.244–246:** the host paragraph covers only batches 25–41, and its "Every comparison is within one class" is now contradicted by §4.9. Add nucbox and laptop, and write "Every registered comparison…".

**m6. The host-class claim is unsupported.**
- *Where:* §7 l.914, "four hosts (two Intel, two AMD, with different numerical classes)".
- *Evidence:* PIT (§2) and nucbox (b54 prereg) are both labelled amd-1. No document gives laptop's class.
- *Fix:* "msi (intel-1), PIT and nucbox (amd-1), laptop (class not recorded)", or record laptop's class.

**m7. Both arms sit below no culture. The batch 54 m1 and batch 56 M2 points were not taken.**
- *Evidence:* e8F − k0 is −0.026 (D05) and −0.025 (L2) in batch 54, and −0.110 at L2 in batch 56 [H/J.per_level.*.e8F_minus_k0]. The key twin is below k0 at every level, and the VAL gate is one-sided.
- *Fix:* add to §4.9's Reading: "At every load, both the bits and the key arm earn less than no channel (except L3 bits, +0.006, CI includes 0) [H/J.per_level.*]."

**m8. One number has no label.**
- *Where:* l.793, "−0.137 at the standard load".
- *Fix:* append [M.tests.P-2].

## NIT

- **n1.** Batch 53 P-5/P-6 (l.768): name the contrast "R(e8FG1) − R(e8FGS) is +0.117…". Batch 55 uses the opposite sign, R(e8FG) − R(e8FG1), so readers will misread the direction.
- **n2.** Abstract l.156: "reward is unchanged" should read "reward is not detectably changed". At 2000 the CI is [−0.003, +0.030].
- **n3.** l.806: the D05 GROW upper bound is −0.00004 and depends on the bootstrap seed (batch 54 red team m2). Write "[−0.019, 0.000]; the upper bound is at zero".
- **n4.** l.765: the shield-share CI should carry the caveat "the denominator's bootstrap distribution reaches near zero".
- **n5.** §7 l.891: batch 54 ran 2000 only, and batches 52, 53 and 55 ran 400 and 2000. Say so.

**Earlier red teams.**
- **Taken:** b53 M2 and M3; b54 M1 (in §4.9 only); b55 M-1 and M-2; b56 M1, M3 and M4.
- **Not taken:** b53 M1, m4 and m5 (here M1 and n4); b54 M1 in the abstract and §4.4 (m1); b54 M2 (m3); b54 m1 and b56 M2 (m7); b55 M-3 (M2).

**Verdict: ready for the lead's read after fixes.** Fix M1–M3 first: they cover the strength of "most of the erosion", unflagged cross-batch claims and a provenance count. Every registered number and OUTCOME is correct, and the code diff matches its description.
