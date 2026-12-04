"""Paper 13 version 3: post hoc numbers added after the version 3 red-team pass (not pre-registered; batch 48 runs).
Generations 266-399 unless stated; paired bootstrap over the 30 tags, B 10000, seed 12345.
  corr_SO_bits.<sd>        per-tag correlation of SO(e8F) with A_bits = R(e8F) - R(e8Fc)
  SO_minus_half.<sd>       SO(e8F) - 0.5 (the key twin's SO is 0.500 by construction)
  slope_low_sds            OLS slope of A_bits on log2(SD) over SD 0.01, 0.005, 0.002 only
  step_d20_to_d10          A_bits(0.01) - A_bits(0.02)
  SO_window.<sd>.<w>       mean SO(e8F) over generations 200-299 and 300-399
  lt.<arm>_<sd>            mean trust gene lt
  python analysis/p13_v6.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
SDS = {"d20": 0.02, "d10": 0.01, "d05": 0.005, "d02": 0.002}
idx = np.random.default_rng(12345).integers(0, 30, (10000, 30))


def per_tag(stem, col, lo=266, hi=399):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_b48_{b}", "log.csv"))):
            if lo <= int(r["gen"]) <= hi and r[col] not in ("", "nan"):
                by.setdefault(r["tag"], []).append(float(r[col]))
    return np.array([np.mean(by[t]) for t in sorted(by)])


def st(d):
    bs = d[idx].mean(1)
    return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))


A = {c: per_tag(f"e1l_e8F_{c}", "R") - per_tag(f"e1l_e8Fc_{c}", "R") for c in SDS}
SO = {c: per_tag(f"e1l_e8F_{c}", "sign_ok") for c in SDS}
out = {"corr_SO_bits": {c: float(np.corrcoef(SO[c], A[c])[0, 1]) for c in SDS},
       "SO_minus_half": {c: st(SO[c] - 0.5) for c in SDS},
       "step_d20_to_d10": st(A["d10"] - A["d20"])}
low = ["d10", "d05", "d02"]
x = np.log2([SDS[c] for c in low]); xc = x - x.mean(); Y = np.stack([A[c] for c in low], 1)
f = lambda Ym: float((Ym.mean(0) * xc).sum() / (xc ** 2).sum())  # noqa: E731
bs = np.array([f(Y[i]) for i in idx])
out["slope_low_sds"] = dict(slope=f(Y), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
out["SO_window"] = {c: {"g200_299": float(per_tag(f"e1l_e8F_{c}", "sign_ok", 200, 299).mean()),
                        "g300_399": float(per_tag(f"e1l_e8F_{c}", "sign_ok", 300, 399).mean())} for c in SDS}
out["lt"] = {f"{a}_{c}": float(per_tag(f"e1l_{a}_{c}", "lt").mean()) for a in ("e8F", "e8Fc") for c in SDS}
json.dump(out, open(os.path.join(H, "runs", "p13_v6.json"), "w"), indent=1)
