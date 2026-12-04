# Batch 25: an EVOLVED message code in the paper 6 ratchet. Does a narrow channel make it more rule-like? PRE-REGISTRATION
(written from 07:36:19 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b25_evolved_code.sha256)

Lead's queue item 2 (it was skipped earlier in the night and is now run, as the lead noted).
- **Paper 6 (fixed code):** a narrow channel gave a ratchet only with a fixed bit-plane code. The gene p allotted
  the k bits between the general rule and item-specific memos.
- **Here:** the code itself evolves (sender encoder and receiver decoder genes).
- **Question (iterated-learning bottleneck):** does a narrow channel select an evolved code that carries the
  generalisable rule rather than map-specific memos, so the message transfers to new maps?

## G25 (standard web search, 2026-12-03)
- **Kirby, Cornish & Smith 2008 (PNAS):** iterated learning in the laboratory; languages become more learnable and
  structured over generations, through the transmission bottleneck.
- **Ren et al. 2020:** neural iterated learning increases compositionality (topographic similarity).
- **Chaabouni et al. 2020, Kharitonov & Baroni 2020:** compositionality is not tied to generalisation (metric
  issues).
- **Resnick et al. 2019:** capacity and bandwidth limits are needed for compositionality.
- **Raviv et al. 2022:** neural emergent-communication simulations lack limited input and exposure.
- **Our contribution:** an evolved (not learned) code in an evolving population, with a fixed-code control at
  matched bandwidth. "Rule-likeness" is measured functionally, as the share of the cultural gain that transfers to
  new maps.

## Simulator: e1c_ratchet.py
e1b_ratchet.py (paper 6, frozen) imported UNCHANGED for the world, life, selection, trust, transfer test and
ceiling. New: evolved code arms e<k>.
- **Sender:** encoder E (k × 80) maps z = [rule estimate (16); item memos (64)] to k sign bits.
- **Receiver:** decoder D (80 × k) maps the bits to a rule prior and item-memo priors.
- **Inheritance:** the child decodes the parent's bits with its own inherited and mutated decoder (SD_D 0.02); the
  encoder mutates with SD_E 0.05.
- **Founders:** E ~ N(0, 1), D = 0, so there is no culture at generation 0.
- **Fixed arms k<k>:** call e1b's encode unchanged.
- **Same seeds as e1b for the same tag**, so arms are paired.

**Smoke (one seed _x0, 150 generations; disclosed):** R e16 0.70 / k16 0.75 / k0 0.46; transfer TR e16 0.84 /
k16 0.73 / k0 0.63; e64 slower (R 0.58).

## Stage 1: GATE (pilot; registered here)
- **Runs:** e16 and k0, 6 pilot seeds (_bp0.._bp5), 400 generations, msi.
- **PASS iff** R_late(e16) − R_late(k0) > 0 with a paired bootstrap CI excluding 0 (an evolved code works).
- **If it FAILS:** stop and report.

## Stage 2: confirmatory (run only if the gate passes)
- **Arms:** e4, e8, e16, e64; k4, k8, k16, k64; k0.
- **Runs:** 30 fresh seeds (_b25s00..29), 400 generations; 27 jobs, msi only (e1b is host-class sensitive;
  msi = intel-1).

## Readouts (b25_score.py; last third of generations)
- R_late (training reward) and TR_late (transfer reward on 3 fresh maps).
- Per tag, the gains over k0: dR and dT.
- **Rule-likeness:** RL = dT / (dR + dT). Undefined if dR + dT ≤ 0 (registered undefined state; listed and
  dropped).

| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | RL(e8) − RL(e64) > 0 (narrow channel → more rule-like evolved code) | 0.55 |
| **P-2 (primary)** | TR_late(e16) − TR_late(k16) > 0 (the evolved code transfers better than the fixed one at the same narrow k) | 0.5 |
| P-3 | R_late(e64) − R_late(k64) < 0 (at a wide channel the evolved code trains worse: too many genes to evolve) | 0.6 |
- Paired bootstrap over tags, B 10000, seed 12345. HIT = registered direction with the 95% CI excluding 0.
- **Reported:** every arm's R, TR and RL; rule_share and dec_rule (encoder and decoder weight on rule vs memo).

## Manipulation check (designs/mancheck_b25.json)
- **Fields:** EVOLVED and K per arm.
- **Differ pairs:** e16 vs k16, e8 vs e64, e64 vs k64, e4 vs k0.
- **Smoke (6 generations, all 9 arms):** PASSED. Gate on the scored runs, strict.
