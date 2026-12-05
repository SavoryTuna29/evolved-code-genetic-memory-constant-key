"""Paper 13 v6 post hoc numbers (prefix O.q_*; NOT registered). Batches 54 and 56: which arm moves when the registered
bits gain A = R(e8F) - R(e8Fc) changes between readout windows? Per level, the paired (by tag) change of each arm's
mean R between windows: d_bits = R(e8F, w2) - R(e8F, w1), d_key = R(e8Fc, w2) - R(e8Fc, w1). Bootstrap B 10000,
seed 12345, as the scorers. Windows by generation number: b54 early 266-399 -> late 1334-1999; b56 mid 1334-1999 ->
late 6667-9999."""
import json
import os
import sys

import numpy as np

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H)
from qalife_common import boot, read, st  # noqa: E402

J = os.path.join(H, "runs", "j2live")
OUT = {}
for b, gens, levels, w1, w2, W in ((54, 2000, ("L1", "D05", "L2", "L3"), "early", "late", {"early": (266, 399), "late": (1334, 1999)}),
                                   (56, 10000, ("L1", "L2"), "mid", "late", {"mid": (1334, 1999), "late": (6667, 9999)})):
    tags = [f"_b{b}s{i:02d}" for i in range(30)]
    idx = boot(30)
    for c in levels:
        for arm, nm in (("e8F", "bits"), ("e8Fc", "key")):
            D = read(J, f"e1n_{arm}_{c}_g{gens}_b{b}", tags, W, ("R",))
            d = np.array([D[w2][t]["R"] - D[w1][t]["R"] for t in tags])
            OUT[f"q_b{b}_{c}_d_{nm}_{w1}_to_{w2}"] = st(d, idx)
# Batch 53 (v6 red team M1): SO0 is bimodal (wrong-sign lock-in). Per tag, folded SO0f = 0.5 + |SO0 - 0.5|; counts of
# tags with SO0 < 0.5; the P-1/P-2 contrasts and the shield share recomputed on SO0f (same index matrix as the scorer).
tags = [f"_b53s{i:02d}" for i in range(30)]
idx = boot(30)
for g, W in ((400, {"w": (266, 399)}), (2000, {"w": (1334, 1999)})):
    S = {arm: read(J, f"e1p_{arm}_g{g}_b53", tags, W, ("so0",))["w"] for arm in ("e8FG", "e8FGS", "e8FG1")}
    raw = {a: np.array([S[a][t]["so0"] for t in tags]) for a in S}
    fo = {a: 0.5 + np.abs(v - 0.5) for a, v in raw.items()}
    for a in S:
        OUT[f"q_b53_g{g}_{a}_wrong_sign_tags"] = int((raw[a] < 0.5).sum())
    OUT[f"q_b53_g{g}_folded_P1_FGS_minus_FG"] = st(fo["e8FGS"] - fo["e8FG"], idx)
    OUT[f"q_b53_g{g}_folded_P2_FG1_minus_FGS"] = st(fo["e8FG1"] - fo["e8FGS"], idx)
    OUT[f"q_b53_g{g}_folded_erosion_FG1_minus_FG"] = st(fo["e8FG1"] - fo["e8FG"], idx)
    er, rc = fo["e8FG1"] - fo["e8FG"], fo["e8FGS"] - fo["e8FG"]
    OUT[f"q_b53_g{g}_folded_shield_share"] = float(rc.mean() / er.mean())
json.dump(OUT, open(os.path.join(H, "runs", "p13_v9.json"), "w"), indent=1)
print("written")
