# Batch 37 RESULTS: the evolved code's advantage is genetic memory, not a message code
**Note (12-03, paper 13 red-team 2b):** the readings on P-4/P-5 below are superseded by paper 13 draft 3 §3.3 (red-team 1b m3: e8 and e8c are separately evolved populations); numbers unchanged.
(scored 12:21:42 PIT clock, 2026-12-03; prereg designs/b37_code_controls.md, frozen 5879dda at 10:47:36)

**Gates.**
- sha256 of the frozen files: OK.
- Strict mancheck on the scored runs: PASSED (7 differ pairs, 0 identical).
- 42/42 jobs on msi (one determinism class), 30 fresh seeds per arm, paired by seed.
- Deviations D1 and D2 are below. Neither touches a simulator or a readout definition.

## Verdicts (paired bootstrap B 10000, seed 12345; R_late / TR_late = last third of generations)

**Registered predictions**

| ID | Contrast | Mean [95% CI] | Positive seeds | Verdict |
|---|---|---|---|---|
| P-1 (primary) | R e8R − k8R | −0.248 [−0.258, −0.238] | 0/30 | **miss (reversed)** |
| P-2 (primary) | R e4R − k4R | −0.154 [−0.163, −0.145] | 0/30 | **miss (reversed)** |
| P-3 | TR e8R − k8R | −0.156 [−0.170, −0.142] | 0/30 | miss (reversed) |
| P-4 | R e8 − e8c | −0.040 [−0.053, −0.029] | 4/30 | **miss (reversed)** |
| P-5 | R e8 − e8w | +0.387 [+0.349, +0.424] | 30/30 | HIT |
| P-6 | R e8R − k0R | −0.114 [−0.119, −0.108] | 0/30 | miss (reversed) |

**Reported contrasts (not predicted)**

| Contrast | Mean [95% CI] | Positive seeds |
|---|---|---|
| e8 − k8 | +0.241 [+0.224, +0.258] | 30/30 |
| e4 − e4c | −0.020 [−0.032, −0.009] | 9/30 |
| e8c − k0 | +0.503 [+0.487, +0.519] | 30/30 |
| e8w − e8s | +0.035 [−0.000, +0.074] | 16/30 |
| e8 − e8R | +0.550 [+0.471, +0.631] | 30/30 |
| k8 − k8R | +0.061 [−0.018, +0.140] | 17/30 |

**Cells (R / TR)**

| World | Arm | R | TR |
|---|---|---|---|
| Static | e4 | 1.222 | 1.076 |
| Static | e8 | 1.200 | 1.056 |
| Static | e4c | 1.242 | 1.102 |
| Static | e8c | 1.240 | 1.099 |
| Static | e8w | 0.813 | 0.836 |
| Static | e8s | 0.778 | 0.810 |
| Static | k4 | 0.877 | 0.881 |
| Static | k8 | 0.959 | 0.931 |
| Static | k0 | 0.737 | 0.813 |
| Redrawn | e4R | 0.693 | 0.727 |
| Redrawn | e8R | 0.650 | 0.700 |
| Redrawn | k4R | 0.847 | 0.818 |
| Redrawn | k8R | 0.898 | 0.856 |
| Redrawn | k0R | 0.763 | 0.765 |

## Reading (the interpretation was fixed in the prereg)
- **P-1 and P-2 are reversed.** In the redrawn world the evolved code is worse than the fixed code, and worse than
  no culture at all (P-6). The narrow-channel advantage does not survive a changing world.
- **P-4 is reversed.** A constant all-(+1) key decoded by the inherited decoder does as well as the real bits, and
  slightly better. The static-world gain (e8 − k8 +0.24, replicated) is therefore a genetic prior stored in the
  decoder, not information carried by the bits. This is stronger than the prereg's "genetic memory indexed by the
  bits": the bits are not needed as an index either.
- **P-5 HIT, read with P-4:** foreign bits (e8w, e8s) do great harm, while the lineage's own bits do slight harm
  and a constant key does none. The decoder has evolved to tolerate its own lineage's bits. The batch 30 shuffle
  gap measured that harm, not the information content of the bits. Sender quality adds little (e8w − e8s CI
  touches 0).
- **Consequence for paper 13:** the registered branch is "P-1 or P-2 misses". With P-4 also reversed, the
  evolved-code claim does not stand. Whether to write it up as a negative or methods result is the lead's call.

## Deviations
- **D1 (scorer syntax).**
  - The frozen b37_score.py has a missing ")" on line 55, the X-k8-k8R tuple, so it does not run.
  - b37_score_d1.py is byte-identical except for that one character. The diff is one line; the frozen file is
    untouched.
  - The registered scorer was never run on smoke data, so the error was not caught before freezing.
- **D2 (fetch).**
  - remote_pool.py's per-script fetch list has no e1d_ratchet.py entry. Only log.csv and config.json came back.
  - transfer.csv was copied from msi:C:/work/results/j2live/<run>/ with scp after the batch: 42/42.
  - Only P-3 and the TR cells depend on transfer.csv.
  - Follow-up: add e1d to the list once no pool that uses remote_pool.py is running.

**Addendum (12-03, after paper 13 red-team review 1b).** The jobs ran at commit 25d6bb2b, a descendant of the freeze
commit 5879dda; `git diff` between them is empty for every simulator and scorer file this batch uses.
