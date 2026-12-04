"""Paper 13: exploratory post-scoring numbers (not pre-registered). Reads shipped logs only (via b25_score.read).
  rl_matched.k<k>   rule-likeness RL = dT / (dR + dT) per tag (gains vs k0, same tag; undefined if dR + dT <= 0),
                    evolved e<k> vs fixed k<k>: arm means and the paired difference with bootstrap CI (batch 25)
  gains.<arm>       mean dR and dT vs k0 (batch 25)
  b29_d1_identical  the two batch 29 jobs that ran the edited file, re-run with the frozen file: logs identical?
Bootstrap B 10000, seed 12345.  python analysis/p13_extra.py"""
import filecmp
import importlib.util
import json
import os
import sys

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
spec = importlib.util.spec_from_file_location("b25s", os.path.join(H, "b25_score.py"))
b25s = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]
spec.loader.exec_module(b25s)


def main():
    J = os.path.join(H, "runs", "j2live")
    D = {a: b25s.read(J, a, "main") for a in b25s.ARMS}
    tags = sorted(D["k0"])
    rng = np.random.default_rng(12345)

    def g(a, t):
        dR = D[a][t]["R"] - D["k0"][t]["R"]; dT = D[a][t]["TR"] - D["k0"][t]["TR"]
        return dR, dT, (dT / (dR + dT) if dR + dT > 0 else np.nan)
    out = {"rl_matched": {}, "gains": {}}
    for k in (4, 8, 16, 64):
        e = np.array([g(f"e{k}", t)[2] for t in tags]); f = np.array([g(f"k{k}", t)[2] for t in tags])
        m = ~np.isnan(e) & ~np.isnan(f); d = e[m] - f[m]
        bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
        out["rl_matched"][f"k{k}"] = dict(evolved=round(float(np.nanmean(e)), 3), fixed=round(float(np.nanmean(f)), 3),
                                          diff=dict(mean=round(float(d.mean()), 3), ci=[round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)], n=int(m.sum())))
    for a in b25s.ARMS:
        if a == "k0":
            continue
        out["gains"][a] = dict(dR=round(float(np.mean([g(a, t)[0] for t in tags])), 3), dT=round(float(np.mean([g(a, t)[1] for t in tags])), 3))
    ok = []
    for j in json.load(open(os.path.join(H, "runs", "b29_d1_affected.json"))):
        for fn in ("log.csv", "transfer.csv"):
            ok.append(filecmp.cmp(os.path.join(J, j, fn), os.path.join(H, "runs", "b29_d1_frozen", j, fn), shallow=False))
    out["b29_d1_identical"] = dict(all=all(ok), files=len(ok))
    json.dump(out, open(os.path.join(H, "runs", "p13_extra.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
