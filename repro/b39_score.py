"""Batch 39 scorer (designs/b39_frame_block.md; frozen with it). Genetic memory blocked by a shared random
transmission frame (e1f_ratchet.py flag F). New runs: <root>/e1f_<arm>_w<W>_b39_<b>, W in {S (static), 10, 50}.
Reused comparators: batch 37 e1d_<arm>_b37_<b> (static e8 e8c k8 k0; G 10 k8R k0R e8R) and batch 38
e1e_<arm>_g50_b38_<b> (G 50 e8R e8Rc k8R k0R). Tags _b37s00..29, R_late = mean R over the last third (gens 267-399).
Paired bootstrap over tags, B 10000, seed 12345 (one shared index draw).
  P-1 R(e8F) - R(e8Fc) > 0 (static)                       CI excludes 0
  P-2 R(e8RF) - R(e8RFc) > 0 at G 10 or G 50              Holm over the 2, one-sided bootstrap p, family alpha 0.025
  P-3 (validity) R(e8Fc) - R(k0) < 0.25 (static)          upper CI < 0.25; a miss means the frame did not block memory
  P-4 R(e16F) - R(e16Fc) > 0 (static)                     CI excludes 0
  P-5 R(e8F) - R(k8) > 0 (static)                         CI excludes 0
  python b39_score.py [--root runs/j2live] [--out runs/b39_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b37s{i:02d}" for i in range(30)]
NEW = {"S": ["e8F", "e8Fc", "e16F", "e16Fc"], "10": ["e8RF", "e8RFc", "e16RF", "e16RFc"], "50": ["e8RF", "e8RFc", "e16RF", "e16RFc"]}
OLD = {("S", a): f"e1d_{a}_b37" for a in ("e8", "e8c", "k8", "k0")}
OLD.update({("10", a): f"e1d_{a}_b37" for a in ("e8R", "k8R", "k0R")})
OLD.update({("50", a): f"e1e_{a}_g50_b38" for a in ("e8R", "e8Rc", "k8R", "k0R")})


def read(root, stem):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"{stem}_{b}")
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
        out[tag] = float(np.mean([float(x["R"]) for x in rs[lo:]]))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b39_score.json"))
    a = ap.parse_args()
    stems = {(W, arm): f"e1f_{arm}_w{W}_b39" for W, arms in NEW.items() for arm in arms}
    stems.update(OLD)
    D = {k: read(a.root, s) for k, s in stems.items()}
    if any(v is None for v in D.values()):
        print("pending"); return
    rng = np.random.default_rng(12345)
    n = len(TAGS); idx = rng.integers(0, n, (10000, n))
    C = {}

    def con(name, x, y):
        d = np.array([D[x][t] - D[y][t] for t in TAGS]); bs = d[idx].mean(1)
        C[name] = dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                       pos=int((d > 0).sum()), p_le0=float((bs <= 0).mean()))
        return C[name]

    S = lambda arm: ("S", arm)
    p1 = con("P-1 e8F-e8Fc", S("e8F"), S("e8Fc"))
    p2 = [con("P-2 e8RF-e8RFc G10", ("10", "e8RF"), ("10", "e8RFc")), con("P-2 e8RF-e8RFc G50", ("50", "e8RF"), ("50", "e8RFc"))]
    p3 = con("P-3 e8Fc-k0", S("e8Fc"), S("k0"))
    p4 = con("P-4 e16F-e16Fc", S("e16F"), S("e16Fc"))
    p5 = con("P-5 e8F-k8", S("e8F"), S("k8"))
    for name, x, y in [("X e8F-e8", S("e8F"), S("e8")), ("X e8c-k0", S("e8c"), S("k0")), ("X e16F-e8F", S("e16F"), S("e8F")),
                       ("X e8F-k0", S("e8F"), S("k0")),
                       ("X G10 e8RF-k8R", ("10", "e8RF"), ("10", "k8R")), ("X G10 e8RF-k0R", ("10", "e8RF"), ("10", "k0R")),
                       ("X G10 e8RF-e8R", ("10", "e8RF"), ("10", "e8R")), ("X G10 e16RF-e16RFc", ("10", "e16RF"), ("10", "e16RFc")),
                       ("X G50 e8RF-k8R", ("50", "e8RF"), ("50", "k8R")), ("X G50 e8RF-k0R", ("50", "e8RF"), ("50", "k0R")),
                       ("X G50 e8RF-e8R", ("50", "e8RF"), ("50", "e8R")), ("X G50 e8RFc-e8Rc", ("50", "e8RFc"), ("50", "e8Rc")),
                       ("X G50 e16RF-e16RFc", ("50", "e16RF"), ("50", "e16RFc"))]:
        con(name, x, y)
    hit = lambda c: c["mean"] > 0 and c["ci"][0] > 0
    ps = sorted((c["p_le0"], i) for i, c in enumerate(p2))
    holm = []
    for j, (p, i) in enumerate(ps):
        if p <= 0.025 / (2 - j) and p2[i]["mean"] > 0:
            holm.append(["G10", "G50"][i])
        else:
            break
    V = {"P-1": "HIT" if hit(p1) else "miss", "P-2": "HIT" if holm else "miss",
         "P-3": "HIT" if p3["ci"][1] < 0.25 else "miss", "P-4": "HIT" if hit(p4) else "miss", "P-5": "HIT" if hit(p5) else "miss"}
    cells = {f"{W}_{arm}": float(np.mean(list(v.values()))) for (W, arm), v in D.items()}
    out = dict(verdicts=V, holm_P2=holm, contrasts=C, cells=cells)
    json.dump(out, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
