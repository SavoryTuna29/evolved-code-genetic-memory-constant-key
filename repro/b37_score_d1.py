"""Batch 37 scorer (designs/b37_code_controls.md; frozen with it). Reads <root>/e1d_<arm>_b37_<b>/{log,transfer}.csv.
Arms e4 e8 k4 k8 k0 (static world), e4c e8c (constant key), e8w (winner shuffle), e8s (random-adult shuffle),
e4R e8R k4R k8R k0R (world redrawn every 10 generations); tags _b37s00..29. Per tag: R_late = mean training reward over the last third of generations;
TR_late = mean transfer reward over transfer rows in the last third (as batch 25). Paired bootstrap over tags,
B 10000, seed 12345; HIT = registered direction with the CI excluding 0.
  P-1 R(e8R) - R(k8R) > 0; P-2 R(e4R) - R(k4R) > 0; P-3 TR(e8R) - TR(k8R) > 0; P-4 R(e8) - R(e8c) > 0;
  P-5 R(e8) - R(e8w) > 0; P-6 R(e8R) - R(k0R) > 0. X-* contrasts are reported, not predicted.
  python b37_score.py [--root runs/j2live] [--out runs/b37_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

ARMS = ["e4", "e8", "k4", "k8", "k0", "e4c", "e8c", "e8w", "e8s", "e4R", "e8R", "k4R", "k8R", "k0R"]
TAGS = [f"_b37s{i:02d}" for i in range(30)]


def read(root, arm):
    L, T = {}, {}
    for b in range(3):
        d = os.path.join(root, f"e1d_{arm}_b37_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for r in csv.DictReader(open(os.path.join(d, "log.csv"))):
            L.setdefault(r["tag"], []).append(r)
        for r in csv.DictReader(open(os.path.join(d, "transfer.csv"))):
            T.setdefault(r["tag"], []).append(r)
    out = {}
    for tag in TAGS:
        rs = L[tag]; G = len(rs); lo = 2 * G // 3
        tr = [x for x in T[tag] if int(x["gen"]) >= lo]
        out[tag] = dict(R=float(np.mean([float(x["R"]) for x in rs[lo:]])), TR=float(np.mean([float(x["TR"]) for x in tr])))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b37_score.json"))
    a = ap.parse_args()
    D = {arm: read(a.root, arm) for arm in ARMS}
    if any(v is None for v in D.values()):
        print("pending"); return
    rng = np.random.default_rng(12345)
    C = {}
    for pid, (x, y, k) in {"P-1": ("e8R", "k8R", "R"), "P-2": ("e4R", "k4R", "R"), "P-3": ("e8R", "k8R", "TR"),
                           "P-4": ("e8", "e8c", "R"), "P-5": ("e8", "e8w", "R"), "P-6": ("e8R", "k0R", "R"),
                           "X-e8-k8": ("e8", "k8", "R"), "X-e4-e4c": ("e4", "e4c", "R"), "X-e8c-k0": ("e8c", "k0", "R"),
                           "X-e8w-e8s": ("e8w", "e8s", "R"), "X-e8-e8R": ("e8", "e8R", "R"), "X-k8-k8R": ("k8", "k8R", "R")}.items():
        d = np.array([D[x][t][k] - D[y][t][k] for t in TAGS])
        bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
        ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
        C[pid] = dict(mean=float(d.mean()), ci=ci, n=len(d), pos=int((d > 0).sum()),
                      verdict="HIT" if d.mean() > 0 and ci[0] > 0 else "miss")
    cells = {arm: {k: float(np.mean([D[arm][t][k] for t in TAGS])) for k in ("R", "TR")} for arm in ARMS}
    out = dict(verdicts={k: v["verdict"] for k, v in C.items() if k.startswith("P-")}, contrasts=C, cells=cells)
    json.dump(out, open(a.out, "w"), indent=1)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
