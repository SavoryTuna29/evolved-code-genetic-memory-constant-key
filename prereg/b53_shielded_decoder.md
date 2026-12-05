# Batch 53: which route erodes the grounded bit? A shielded decoder. PRE-REGISTRATION
(freeze time = the git commit that adds designs/b53_shielded_decoder.sha256; PIT clock, 2026-12-04. Part of queue
Q-ALIFE, run and scored by qalife_chain.py with no LLM in the loop.)

**Why.** Paper 13 v5 (§4.8, batch 52): with a grounded bit plus 7 free mutating bits, the grounded bit's decoded
accuracy SO0 falls (0.828 alone → 0.653 with free bits, 400 generations) and reward falls with it. v5 names two
candidate routes and says neither was measured: (1) the free bits' decoder columns write onto rule feature 0 and
overwrite the grounded bit's contribution; (2) parents learn under a noisier message and lower trust, so their own
estimate of feature 0 is worse, and the grounded bit faithfully passes that worse estimate on. A decoder in which the
free bits cannot write onto feature 0 removes route 1 only. This batch runs it.

## G25
As batch 52 and paper 13 §8 (evolved signalling; Skyrms 2010). The manipulation is internal to our model (a
structural constraint on decoder weights). No new literature claim.

## Simulator: e1p_ratchet.py = e1o_ratchet.py (batch 52, frozen) + flag S and --sd-e/--sd-d
- **S (shield, with G only):** D[:, 0, 1:] = 0 at founding, on the child's freshly mutated decoder BEFORE it decodes,
  and after inheritance. The grounded column is handled exactly as in G. The mutation draw is made in full (the
  overwritten values are discarded), so all random streams are unchanged.
- --sd-e/--sd-d default to 0.05/0.02 (batch 39's SDs), used here.
- **Identity check (msi, before freezing; run at commit 9098bf8, 12-04):** without S at the default SDs, e1p equals e1o
  byte-for-byte in log.csv and transfer.csv for e8FG, e8FG1, e8FGc and k0 (tag _x0, 30 generations). With S
  (e8FGS) and with L2 SDs the log differs, and config.json records SHIELD 1 / SD_E 0.025, SD_D 0.005.

## Design
- **Arms (k 8, frame F, static world):** e8FG (grounded + free bits; replicates batch 52), e8FGS (grounded + free bits,
  shielded), e8FG1 (grounded bit only) at 400 AND 2000 generations; e8FGSc (constant-key twin of e8FGS) and k0 (no
  channel) at 400.
- **Seeds:** fresh _b53s00..29, paired; 3 jobs of 10 tags per cell; 24 jobs (runs/b53_queue_msi.json). **Host:** msi
  only (intel-1, as batches 39–52).
- **Readout (b53_score.py, qalife_common.py):** per tag, the last third of the run by generation number (266–399;
  1334–1999): R, SO0 (log column so0), SOR (sor), lt. Paired bootstrap over tags, B 10000, seed 12345.

## Predictions
| ID | Prediction | Prior |
|---|---|---|
| V-G (validity) | The grounded bit works and pays: R(e8FG1) − R(e8FGSc) CI lower > 0 AND SO0(e8FG1) ≥ 0.75 (400) | 0.95 |
| V-E (validity) | The erosion replicates: SO0(e8FG1) − SO0(e8FG) CI lower > 0 (400) | 0.95 |
| V-K (reported validity) | R(e8FGSc) − R(k0) CI upper < 0.25 (400) | 0.95 |
| **P-1 (primary)** | The shield reduces the erosion: SO0(e8FGS) − SO0(e8FG) CI lower > 0 (400) | 0.75 |
| **P-2 (primary)** | Erosion remains under the shield: SO0(e8FG1) − SO0(e8FGS) CI lower > 0 (400) | 0.55 |
| P-3 | As P-1 at 2000 generations | 0.75 |
| P-4 | As P-2 at 2000 generations | 0.55 |
| P-5 | The shielded free bits still cost reward: R(e8FG1) − R(e8FGS) CI lower > 0 (400) | 0.55 |
| P-6 | As P-5 at 2000 generations | 0.55 |

- **Reported (not tests):** the shield's share of the erosion, mean[SO0(e8FGS) − SO0(e8FG)] / mean[SO0(e8FG1) −
  SO0(e8FG)] with bootstrap CI, per run length; R(e8FGS) − R(e8FG); SOR(e8FGS) − SOR(e8FG1); SO0(e8FGS) 2000 − 400.

## OUTCOME and readings (fixed now; the scorer writes OUTCOME to JSON and prints only "written")
- **"invalid"** (V-G misses): the grounded bit did not work; no reading.
- **"erosion not replicated"** (V-E misses): there is no erosion at 400 generations to separate; no route reading.
- From P-1 / P-2 (400 generations):
  - **"decoder route"** (HIT / miss): shielding feature 0 from the free bits' decoder columns detectably restores the
    grounded bit, and no residual erosion is detected. Route 1 carries the erosion; route 2 is not detected (not
    shown absent).
  - **"both routes"** (HIT / HIT): the shield restores part of the loss; the rest remains (route 2, or another route
    not through feature 0's decoder row).
  - **"parent-estimate route"** (miss / HIT): the shield does not detectably help; the erosion does not run through
    the free bits' writes onto feature 0.
  - **"unresolved"** (miss / miss): neither contrast is detectable.
- P-3/P-4 (2000) and P-5/P-6 are registered secondary tests; they do not change the OUTCOME.
- Scope: one decoder family, standard mutation load, 30 paired seeds, one host class.

## Manipulation check (designs/mancheck_b53.json; strict, before scoring)
- Fields per cell: K, FRAME, REDRAW, MODE, SD_E, SD_D, GROUND, SHIELD (62 fields). Every pair of cells with the same
  run length must differ (13 pairs, 0 byte-identical logs allowed).

## Smoke (on msi through the pool; unscored tags _smk53s00..29; 12 generations; all 24 job specs)
Done 12-04 before freezing, at commit 1ebc6bc: pool ACCOUNT 24/24 completed on msi, 0 failed, 0 missing. mancheck PASSED
(62 fields, 13 pairs, 0 byte-identical). The scorer ran end to end on the smoke runs (--tagfmt _smk53s{:02d}, output to a scratch
file) and wrote its JSON; no verdict, OUTCOME or value was read. qalife_results.py formatted that JSON (scratch copy).

## Automation and deviations policy
- qalife_chain.py certifies the registered hashes and the run commits, runs the strict mancheck, then the scorer, then
  writes b53_RESULTS.md (qalife_results.py formats only). A failed gate makes the batch INVALID, recorded with the reason.
- Account 2 drafts a write-up and a red team afterwards (fleet/c2/work/qalife_drafts/b53); nothing is published
  before the lead's read. Any deviation is recorded in b53_RESULTS.md by a later dated note.
