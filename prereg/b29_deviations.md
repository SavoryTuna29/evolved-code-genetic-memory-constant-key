# Batch 29 deviations (written 08:49:19 PIT clock, 2026-12-03, BEFORE any b29 output was read or scored)

## D1: the simulator file changed while batch 29 was running
- **What happened:**
  - At about 08:47 I added batch 30's shuffled-message arms to e1c_ratchet.py in the working tree, while b29's
    PIT runner was still launching jobs.
  - Jobs launched between then and 08:48:54 (when I restored b29's frozen file, sha256 737b38b7…) ran the edited
    file. The committed version is f34eb70, sha256 34091ad0….
- **Why it should not matter:**
  - The edit only adds arms ending in "s" and an unused random stream.
  - Before freezing batch 30, I checked e8 and k8 (_b25s00, 120 generations) under the old and new files on PIT:
    log.csv and transfer.csv were cmp-identical.
- **Registered handling (fixed now, before any output is read):**
  1. Identify the affected jobs by code_crc32 in their config.json. The frozen file's CRC32 differs from 2534898374,
     the edited file's.
  2. Re-run every affected job with the frozen file (sha256 737b38b7…) on PIT into a separate root.
  3. cmp log.csv and transfer.csv against the originals.
  4. If all are identical, score the original runs. If any differ, score with the frozen-file re-runs substituted
     for the affected jobs, and report both.
- **Hash check:** `sha256sum -c designs/b29_narrow_code.sha256` passes on the restored working copy.
