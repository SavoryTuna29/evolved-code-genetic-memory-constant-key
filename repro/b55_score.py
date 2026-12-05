"""Batch 55 scorer (designs/b55_grounded_low_load.md; frozen with it). Batch 52's grounded-bit design at batch 51's
L2 mutation load (enc 0.025, dec 0.005), e1p_ratchet.py. Runs <root>/e1p_<arm>_L2_g<G>_b55_<b>: e8FG, e8FGc, e8FG1 at
G = 400 and 2000; <root>/e1p_k0_g400_b55_<b>. b = 0..2; tags _b55s00..29. Readout: last third by generation number.
Paired bootstrap over tags, B 10000, seed 12345. Rules are batch 52's (b52_score.py), plus P-6:
  ONTOP(g) = R(e8FG) - R(e8FG1) CI lower > 0 AND SOR(e8FG) mean >= 0.60 with CI lower > 0.55
  V-G (400) R(e8FG1) - R(e8FGc) CI lower > 0 AND SO0(e8FG1) mean >= 0.75      V-K (400) R(e8FGc) - R(k0) CI upper < 0.25
  P-1 (primary) ONTOP(400)   P-2 R(e8FG) - R(e8FG1) CI lower > 0 (400)   P-3 SOR(e8FG) - SOR(e8FG1) CI lower > 0 (400)
  P-4 (primary) ONTOP(2000)  P-5 SOR(e8FG) - SOR(e8FG1) CI lower > 0 (2000)
  P-6 erosion persists at low load: SO0(e8FG1) - SO0(e8FG) CI lower > 0 (400)   (not in OUTCOME)
  OUTCOME (batch 52's): "invalid" if V-G misses; "code builds on a grounded bit" if P-1 or P-4 HIT; "partial
    extension" if any of P-2, P-3, P-5 HIT; else "no extension".
Prints only "written".  python b55_score.py [--root runs/j2live] [--out runs/b55_score.json] [--tagfmt _b55s{:02d}]"""
import argparse
import json
import os

import numpy as np

from qalife_common import boot, hv, read, st

COLS = ("R", "so0", "sor", "lt")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b55_score.json"))
    ap.add_argument("--tagfmt", default="_b55s{:02d}")
    a = ap.parse_args()
    tags = [a.tagfmt.format(i) for i in range(30)]
    W = {400: {"w": (266, 399)}, 2000: {"w": (1334, 1999)}}
    cells = [(arm, g) for g in (400, 2000) for arm in ("e8FG", "e8FGc", "e8FG1")]
    D = {(arm, g): read(a.root, f"e1p_{arm}_L2_g{g}_b55", tags, W[g], COLS) for arm, g in cells}
    D[("k0", 400)] = read(a.root, "e1p_k0_g400_b55", tags, W[400], COLS)
    if any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, g, c="R": np.array([D[(arm, g)]["w"][t][c] for t in tags])  # noqa: E731
    idx = boot(len(tags)); s = lambda d: st(d, idx)  # noqa: E731

    def ontop(g):
        r, so = s(V("e8FG", g) - V("e8FG1", g)), s(V("e8FG", g, "sor"))
        return dict(R_vs_G1=r, SOR=so, hit=bool(r["ci"][0] > 0 and so["mean"] >= 0.60 and so["ci"][0] > 0.55))

    T = {"V-G": dict(R_G1_minus_key=s(V("e8FG1", 400) - V("e8FGc", 400)), SO0_G1=s(V("e8FG1", 400, "so0"))),
         "V-K": s(V("e8FGc", 400) - V("k0", 400)), "P-1": ontop(400), "P-2": s(V("e8FG", 400) - V("e8FG1", 400)),
         "P-3": s(V("e8FG", 400, "sor") - V("e8FG1", 400, "sor")), "P-4": ontop(2000),
         "P-5": s(V("e8FG", 2000, "sor") - V("e8FG1", 2000, "sor")), "P-6": s(V("e8FG1", 400, "so0") - V("e8FG", 400, "so0"))}
    vg = T["V-G"]["R_G1_minus_key"]["ci"][0] > 0 and T["V-G"]["SO0_G1"]["mean"] >= 0.75
    Vd = {"V-G": hv(vg), "V-K": hv(T["V-K"]["ci"][1] < 0.25), "P-1": hv(T["P-1"]["hit"]), "P-4": hv(T["P-4"]["hit"])}
    for p in ("P-2", "P-3", "P-5", "P-6"):
        Vd[p] = hv(T[p]["ci"][0] > 0)
    if not vg:
        oc = "invalid"
    elif "HIT" in (Vd["P-1"], Vd["P-4"]):
        oc = "code builds on a grounded bit"
    elif "HIT" in (Vd["P-2"], Vd["P-3"], Vd["P-5"]):
        oc = "partial extension"
    else:
        oc = "no extension"
    rep = {"R_FG_minus_FG1_g2000": s(V("e8FG", 2000) - V("e8FG1", 2000)),
           "SO0_erosion_g2000": s(V("e8FG1", 2000, "so0") - V("e8FG", 2000, "so0")),
           "R_FG_minus_k0_g400": s(V("e8FG", 400) - V("k0", 400)), "R_FG1_minus_k0_g400": s(V("e8FG1", 400) - V("k0", 400))}
    C = {f"{arm}_g{g}": {c: float(np.nanmean(V(arm, g, c))) for c in COLS} for arm, g in cells + [("k0", 400)]}
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=C), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
