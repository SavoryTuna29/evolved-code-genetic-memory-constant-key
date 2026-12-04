"""Paper 13 v2: post hoc readouts (not pre-registered) from shipped logs. Last third of generations, mean over the
30 tags of each run set.  lt_late.<set> = trust gene lt; so_late.<set> = sign_ok (share of decoded rule signs that
are correct; for frame arms read on what the children receive; 0.5 = chance).  python analysis/p13_v2.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
SETS = {"b39_e8F_S": "e1f_e8F_wS_b39", "b39_e8Fc_S": "e1f_e8Fc_wS_b39", "b39_e16F_S": "e1f_e16F_wS_b39",
        "b37_e8": "e1d_e8_b37", "b37_e8c": "e1d_e8c_b37", "b37_k8": "e1d_k8_b37", "b37_e8R": "e1d_e8R_b37"}


def late(stem, col):
    v = []
    for b in range(3):
        by = {}
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_{b}", "log.csv"))):
            by.setdefault(r["tag"], []).append(float(r[col]) if r[col] not in ("", "nan") else np.nan)
        v += [np.nanmean(x[2 * len(x) // 3:]) for x in by.values()]
    return float(np.nanmean(v))


out = {"lt_late": {k: late(s, "lt") for k, s in SETS.items()},
       "so_late": {k: late(s, "sign_ok") for k, s in SETS.items()}}
json.dump(out, open(os.path.join(H, "runs", "p13_v2.json"), "w"), indent=1)
