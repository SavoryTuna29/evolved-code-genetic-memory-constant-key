"""Paper 13 version 2: post hoc numbers added after the version 2 red-team pass (not pre-registered; batches 44, 47).
  sok_windows.<batch>.<arm>.<window>  mean so_k over generation windows g1_5, g1_20, g21_50, g101_200, g266_399
  gate_other.b44_g1_5 / b47_g1_20     each batch's P-6 statistic read over the OTHER batch's gate window, with CI
Bootstrap over the 30 tags, B 10000, seed 12345.  python analysis/p13_v5.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
WIN = {"g1_5": (1, 5), "g1_20": (1, 20), "g21_50": (21, 50), "g101_200": (101, 200), "g266_399": (266, 399)}


def per_tag(batch, arm, lo, hi):
    v = []
    for b in range(3):
        by = {}
        for r in csv.DictReader(open(os.path.join(J, f"e1j_{arm}_{batch}_{b}", "log.csv"))):
            if lo <= int(r["gen"]) <= hi:
                by.setdefault(r["tag"], []).append(float(r["so_k"]))
        v += [float(np.mean(x)) for x in by.values()]
    return np.array(v)


rng = np.random.default_rng(12345)
out = {"sok_windows": {}, "gate_other": {}}
for batch in ("b44", "b47"):
    for arm in ("e8FS", "e8FSm"):
        out["sok_windows"].setdefault(batch, {})[arm] = {w: float(per_tag(batch, arm, *lh).mean()) for w, lh in WIN.items()}
for key, batch, w in (("b44_g1_5", "b44", "g1_5"), ("b47_g1_20", "b47", "g1_20")):
    x = per_tag(batch, "e8FS", *WIN[w]); bs = x[rng.integers(0, len(x), (10000, len(x)))].mean(1)
    out["gate_other"][key] = dict(mean=float(x.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
json.dump(out, open(os.path.join(H, "runs", "p13_v5.json"), "w"), indent=1)
