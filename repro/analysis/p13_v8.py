"""Paper 13 version 5: post hoc numbers for batch 52's substance (not pre-registered; batch 52 runs).
Last third of each run; paired bootstrap over the 30 tags, B 10000, seed 12345.
  so0_drop.<g>        SO0(e8FG1) - SO0(e8FG): accuracy on the grounded feature lost when free bits are present
  r_FG_minus_key.<g>  R(e8FG) - R(e8FGc)
  r_FG_minus_k0       R(e8FG) - R(k0), 400 generations
  cost_growth         [R(e8FG) - R(e8FG1)] at 2000 minus at 400 (paired by tag)
  lt.<arm>_<g>        mean trust gene lt
  lt_FG_minus_key.<g> lt(e8FG) - lt(e8FGc), paired (added after the version 5 red-team pass)
  so0_G1_wrong_seeds  count of tags with SO0(e8FG1) < 0.5 at 400 generations (lineages locked to a wrong-signed belief)
  python analysis/p13_v8.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
idx = np.random.default_rng(12345).integers(0, 30, (10000, 30))


def per_tag(stem, col):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_b52_{b}", "log.csv"))):
            by.setdefault(r["tag"], []).append(r)
    out = []
    for t in sorted(by):
        rs = by[t]; lo = 2 * len(rs) // 3
        out.append(np.mean([float(x[col]) for x in rs[lo:] if x[col] not in ("", "nan")]))
    return np.array(out)


def st(d):
    bs = d[idx].mean(1)
    return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))


out = {"so0_drop": {}, "r_FG_minus_key": {}, "lt": {}}
for g in ("g400", "g2000"):
    out["so0_drop"][g] = st(per_tag(f"e1o_e8FG1_{g}", "so0") - per_tag(f"e1o_e8FG_{g}", "so0"))
    out["r_FG_minus_key"][g] = st(per_tag(f"e1o_e8FG_{g}", "R") - per_tag(f"e1o_e8FGc_{g}", "R"))
    for a in ("e8FG", "e8FG1", "e8FGc"):
        out["lt"][f"{a}_{g}"] = float(per_tag(f"e1o_{a}_{g}", "lt").mean())
for g in ("g400", "g2000"):
    out.setdefault("lt_FG_minus_key", {})[g] = st(per_tag(f"e1o_e8FG_{g}", "lt") - per_tag(f"e1o_e8FGc_{g}", "lt"))
out["so0_G1_wrong_seeds"] = int((per_tag("e1o_e8FG1_g400", "so0") < 0.5).sum())
out["r_FG_minus_k0"] = st(per_tag("e1o_e8FG_g400", "R") - per_tag("e1o_k0_g400", "R"))
c400 = per_tag("e1o_e8FG_g400", "R") - per_tag("e1o_e8FG1_g400", "R")
c2000 = per_tag("e1o_e8FG_g2000", "R") - per_tag("e1o_e8FG1_g2000", "R")
out["cost_growth"] = st(c2000 - c400)
json.dump(out, open(os.path.join(H, "runs", "p13_v8.json"), "w"), indent=1)
