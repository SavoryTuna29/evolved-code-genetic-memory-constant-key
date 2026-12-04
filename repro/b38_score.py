"""Batch 38 scorer (designs/b38_rate_sweep.md; frozen with it). Rate-of-change sweep of the evolved code.
Runs: <root>/e1e_<arm>_g<G>_b38_<b> for G in GS (arms e8R e8Rc k8R k0R), except that the G 10 cells of e8R k8R k0R
are batch 37's <root>/e1d_<arm>_b37_<b> (identical code path; the reuse check job e1e_e8R_g10_b38chk_0 must be
cmp-identical to e1d_e8R_b37_0, else this scorer stops). Static-world cells (reported) are batch 37's e8 e8c k8 k0.
Per tag (_b37s00..29): R_late = mean training reward over the last third of the 400 generations.
Per seed and G: A_gene = R(e8Rc) - R(k0R); A_cult = R(k8R) - R(k0R); A_bits = R(e8R) - R(e8Rc); A_code = R(e8R) - R(k8R).
Paired bootstrap over tags, B 10000, seed 12345 (one generator, used in the order below).
  P-1 slope of A_gene on log2 G > 0                    (CI of the bootstrapped OLS slope excludes 0)
  P-2 A_code(G 2) < 0 AND A_code(G 200) > 0           (both CIs exclude 0 in the registered direction)
  P-3 A_bits > 0 at >= 1 G, Holm over the 7 G (one-sided bootstrap p = share of resampled means <= 0, family alpha 0.025)
  P-4 slope of A_cult on log2 G > 0
  P-5 A_gene(G 2) < 0
  python b38_score.py [--root runs/j2live] [--out runs/b38_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

GS = [2, 5, 10, 25, 50, 100, 200]
ARMS = ["e8R", "e8Rc", "k8R", "k0R"]
STATIC = ["e8", "e8c", "k8", "k0"]
TAGS = [f"_b37s{i:02d}" for i in range(30)]


def rdir(root, arm, G, b):
    if G == 10 and arm in ("e8R", "k8R", "k0R"):
        return os.path.join(root, f"e1d_{arm}_b37_{b}")
    if G is None:
        return os.path.join(root, f"e1d_{arm}_b37_{b}")
    return os.path.join(root, f"e1e_{arm}_g{G}_b38_{b}")


def read(root, arm, G):
    L = {}
    for b in range(3):
        d = rdir(root, arm, G, b)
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
        out[tag] = dict(R=float(np.mean([float(x["R"]) for x in rs[lo:]])), lt=float(np.mean([float(x["lt"]) for x in rs[lo:]])))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b38_score.json"))
    a = ap.parse_args()
    chk = [os.path.join(a.root, "e1e_e8R_g10_b38chk_0", "log.csv"), os.path.join(a.root, "e1d_e8R_b37_0", "log.csv")]
    if not all(os.path.exists(f) for f in chk):
        print("pending"); return
    if open(chk[0], "rb").read() != open(chk[1], "rb").read():
        raise SystemExit("REUSE CHECK FAILED: e1e G 10 rerun differs from batch 37; rerun the G 10 cells")
    D = {(arm, G): read(a.root, arm, G) for arm in ARMS for G in GS}
    S = {arm: read(a.root, arm, None) for arm in STATIC}
    if any(v is None for v in list(D.values()) + list(S.values())):
        print("pending"); return
    R = lambda arm, G: np.array([D[(arm, G)][t]["R"] for t in TAGS])
    A = {"gene": {G: R("e8Rc", G) - R("k0R", G) for G in GS}, "cult": {G: R("k8R", G) - R("k0R", G) for G in GS},
         "bits": {G: R("e8R", G) - R("e8Rc", G) for G in GS}, "code": {G: R("e8R", G) - R("k8R", G) for G in GS}}
    rng = np.random.default_rng(12345)
    n = len(TAGS); B = 10000
    idx = rng.integers(0, n, (B, n))
    x = np.log2(GS); xc = x - x.mean()

    def per_g(name):
        res = {}
        for G in GS:
            d = A[name][G]; bs = d[idx].mean(1)
            res[G] = dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                          pos=int((d > 0).sum()), p_le0=float((bs <= 0).mean()))
        return res

    def slope(name):
        Y = np.stack([A[name][G] for G in GS], 1)  # (n, 7)
        f = lambda Ym: float((Ym.mean(0) * xc).sum() / (xc ** 2).sum())
        bs = np.array([f(Y[i]) for i in idx])
        return dict(slope=f(Y), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])

    PG = {k: per_g(k) for k in A}
    SL = {k: slope(k) for k in ("gene", "cult", "bits", "code")}
    hit = lambda c, sign: (c[0] > 0) if sign > 0 else (c[1] < 0)
    V = {}
    V["P-1"] = "HIT" if SL["gene"]["slope"] > 0 and hit(SL["gene"]["ci"], 1) else "miss"
    V["P-2"] = "HIT" if PG["code"][2]["mean"] < 0 and hit(PG["code"][2]["ci"], -1) and PG["code"][200]["mean"] > 0 and hit(PG["code"][200]["ci"], 1) else "miss"
    ps = sorted((PG["bits"][G]["p_le0"], G) for G in GS)
    holm = []
    for i, (p, G) in enumerate(ps):
        if p <= 0.025 / (len(GS) - i) and PG["bits"][G]["mean"] > 0:
            holm.append(G)
        else:
            break
    V["P-3"] = "HIT" if holm else "miss"
    V["P-4"] = "HIT" if SL["cult"]["slope"] > 0 and hit(SL["cult"]["ci"], 1) else "miss"
    V["P-5"] = "HIT" if PG["gene"][2]["mean"] < 0 and hit(PG["gene"][2]["ci"], -1) else "miss"
    cells = {f"{arm}_g{G}": dict(R=float(np.mean([D[(arm, G)][t]["R"] for t in TAGS])),
                                 lt=float(np.mean([D[(arm, G)][t]["lt"] for t in TAGS]))) for arm in ARMS for G in GS}
    cells.update({f"{arm}_static": dict(R=float(np.mean([S[arm][t]["R"] for t in TAGS])),
                                        lt=float(np.mean([S[arm][t]["lt"] for t in TAGS]))) for arm in STATIC})
    m = [PG["code"][G]["mean"] for G in GS]  # reported: crossover of A_code (linear in log2 G), if any
    cross = [float(2 ** (x[i] + (x[i + 1] - x[i]) * (-m[i]) / (m[i + 1] - m[i]))) for i in range(len(GS) - 1) if m[i] < 0 <= m[i + 1]]
    out = dict(verdicts=V, holm_bits_G=holm, slopes=SL, per_G={k: {str(G): v for G, v in r.items()} for k, r in PG.items()},
               crossover_code_G=cross, cells=cells)
    json.dump(out, open(a.out, "w"), indent=1)
    print(V)


if __name__ == "__main__":
    main()
