"""Batch 36 scorer (designs/b36_second_world.md; frozen with it). Reads <root>/e1c_<arm>_b36_<b>/{log,transfer}.csv.
Arms e4 k4 e8 k8 k0, tags _b36s00..29 (world F32: 32 rule features). Per tag: R_late = mean training reward over the last third of generations;
TR_late = mean transfer reward over transfer rows in the last third (as batch 25). Paired bootstrap over tags,
B 10000, seed 12345; HIT = registered direction with the CI excluding 0.
  P-1 TR(e8) - TR(k8) > 0; P-2 TR(e4) - TR(k4) > 0; P-3 R(e8) - R(k8) > 0; P-4 R(e4) - R(k0) > 0
  python b36_score.py [--root runs/j2live] [--out runs/b36_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

ARMS = ["e4", "k4", "e8", "k8", "k0"]
TAGS = [f"_b36s{i:02d}" for i in range(30)]


def read(root, arm):
    L, T = {}, {}
    for b in range(3):
        d = os.path.join(root, f"e1c_{arm}_b36_{b}")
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
    ap.add_argument("--out", default=os.path.join(here, "runs", "b36_score.json"))
    a = ap.parse_args()
    D = {arm: read(a.root, arm) for arm in ARMS}
    if any(v is None for v in D.values()):
        print("pending"); return
    rng = np.random.default_rng(12345)
    C = {}
    for pid, (x, y, k) in {"P-1": ("e8", "k8", "TR"), "P-2": ("e4", "k4", "TR"), "P-3": ("e8", "k8", "R"),
                           "P-4": ("e4", "k0", "R")}.items():
        d = np.array([D[x][t][k] - D[y][t][k] for t in TAGS])
        bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
        ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
        C[pid] = dict(mean=float(d.mean()), ci=ci, n=len(d), pos=int((d > 0).sum()),
                      verdict="HIT" if d.mean() > 0 and ci[0] > 0 else "miss")
    cells = {arm: {k: float(np.mean([D[arm][t][k] for t in TAGS])) for k in ("R", "TR")} for arm in ARMS}
    out = dict(verdicts={k: v["verdict"] for k, v in C.items()}, contrasts=C, cells=cells)
    json.dump(out, open(a.out, "w"), indent=1)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
