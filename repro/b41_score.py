"""Batch 41 scorer (designs/b41_precision.md; frozen with it). Decoder architecture under the shared random frame:
P = per-feature precision genes, L = trust floor (e1g_ratchet.py). New runs <root>/e1g_<arm>_w<W>_b41_<b>,
W in {S, 10, 50}; arms e8FP e8FPc e16FP e16FPc e8FL e8FLc (R inserted for W 10/50: e8RFP ...).
Reused: batch 39 e1f_<arm>_w<W>_b39_<b> (e8F e8Fc e16F e16Fc), batch 37 e1d_k0_b37 / e1d_k8_b37 (static).
Tags _b37s00..29. Per tag: R_late, SO_late (sign_ok on what children receive) = means over the last third of
generations; Q_late (qlog q_sd, P arms) likewise. Paired bootstrap over tags, B 10000, seed 12345 (one index draw).
CODE(x, y, W) = [R(x) - R(y) > 0 with CI lower > 0] AND [SO(x) mean >= 0.60 with CI lower > 0.55].
  P-1 CODE(e8FP, e8FPc, static)        P-2 CODE(e8FL, e8FLc, static)
  P-3 CODE(e8RFP, e8RFPc) at G 10 or G 50: R contrast Holm over the 2 (one-sided p, family alpha 0.025) AND SO rule
  P-4 CODE(e16FP, e16FPc, static)
  P-5 (validity) Q_late(e8FP, static) CI lower >= 0.25 (the precision genes differ across features)
  P-6 R(e8FLc) - R(e8Fc) > 0 (static; the floor removes the weak-prior cost)
OUTCOME (fixed in the prereg): "code appears" if P-5 HIT and any of P-1..P-4 HIT; "no code" if P-5 HIT, none of
P-1..P-4 HIT, and for every CODE test either the R CI upper < 0.02 or the SO CI upper < 0.55; else "indeterminate".
  python b41_score.py [--root runs/j2live] [--out runs/b41_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b37s{i:02d}" for i in range(30)]
NEW = ["e8FP", "e8FPc", "e16FP", "e16FPc", "e8FL", "e8FLc"]


def rname(arm, W):
    return arm if W == "S" else arm.replace("F", "RF", 1)


def read(root, stem, qlog=False):
    L, Q = {}, {}
    for b in range(3):
        d = os.path.join(root, f"{stem}_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for r in csv.DictReader(open(os.path.join(d, "log.csv"))):
            L.setdefault(r["tag"], []).append(r)
        if qlog:
            for r in csv.DictReader(open(os.path.join(d, "qlog.csv"))):
                Q.setdefault(r["tag"], []).append(r)
    out = {}
    for t in TAGS:
        rs = L[t]; lo = 2 * len(rs) // 3
        o = dict(R=float(np.mean([float(x["R"]) for x in rs[lo:]])), SO=float(np.mean([float(x["sign_ok"]) for x in rs[lo:]])),
                 lt=float(np.mean([float(x["lt"]) for x in rs[lo:]])))
        if qlog:
            qs = Q[t]; ql = 2 * len(qs) // 3
            o["Q"] = float(np.mean([float(x["q_sd"]) for x in qs[ql:]]))
        out[t] = o
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b41_score.json"))
    a = ap.parse_args()
    D = {}
    for W in ("S", "10", "50"):
        for arm in NEW:
            D[(W, arm)] = read(a.root, f"e1g_{rname(arm, W)}_w{W}_b41", qlog="P" in arm)
        for arm in ("e8F", "e8Fc", "e16F", "e16Fc"):
            D[(W, arm)] = read(a.root, f"e1f_{rname(arm, W)}_w{W}_b39")
    D[("S", "k0")] = read(a.root, "e1d_k0_b37"); D[("S", "k8")] = read(a.root, "e1d_k8_b37")
    if any(v is None for v in D.values()):
        print("pending"); return
    rng = np.random.default_rng(12345)
    n = len(TAGS); idx = rng.integers(0, n, (10000, n))

    def ci(x):
        x = np.asarray(x, float); bs = x[idx].mean(1)
        return dict(mean=float(x.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((x > 0).sum()),
                    p_le0=float((bs <= 0).mean()))

    def con(x, y, k="R"):
        return ci([D[x][t][k] - D[y][t][k] for t in TAGS])

    def lev(x, k):
        return ci([D[x][t][k] for t in TAGS])

    def code(W, x, y, holm_ok=None):
        r, so = con((W, x), (W, y)), lev((W, x), "SO")
        r_ok = (r["mean"] > 0 and r["ci"][0] > 0) if holm_ok is None else holm_ok
        so_ok = so["mean"] >= 0.60 and so["ci"][0] > 0.55
        clear_no = r["ci"][1] < 0.02 or so["ci"][1] < 0.55
        return dict(R=r, SO=so, hit=bool(r_ok and so_ok), clear_no=bool(clear_no))

    C = {"P-1": code("S", "e8FP", "e8FPc"), "P-2": code("S", "e8FL", "e8FLc"), "P-4": code("S", "e16FP", "e16FPc")}
    r10, r50 = con(("10", "e8FP"), ("10", "e8FPc")), con(("50", "e8FP"), ("50", "e8FPc"))
    ps = sorted([(r10["p_le0"], "10", r10), (r50["p_le0"], "50", r50)], key=lambda z: z[0])
    holm = set()
    for j, (p, W, r) in enumerate(ps):
        if p <= 0.025 / (2 - j) and r["mean"] > 0:
            holm.add(W)
        else:
            break
    c10, c50 = code("10", "e8FP", "e8FPc", "10" in holm), code("50", "e8FP", "e8FPc", "50" in holm)
    C["P-3"] = dict(G10=c10, G50=c50, hit=c10["hit"] or c50["hit"], clear_no=c10["clear_no"] and c50["clear_no"])
    q = lev(("S", "e8FP"), "Q")
    C["P-5"] = dict(Q=q, hit=q["ci"][0] >= 0.25)
    p6 = con(("S", "e8FLc"), ("S", "e8Fc"))
    C["P-6"] = dict(R=p6, hit=p6["mean"] > 0 and p6["ci"][0] > 0)
    V = {k: ("HIT" if C[k]["hit"] else "miss") for k in ("P-1", "P-2", "P-3", "P-4", "P-5", "P-6")}
    codes = ["P-1", "P-2", "P-3", "P-4"]
    if C["P-5"]["hit"] and any(C[k]["hit"] for k in codes):
        outcome = "code appears"
    elif C["P-5"]["hit"] and all(C[k]["clear_no"] for k in codes):
        outcome = "no code"
    else:
        outcome = "indeterminate"
    X = {}
    for W in ("S", "10", "50"):
        X[f"{W} e8FP-e8F"] = con((W, "e8FP"), (W, "e8F")); X[f"{W} e16FP-e16F"] = con((W, "e16FP"), (W, "e16F"))
        X[f"{W} e8FL-e8F"] = con((W, "e8FL"), (W, "e8F")); X[f"{W} e8FLc-e8Fc"] = con((W, "e8FLc"), (W, "e8Fc"))
        X[f"{W} Q e8FP-e8FPc"] = con((W, "e8FP"), (W, "e8FPc"), "Q"); X[f"{W} Q e16FP-e16FPc"] = con((W, "e16FP"), (W, "e16FPc"), "Q")
    X["S e8FP-k8"] = con(("S", "e8FP"), ("S", "k8")); X["S e8FP-k0"] = con(("S", "e8FP"), ("S", "k0"))
    X["S e8FL-k0"] = con(("S", "e8FL"), ("S", "k0")); X["S e8FLc-k0"] = con(("S", "e8FLc"), ("S", "k0"))
    cells = {f"{W}_{arm}": {k: float(np.mean([v[k] for v in D[(W, arm)].values()])) for k in D[(W, arm)][TAGS[0]]}
             for (W, arm) in D}
    out = dict(verdicts=V, OUTCOME=outcome, holm_P3=sorted(holm), tests=C, reported=X, cells=cells)
    json.dump(out, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
