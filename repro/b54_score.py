"""Batch 54 scorer (designs/b54_long_low_load.md; frozen with it). From-scratch frame arms at 2000 generations at four
mutation loads (e1n_ratchet.py): L1 = (enc 0.05, dec 0.02) anchor; D05 = (0.05, 0.005) batch 48; L2 = (0.025, 0.005)
and L3 = (0.01, 0.002) batch 51. Runs: <root>/e1n_<arm>_<lvl>_g2000_b54_<b> (arms e8F, e8Fc) and
<root>/e1n_k0_g2000_b54_<b>; b = 0..2; tags _b54s00..29. Windows by generation number: late 1334-1999 (scored),
early 266-399 (the 400-generation readout of batches 48/51, read from the same runs). Columns R, sign_ok (SO), lt.
Paired bootstrap over tags, B 10000, seed 12345.
  A(lvl, win) = R(e8F) - R(e8Fc); CODE(lvl) = A(late) CI lower > 0 AND SO(e8F, late) mean >= 0.60 with CI lower > 0.55
  VAL(lvl) (validity) R(e8Fc) - R(k0) (late) CI upper < 0.25; invalid levels are excluded from P-1, P-3, P-4.
  Holm(x) over the valid low levels {D05, L2, L3}: one-sided bootstrap p of x <= 0, family alpha 0.025, mean > 0.
  P-1 (primary) CODE at >= 1 valid low level: Holm on A(late), AND the SO condition at that level
  P-2 (anchor) CODE(L1) misses
  P-3 (primary) the bits gain grows with the longer run: Holm on GROW = A(late) - A(early), >= 1 low level passes
  P-4 the bits beat the key at 2000 generations: Holm on A(late), >= 1 low level passes
  OUTCOME: "invalid" if no low level is valid; "code from scratch in a longer run" if P-1 HIT; "the gain grows, no
    code" if P-3 HIT; "no code and no growth by 2000 generations" otherwise.
Prints only "written".  python b54_score.py [--root runs/j2live] [--out runs/b54_score.json] [--tagfmt _b54s{:02d}]"""
import argparse
import json
import os

import numpy as np

from qalife_common import boot, hv, read, st

COLS = ("R", "sign_ok", "lt")


def holm(stats, levels):
    ps = sorted((stats[c]["p_le0"], c) for c in levels); out = []
    for i, (p, c) in enumerate(ps):
        if p <= 0.025 / (len(levels) - i) and stats[c]["mean"] > 0:
            out.append(c)
        else:
            break
    return out


def score(batch, levels, low, gens, windows, argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", f"b{batch}_score.json"))
    ap.add_argument("--tagfmt", default=f"_b{batch}s{{:02d}}")
    a = ap.parse_args(argv)
    tags = [a.tagfmt.format(i) for i in range(30)]
    D = {(arm, c): read(a.root, f"e1n_{arm}_{c}_g{gens}_b{batch}", tags, windows, COLS) for arm in ("e8F", "e8Fc") for c in levels}
    K0 = read(a.root, f"e1n_k0_g{gens}_b{batch}", tags, windows, COLS)
    if K0 is None or any(v is None for v in D.values()):
        return a, None
    V = lambda arm, c, w="late", col="R": np.array([(K0 if arm == "k0" else D[(arm, c)])[w][t][col] for t in tags])  # noqa: E731
    idx = boot(len(tags)); s = lambda d: st(d, idx)  # noqa: E731
    T = {}
    for c in levels:
        A = {w: s(V("e8F", c, w) - V("e8Fc", c, w)) for w in windows}
        T[c] = dict(A=A, SO={w: s(V("e8F", c, w, "sign_ok")) for w in windows},
                    GROW={w: s((V("e8F", c, "late") - V("e8Fc", c, "late")) - (V("e8F", c, w) - V("e8Fc", c, w)))
                          for w in windows if w != "late"},
                    key_minus_k0=s(V("e8Fc", c) - V("k0", c)), e8F_minus_k0=s(V("e8F", c) - V("k0", c)))
        T[c]["valid"] = bool(T[c]["key_minus_k0"]["ci"][1] < 0.25)
        so = T[c]["SO"]["late"]
        T[c]["code"] = bool(A["late"]["ci"][0] > 0 and so["mean"] >= 0.60 and so["ci"][0] > 0.55)
    cells = {f"{arm}_{c}_{w}": {col: float(np.nanmean(V(arm, c, w, col))) for col in COLS}
             for arm in ("e8F", "e8Fc") for c in levels for w in windows}
    cells.update({f"k0_{w}": dict(R=float(np.nanmean(V("k0", None, w)))) for w in windows})
    return a, dict(T=T, cells=cells, valid_low=[c for c in low if T[c]["valid"]], idx=idx, V=V, s=s)


def main():
    a, r = score(54, ("L1", "D05", "L2", "L3"), ("D05", "L2", "L3"), 2000, {"late": (1334, 1999), "early": (266, 399)})
    if r is None:
        print("pending"); return
    T, vl = r["T"], r["valid_low"]
    h1 = holm({c: T[c]["A"]["late"] for c in vl}, vl)
    p1 = [c for c in h1 if T[c]["SO"]["late"]["mean"] >= 0.60 and T[c]["SO"]["late"]["ci"][0] > 0.55]
    h3 = holm({c: T[c]["GROW"]["early"] for c in vl}, vl)
    Vd = {"VAL": {c: hv(T[c]["valid"]) for c in T}, "P-1": hv(p1), "P-2": hv(not T["L1"]["code"]), "P-3": hv(h3), "P-4": hv(h1)}
    if not vl:
        oc = "invalid"
    elif p1:
        oc = "code from scratch in a longer run"
    elif h3:
        oc = "the gain grows, no code"
    else:
        oc = "no code and no growth by 2000 generations"
    json.dump(dict(verdicts=Vd, OUTCOME=oc, holm_P1=h1, code_P1=p1, holm_P3=h3, per_level=T, cells=r["cells"]),
              open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
