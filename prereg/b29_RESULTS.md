# Batch 29 results (scored 2026-12-03 09:06:49 PIT clock): evolved codes beat the fixed code through a narrow channel (confirmed)

- **Gates:**
  - 20 of 20 jobs rc 0 on PIT. Manipulation gate PASSED: 4 differ pairs, 0 identical.
  - Hashes: every registered file matches except e1c_ratchet.py in the working tree, which by then held batch 30's
    version.
  - **Deviation D1** (designs/b29_deviations.md), handled as registered:
    - Two jobs ran the edited file: e1c_k4_b29_0 and e1c_k4_b29_1, identified by code_crc32.
    - Both were re-run with the frozen file (sha256 737b38b7…, matching the registered hash) on PIT, into
      runs/b29_d1_frozen/.
    - log.csv and transfer.csv were cmp-IDENTICAL for both jobs, so the original runs were scored.
- **Verdicts:** all four registered predictions HIT.

| ID | Contrast | Result [95% CI], seeds > 0 | Verdict |
|---|---|---|---|
| P-1 | TR(e8) − TR(k8) | +0.102 [+0.066, +0.139], 31/40 | HIT |
| P-2 | TR(e4) − TR(k4) | +0.202 [+0.176, +0.229], 39/40 | HIT |
| P-3 | R(e8) − R(k8) | +0.233 [+0.215, +0.251], 40/40 | HIT |
| P-4 | R(e4) − R(k0) | +0.462 [+0.445, +0.479], 40/40 | HIT |

- **Cells (R / TR):**

  | Arm | R | TR |
  |---|---|---|
  | e4 | 1.19 | 1.00 |
  | k4 | 0.86 | 0.79 |
  | e8 | 1.17 | 0.96 |
  | k8 | 0.94 | 0.85 |
  | k0 | 0.73 | 0.73 |

- **Reading:** batch 25's exploratory finding replicates on fresh seeds and on a different host class (PIT
  amd-1 vs msi intel-1). Through a 4- or 8-bit channel, an evolved code beats paper 6's fixed code on both
  training and transfer reward.
- **Not tested here:** whether the gain needs lineage-matched content (batch 30, running), or why the fixed code
  wins at wide channels (batch 25).
