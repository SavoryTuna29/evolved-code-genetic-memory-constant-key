"""Batch 25 scorer (designs/b25_evolved_code.md; frozen with it). Reads <root>/e1c_<arm>_b25_<b>/{log,transfer}.csv
(tag column). Arms: e4 e8 e16 e64 (evolved code), k4 k8 k16 k64 (paper 6's fixed code), k0 (no culture).
Per tag (seed): R_late = mean training reward over the last third of generations; TR_late = mean transfer reward over
transfer rows in the last third; TC = the ceiling. Gains vs k0 (same tag): dR = R_late - R_late(k0), dT = TR_late -
TR_late(k0). Rule-likeness RL = dT / (TC - TR_k0) - dR / (O_late - R_late(k0))? No: RL is registered simply as the
TRANSFER SHARE of the gain, RL = dT / (dT + dR) per tag (undefined if dT + dR <= 0: registered undefined state, dropped
and listed).
  GATE (stage 1, pilot tags _bp0.._bp5; e16 and k0 only): R_late(e16) - R_late(k0) > 0, paired CI excluding 0.
  P-1 RL(e8) - RL(e64) > 0 (paired; narrow channel -> more rule-like evolved code)
  P-2 TR_late(e16) - TR_late(k16) > 0 (evolved code transfers better than the fixed code at the same narrow k)
  P-3 R_late(e64) - R_late(k64) < 0 (at a wide channel the evolved code does worse in training than the fixed code)
  Reported: every arm's R_late, TR_late, RL; rule_share and dec_rule trajectories (evolved arms).
Bootstrap over tags, B 10000, seed 12345.  python b25_score.py --stage gate|main [--root runs/j2live]"""
import argparse
import csv
import json
import math
import os

import numpy as np

ARMS = ["e4", "e8", "e16", "e64", "k4", "k8", "k16", "k64", "k0"]


def read(root, arm, stage):
    pat = "_bp" if stage == "gate" else "_b25s"
    L, T = {}, {}
    b = 0
    while True:
        d = os.path.join(root, f"e1c_{arm}_b25{'p' if stage == 'gate' else ''}_{b}")
        if not os.path.isdir(d):
            break
        if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
            raise SystemExit(f"unfinished {d}")
        for r in csv.DictReader(open(os.path.join(d, "log.csv"))):
            L.setdefault(r["tag"], []).append(r)
        for r in csv.DictReader(open(os.path.join(d, "transfer.csv"))):
            T.setdefault(r["tag"], []).append(r)
        b += 1
    out = {}
    for tag, rs in L.items():
        if not tag.startswith(pat):
            continue
        G = len(rs); lo = 2 * G // 3
        tr = [x for x in T[tag] if int(x["gen"]) >= lo]
        out[tag] = dict(R=float(np.mean([float(x["R"]) for x in rs[lo:]])), TR=float(np.mean([float(x["TR"]) for x in tr])),
                        TC=float(T[tag][-1]["TC"]))
    return out


def boot(x):
    rng = np.random.default_rng(12345)
    x = np.asarray(x, float)
    bs = x[rng.integers(0, len(x), (10000, len(x)))].mean(1)
    return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=("gate", "main"))
    ap.add_argument("--root", default="runs/j2live")
    a = ap.parse_args()
    if a.stage == "gate":
        e, k0 = read(a.root, "e16", "gate"), read(a.root, "k0", "gate")
        x = [e[t]["R"] - k0[t]["R"] for t in sorted(e)]
        ci = boot(x)
        out = dict(mean=float(np.mean(x)), ci=ci, n=len(x), PASS=bool(np.mean(x) > 0 and ci[0] > 0))
        json.dump(out, open("runs/b25_gate.json", "w"), indent=1); print(out); return
    D = {arm: read(a.root, arm, "main") for arm in ARMS}
    tags = sorted(D["k0"])
    assert len(tags) == 30 and all(len(D[arm]) == 30 for arm in ARMS), {arm: len(D[arm]) for arm in ARMS}
    RL, und = {}, {}
    for arm in ARMS[:-1]:
        RL[arm], und[arm] = {}, []
        for t in tags:
            dR = D[arm][t]["R"] - D["k0"][t]["R"]; dT = D[arm][t]["TR"] - D["k0"][t]["TR"]
            if dR + dT > 0:
                RL[arm][t] = dT / (dR + dT)
            else:
                und[arm].append(t)
    pr = lambda f: (lambda x: dict(mean=float(np.mean(x)), ci=boot(x), n=len(x), pos=int(np.sum(np.array(x) > 0))))(f)  # noqa: E731
    ts = sorted(set(RL["e8"]) & set(RL["e64"]))
    C = {"P-1": pr([RL["e8"][t] - RL["e64"][t] for t in ts]),
         "P-2": pr([D["e16"][t]["TR"] - D["k16"][t]["TR"] for t in tags]),
         "P-3": pr([D["e64"][t]["R"] - D["k64"][t]["R"] for t in tags])}
    V = {"P-1": C["P-1"]["mean"] > 0 and C["P-1"]["ci"][0] > 0, "P-2": C["P-2"]["mean"] > 0 and C["P-2"]["ci"][0] > 0,
         "P-3": C["P-3"]["mean"] < 0 and C["P-3"]["ci"][1] < 0}
    cells = {arm: dict(R=float(np.mean([D[arm][t]["R"] for t in tags])), TR=float(np.mean([D[arm][t]["TR"] for t in tags])),
                       RL=float(np.mean(list(RL[arm].values()))) if arm in RL and RL[arm] else math.nan) for arm in ARMS}
    out = dict(verdicts={k: ("HIT" if v else "miss") for k, v in V.items()}, contrasts=C, cells=cells, undefined_RL=und)
    json.dump(out, open("runs/b25_score.json", "w"), indent=1)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
