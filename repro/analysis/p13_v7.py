"""Paper 13 version 4: post hoc numbers added after the version 4 red-team pass (not pre-registered; batches 48, 51).
Generations 266-399; bootstrap B 10000, seed 12345.
  step_L1_L2, step_L2_L3     paired change in A_bits = R(e8F) - R(e8Fc) between batch 51's load levels
  cross_b51_minus_b48.<pair>  UNPAIRED difference (different seeds) of A_bits and SO between batch 51 and batch 48 at
                              matched decoder SD: L1-d20, L2-d05, L3-d02 (cross-batch, same host class)
  python analysis/p13_v7.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
rng = np.random.default_rng(12345)
idx = rng.integers(0, 30, (10000, 30))
idx2 = rng.integers(0, 30, (10000, 30))


def per_tag(stem, batch, col):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_{batch}_{b}", "log.csv"))):
            if 266 <= int(r["gen"]) <= 399 and r[col] not in ("", "nan"):
                by.setdefault(r["tag"], []).append(float(r[col]))
    return np.array([np.mean(by[t]) for t in sorted(by)])


def st(d):
    bs = d[idx].mean(1)
    return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))


def st2(a, b):
    bs = a[idx].mean(1) - b[idx2].mean(1)
    return dict(mean=float(a.mean() - b.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])


A51 = {c: per_tag(f"e1n_e8F_{c}", "b51", "R") - per_tag(f"e1n_e8Fc_{c}", "b51", "R") for c in ("L1", "L2", "L3")}
out = {"step_L1_L2": st(A51["L2"] - A51["L1"]), "step_L2_L3": st(A51["L3"] - A51["L2"]), "cross_b51_minus_b48": {}}
for c51, c48 in (("L1", "d20"), ("L2", "d05"), ("L3", "d02")):
    a48 = per_tag(f"e1l_e8F_{c48}", "b48", "R") - per_tag(f"e1l_e8Fc_{c48}", "b48", "R")
    out["cross_b51_minus_b48"][f"{c51}-{c48}"] = dict(A_bits=st2(A51[c51], a48),
                                                      SO=st2(per_tag(f"e1n_e8F_{c51}", "b51", "sign_ok"), per_tag(f"e1l_e8F_{c48}", "b48", "sign_ok")))
json.dump(out, open(os.path.join(H, "runs", "p13_v7.json"), "w"), indent=1)
