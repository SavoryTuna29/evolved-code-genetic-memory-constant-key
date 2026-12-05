"""Batch 53 scorer (designs/b53_shielded_decoder.md; frozen with it). Shielded decoder (e1p_ratchet.py, flag S).
Runs: <root>/e1p_<arm>_g<G>_b53_<b>: e8FG, e8FGS, e8FG1 at G = 400 and 2000; e8FGSc and k0 at 400. b = 0..2;
tags _b53s00..29. Readout per tag: the last third of the run by generation number (266-399; 1334-1999).
Columns: R, so0 (SO0), sor (SOR), lt. Paired bootstrap over tags, B 10000, seed 12345.
  V-G (validity, 400)  R(e8FG1) - R(e8FGSc) CI lower > 0 AND SO0(e8FG1) mean >= 0.75
  V-E (validity, 400)  erosion replicates: SO0(e8FG1) - SO0(e8FG) CI lower > 0
  V-K (reported validity, 400) R(e8FGSc) - R(k0) CI upper < 0.25
  P-1 (primary, 400)   the shield reduces erosion: SO0(e8FGS) - SO0(e8FG) CI lower > 0
  P-2 (primary, 400)   erosion remains under the shield: SO0(e8FG1) - SO0(e8FGS) CI lower > 0
  P-3 (2000) as P-1     P-4 (2000) as P-2
  P-5 (400) the shielded free bits still cost reward: R(e8FG1) - R(e8FGS) CI lower > 0     P-6 (2000) as P-5
  OUTCOME: "invalid" if V-G misses; else "erosion not replicated" if V-E misses; else from P-1/P-2:
    HIT/miss "decoder route"; HIT/HIT "both routes"; miss/HIT "parent-estimate route"; miss/miss "unresolved".
Prints only "written".  python b53_score.py [--root runs/j2live] [--out runs/b53_score.json] [--tagfmt _b53s{:02d}]"""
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
    ap.add_argument("--out", default=os.path.join(here, "runs", "b53_score.json"))
    ap.add_argument("--tagfmt", default="_b53s{:02d}")
    a = ap.parse_args()
    tags = [a.tagfmt.format(i) for i in range(30)]
    W = {400: {"w": (266, 399)}, 2000: {"w": (1334, 1999)}}
    cells = [("e8FG", 400), ("e8FGS", 400), ("e8FG1", 400), ("e8FG", 2000), ("e8FGS", 2000), ("e8FG1", 2000),
             ("e8FGSc", 400), ("k0", 400)]
    D = {(arm, g): read(a.root, f"e1p_{arm}_g{g}_b53", tags, W[g], COLS) for arm, g in cells}
    if any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, g, c="R": np.array([D[(arm, g)]["w"][t][c] for t in tags])  # noqa: E731
    idx = boot(len(tags)); s = lambda d: st(d, idx)  # noqa: E731
    T = {"V-G": dict(R_G1_minus_key=s(V("e8FG1", 400) - V("e8FGSc", 400)), SO0_G1=s(V("e8FG1", 400, "so0"))),
         "V-E": s(V("e8FG1", 400, "so0") - V("e8FG", 400, "so0")),
         "V-K": s(V("e8FGSc", 400) - V("k0", 400))}
    for p, g in (("P-1", 400), ("P-3", 2000)):
        T[p] = s(V("e8FGS", g, "so0") - V("e8FG", g, "so0"))
    for p, g in (("P-2", 400), ("P-4", 2000)):
        T[p] = s(V("e8FG1", g, "so0") - V("e8FGS", g, "so0"))
    for p, g in (("P-5", 400), ("P-6", 2000)):
        T[p] = s(V("e8FG1", g) - V("e8FGS", g))
    vg = T["V-G"]["R_G1_minus_key"]["ci"][0] > 0 and T["V-G"]["SO0_G1"]["mean"] >= 0.75
    Vd = {"V-G": hv(vg), "V-E": hv(T["V-E"]["ci"][0] > 0), "V-K": hv(T["V-K"]["ci"][1] < 0.25)}
    for p in ("P-1", "P-2", "P-3", "P-4", "P-5", "P-6"):
        Vd[p] = hv(T[p]["ci"][0] > 0)
    if not vg:
        oc = "invalid"
    elif Vd["V-E"] == "miss":
        oc = "erosion not replicated"
    else:
        oc = {("HIT", "miss"): "decoder route", ("HIT", "HIT"): "both routes", ("miss", "HIT"): "parent-estimate route",
              ("miss", "miss"): "unresolved"}[(Vd["P-1"], Vd["P-2"])]
    rep = {}
    for g in (400, 2000):
        er = V("e8FG1", g, "so0") - V("e8FG", g, "so0"); rc = V("e8FGS", g, "so0") - V("e8FG", g, "so0")
        bs = np.array([rc[i].mean() / er[i].mean() if er[i].mean() != 0 else np.nan for i in idx])
        rep[f"shield_share_of_erosion_g{g}"] = dict(mean=float(rc.mean() / er.mean()) if er.mean() != 0 else float("nan"),
                                                     ci=[float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))])
        rep[f"R_FGS_minus_FG_g{g}"] = s(V("e8FGS", g) - V("e8FG", g))
        rep[f"SOR_FGS_minus_FG1_g{g}"] = s(V("e8FGS", g, "sor") - V("e8FG1", g, "sor"))
    rep["SO0_FGS_2000_minus_400"] = s(V("e8FGS", 2000, "so0") - V("e8FGS", 400, "so0"))
    C = {f"{arm}_g{g}": {c: float(np.nanmean(V(arm, g, c))) for c in COLS} for arm, g in cells}
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=C), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
