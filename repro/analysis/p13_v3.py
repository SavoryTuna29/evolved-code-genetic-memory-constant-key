"""Paper 13 draft 3: post hoc contrasts added after red-team review 1b (not pre-registered).
gene_vs_cult.<G> = R_late(e8Rc) - R_late(k8R) per seed in batch 38 (genetic prior alone vs fixed-code culture),
paired bootstrap over the 30 tags, B 10000, seed 12345. G 10 uses batch 37's k8R cell (as b38_score.py).
  python analysis/p13_v3.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
GS = [2, 5, 10, 25, 50, 100, 200]
TAGS = [f"_b37s{i:02d}" for i in range(30)]


def rlate(stem):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_{b}", "log.csv"))):
            by.setdefault(r["tag"], []).append(float(r["R"]))
    return np.array([np.mean(by[t][2 * len(by[t]) // 3:]) for t in TAGS])


rng = np.random.default_rng(12345)
idx = rng.integers(0, 30, (10000, 30))
out = {"gene_vs_cult": {}}
for G in GS:
    k8 = rlate("e1d_k8R_b37" if G == 10 else f"e1e_k8R_g{G}_b38")
    d = rlate(f"e1e_e8Rc_g{G}_b38") - k8
    bs = d[idx].mean(1)
    out["gene_vs_cult"][str(G)] = dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                                       pos=int((d > 0).sum()))
json.dump(out, open(os.path.join(H, "runs", "p13_v3.json"), "w"), indent=1)
