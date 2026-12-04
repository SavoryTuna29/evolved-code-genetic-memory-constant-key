# Responses to red-team review 1b (draft 2 → draft 3)

No new runs were needed. Every change is in `paper.md`, `README.md`, `prereg/b37–b39_RESULTS.md`,
`repro/reproduce_numbers.py` and the new post hoc script `repro/analysis/p13_v3.py` (prefix T).

## Major
- **M1 (scope; architecture; no positive control). Fixed in the text.**
  - The title now reads "no code evolved in this decoder family when genes could not store the world" and "here
    only a fixed shared code paid".
  - §2 now lists the three architectural asymmetries: full coverage, a constant memo weight, and decoder mutation
    load.
  - §4.4, §7 and the abstract state that no positive control was run, and that the negative therefore cannot
    separate "not found" from "not worth finding".
  - §4.1 now states batch 38's A_bits ≈ 0 without the frame as the cleanest evidence against the objection that
    the frame made coding harder.
  - A seeded-code positive control is proposed to the project lead as a follow-up batch. It is not in this
    version.
- **M2 (trust collapse over-read). Fixed.**
  - The abstract and §5 now say the collapse is the correct response "given a decoder that cannot silence its
    output", and not a cause.
  - §5 adds:
    - the Bayes argument (P-6 was near-guaranteed once SO ≈ 0.5);
    - the memo channel as a second noise source that lt cannot discount;
    - the point that a receiver suited to noise would silence its decoder, which mutation load prevents.
  - The "selection does not push it back up" sentence is replaced: below 0 the gene is neutral under the floor.
- **M3 (run commits). Disclosed and certified.**
  - In the private repository, every freeze commit is an ancestor of its run commits, and `git diff` from the
    freeze is empty for every simulator and scorer file each batch uses. The batch 38 run commit adds only
    e1f_ratchet.py and b39_score.py, which batch 38 does not import.
  - This is added to the provenance box. The RESULTS notes of batches 37–39 are corrected: there is an addendum
    for batch 37, and "No deviations" is replaced for batches 38 and 39.

## Minor
- **m1:** §2 now says the frame blocks sign memory only. The leak reading is in §4.3 and §7.
- **m2:** the definitions of sign accuracy are stated in §4.2, with the note that 0.60 is reachable at k 8.
- **m3:** §3.3 now reads that the bits act as a lineage key: evolving with the bits is slightly worse than evolving
  with a constant key, and the decoders respond to the bits.
- **m4:**
  - "never beat" is now "did not detectably beat", with the CI width at G ≥ 50.
  - The readout-window caveats and the step-like A_gene are added.
  - e8Rc − k8R is reported and labelled [T.gene_vs_cult.*].
- **m5:**
  - −0.312 is corrected to −0.311, with erratum notes in `b39_RESULTS.md` and `b38_RESULTS.md` (+0.027 → +0.026).
  - Unlabelled numbers are now labelled (W.per_G.cult.2, V.contrasts.X-e8c-k0, Z.contrasts.P-3 e8Fc-k0,
    X.gains.e8.dR / k8.dR); the founder value (ln 10) is stated in §5.
  - Prefix labels now use `.*`.
- **m6:** related work is added (Chater et al. 2009; Kirby et al. 2007; Hinton & Nowlan 1987; Stephens 1991; Dunlap
  & Stephens 2009; Wakano et al. 2004; Enquist et al. 2007; Hurford 1989; Oliphant & Batali 1997; Nowak & Krakauer
  1999; Cangelosi & Parisi 1998; Floreano et al. 2007; Skyrms 2010). §6 credits Lowe et al. with message ablation
  and narrows our contribution accordingly. §8 frames batch 38 as a replication plus the new A_bits contrast.
- **m7:** §3.1's heading and gate sentence are reworded.
- **m8:** §7 lists the handicaps.

## Nits
- n1: the README no longer lists a PDF.
- n2: the provenance box calls the times freeze stamps, and notes that the runner logs show the scored jobs
  starting after each freeze.
- n3: noted for future batches.
- n4: `C.b37_d1_line_counts` is added.
- n5: §4.3 now says every R contrast is negative.
- n6: the provenance box maps `designs/` to `prereg/`.
