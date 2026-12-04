"""Batch 47 scorer (designs/b47_seeded_code_rerun.md; frozen with it). = b44_score.py with fresh tags _b47s00..29,
runs e1j_<arm>_b47_<b>, and the validity gate P-6 read over generations 1-5 (b44 read 1-20, a window that already
includes decay). Everything else as batch 44.
Original batch 44 docstring follows. Positive control for paper 13: a seeded working
sign-equivariant code under the frame (e1j_ratchet.py, flags S and m).
Runs: <root>/e1j_<arm>_b44_<b>, b = 0..2, tags _b37s00..29 (paired by seed).
Readouts per tag: R_late, SOK_late (so_k: decoded sign accuracy over the 8 seeded features) and lt_late over
generations 266-399 (the last third); R_early and SOK_early over generations 1-20.
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
  PERSIST(x)    SOK_late(x) mean >= 0.60 with CI lower > 0.55
  PAYS(x, c, n) R_late(x) - R_late(c) CI lower > 0 AND R_late(x) - R_late(n) CI lower > 0   (c = key twin, n = k0)
  EARLY(x, n)   R_early(x) - R_early(n) CI lower > 0
  P-1 (primary) PERSIST(e8FS) AND PAYS(e8FS, e8FSc, k0), static
  P-2           EARLY(e8FS, k0): the seeded code is worth having while it is intact
  P-3           PERSIST(e8FSm) AND PAYS(e8FSm, e8FSmc, k0): without decoder mutation it is maintained and pays
  P-4           PERSIST(e8RFS) AND PAYS(e8RFS, e8RFSc, k0R), G 10
  P-5           PERSIST(e8RFSm) AND PAYS(e8RFSm, e8RFSmc, k0R), G 10
  P-6 (validity) SOK_early(e8FS) CI lower > 0.70: the seeded code works at the start
  OUTCOME (e8FS, static): "invalid" if P-6 misses; else "persists and pays" if P-1 HIT; else "pays but decays" if
  P-2 HIT and PERSIST(e8FS) fails; else "does not pay" if P-2 misses and R_late(e8FS) - R_late(e8FSc) CI lower <= 0;
  else "indeterminate". Prints only "written".
  python b44_score.py [--root runs/j2live] [--out runs/b44_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b47s{i:02d}" for i in range(30)]
ARMS = ["e8FS", "e8FSc", "e8FSm", "e8FSmc", "e8RFS", "e8RFSc", "e8RFSm", "e8RFSmc", "k0", "k0R"]


def read(root, arm):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"e1j_{arm}_b47_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for r in csv.DictReader(open(os.path.join(d, "log.csv"))):
            L.setdefault(r["tag"], []).append(r)
    out = {}
    for tag in TAGS:
        rs = L[tag]; lo = 2 * len(rs) // 3
        f = lambda c, xs: float(np.nanmean([float(x[c]) for x in xs])) if xs else float("nan")
        early = [x for x in rs if 1 <= int(x["gen"]) <= 20]
        gate = [x for x in rs if 1 <= int(x["gen"]) <= 5]  # b47: the validity gate window
        out[tag] = dict(R=f("R", rs[lo:]), SOK=f("so_k", rs[lo:]), lt=f("lt", rs[lo:]),
                        R_early=f("R", early), SOK_early=f("so_k", gate))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b47_score.json"))
    a = ap.parse_args()
    D = {arm: read(a.root, arm) for arm in ARMS}
    if any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, c="R": np.array([D[arm][t][c] for t in TAGS])
    idx = np.random.default_rng(12345).integers(0, len(TAGS), (10000, len(TAGS)))

    def st(d):
        bs = np.nanmean(d[idx], 1)
        return dict(mean=float(np.nanmean(d)), ci=[float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))],
                    pos=int((d > 0).sum()))

    def persist(x):
        s = st(V(x, "SOK"))
        return s, bool(s["mean"] >= 0.60 and s["ci"][0] > 0.55)

    def pays(x, c, n):
        vc, vn = st(V(x) - V(c)), st(V(x) - V(n))
        return dict(vs_key=vc, vs_k0=vn), bool(vc["ci"][0] > 0 and vn["ci"][0] > 0)

    T = {}; Vd = {}
    for pid, x, c, n in (("P-1", "e8FS", "e8FSc", "k0"), ("P-3", "e8FSm", "e8FSmc", "k0"),
                         ("P-4", "e8RFS", "e8RFSc", "k0R"), ("P-5", "e8RFSm", "e8RFSmc", "k0R")):
        ps, ph = persist(x); py, yh = pays(x, c, n)
        T[pid] = dict(SOK_late=ps, persist=ph, R=py, pays=yh)
        Vd[pid] = "HIT" if ph and yh else "miss"
    e = st(V("e8FS", "R_early") - V("k0", "R_early"))
    T["P-2"] = dict(R_early=e); Vd["P-2"] = "HIT" if e["ci"][0] > 0 else "miss"
    v = st(V("e8FS", "SOK_early"))
    T["P-6"] = dict(SOK_early=v); Vd["P-6"] = "HIT" if v["ci"][0] > 0.70 else "miss"
    if Vd["P-6"] == "miss":
        oc = "invalid"
    elif Vd["P-1"] == "HIT":
        oc = "persists and pays"
    elif Vd["P-2"] == "HIT" and not T["P-1"]["persist"]:
        oc = "pays but decays"
    elif Vd["P-2"] == "miss" and T["P-1"]["R"]["vs_key"]["ci"][0] <= 0:
        oc = "does not pay"
    else:
        oc = "indeterminate"
    rep = {f"{x}-{y}": st(V(x) - V(y)) for x, y in (("e8FSm", "e8FS"), ("e8RFSm", "e8RFS"), ("e8FS", "k0"),
                                                     ("e8FSm", "k0"), ("e8RFS", "k0R"), ("e8RFSm", "k0R"))}
    rep.update({f"early {x}-{n}": st(V(x, "R_early") - V(n, "R_early"))
                for x, n in (("e8FSm", "k0"), ("e8RFS", "k0R"), ("e8RFSm", "k0R"), ("e8FSc", "k0"))})
    cells = {arm: {c: float(np.nanmean(V(arm, c))) for c in ("R", "SOK", "lt", "R_early", "SOK_early")} for arm in ARMS}
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
