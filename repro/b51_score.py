"""Batch 51 scorer (designs/b51_total_load.md; frozen with it). Encoder AND decoder mutation SD lowered together,
unseeded, under the shared frame (e1n_ratchet.py). Runs: <root>/e1n_<arm>_<lvl>_b51_<b> (arms e8F, e8Fc; levels
L1 = (enc 0.05, dec 0.02), L2 = (0.025, 0.005), L3 = (0.01, 0.002)) and <root>/e1n_k0_b51_<b>; b = 0..2; tags
_b51s00..29; static world, 400 generations.
Per tag, generations 266-399: R and SO (sign_ok over all 16 features, read on what children receive).
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
  A_bits(lvl) = R(e8F) - R(e8Fc); CODE(lvl) = A_bits CI lower > 0 AND SO(e8F) mean >= 0.60 with CI lower > 0.55
  P-3 (validity, per level) R(e8Fc) - R(k0) CI upper < 0.25; a level where it misses is "invalid" and excluded
  P-1 (primary) CODE at >= 1 of L2, L3: Holm over the valid low levels on the one-sided A_bits p (family alpha 0.025),
      AND the SO condition at that level
  P-2 (monotonicity) OLS slope of mean A_bits on log2(decoder SD) over the valid levels < 0 (CI upper < 0)
  P-4 (anchor) CODE(L1) misses (replicates batches 39 and 48)
  OUTCOME: "code from scratch at low total load" if P-1 HIT; "total load helps, no code" if P-1 miss and P-2 HIT;
           "load is not the lever" if P-1 miss and P-2 miss; "invalid" if P-3 misses at every level.
Prints only "written".
  python b51_score.py [--root runs/j2live] [--out runs/b51_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b51s{i:02d}" for i in range(30)]
SDS = {"L1": 0.02, "L2": 0.005, "L3": 0.002}  # decoder SD of each level (encoder 0.05, 0.025, 0.01)


def read(root, stem):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"{stem}_b51_{b}")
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
        f = lambda c: float(np.nanmean([float(x[c]) for x in rs[lo:] if x[c] not in ("", "nan")] or [np.nan]))  # noqa: E731
        out[tag] = dict(R=f("R"), SO=f("sign_ok"), lt=f("lt"))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b51_score.json"))
    a = ap.parse_args()
    D = {(arm, c): read(a.root, f"e1n_{arm}_{c}") for arm in ("e8F", "e8Fc") for c in SDS}
    K0 = read(a.root, "e1n_k0")
    if K0 is None or any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, c, col="R": np.array([D[(arm, c)][t][col] for t in TAGS])  # noqa: E731
    k0 = np.array([K0[t]["R"] for t in TAGS])
    idx = np.random.default_rng(12345).integers(0, len(TAGS), (10000, len(TAGS)))

    def st(d):
        bs = d[idx].mean(1)
        return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                    pos=int((d > 0).sum()), p_le0=float((bs <= 0).mean()))

    T = {}
    valid = {}
    for c in SDS:
        bits = st(V("e8F", c) - V("e8Fc", c)); so = st(V("e8F", c, "SO")); key = st(V("e8Fc", c) - k0)
        valid[c] = key["ci"][1] < 0.25
        T[c] = dict(A_bits=bits, SO=so, key_minus_k0=key, e8F_minus_k0=st(V("e8F", c) - k0), valid=bool(valid[c]),
                    code=bool(bits["ci"][0] > 0 and so["mean"] >= 0.60 and so["ci"][0] > 0.55))
    low = [c for c in ("L2", "L3") if valid[c]]
    ps = sorted((T[c]["A_bits"]["p_le0"], c) for c in low); holm = []
    for i, (p, c) in enumerate(ps):
        if p <= 0.025 / (len(low) - i) and T[c]["A_bits"]["mean"] > 0:
            holm.append(c)
        else:
            break
    p1 = [c for c in holm if T[c]["SO"]["mean"] >= 0.60 and T[c]["SO"]["ci"][0] > 0.55]
    vs = [c for c in SDS if valid[c]]
    if len(vs) >= 2:
        x = np.log2([SDS[c] for c in vs]); xc = x - x.mean()
        Y = np.stack([V("e8F", c) - V("e8Fc", c) for c in vs], 1)
        f = lambda Ym: float((Ym.mean(0) * xc).sum() / (xc ** 2).sum())  # noqa: E731
        bs = np.array([f(Y[i]) for i in idx]); slope = dict(slope=f(Y), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
        Ys = np.stack([V("e8F", c, "SO") for c in vs], 1); bss = np.array([f(Ys[i]) for i in idx])
        so_slope = dict(slope=f(Ys), ci=[float(np.percentile(bss, 2.5)), float(np.percentile(bss, 97.5))])
    else:
        slope = so_slope = dict(slope=float("nan"), ci=[float("nan")] * 2)
    Vd = {"P-1": "HIT" if p1 else "miss", "P-2": "HIT" if slope["ci"][1] < 0 else "miss",
          "P-3": {c: ("HIT" if valid[c] else "miss") for c in SDS}, "P-4": "HIT" if not T["L1"]["code"] else "miss"}
    if not vs:
        oc = "invalid"
    elif p1:
        oc = "code from scratch at low total load"
    elif Vd["P-2"] == "HIT":
        oc = "total load helps, no code"
    else:
        oc = "load is not the lever"
    cells = {f"{arm}_{c}": dict(R=float(V(arm, c).mean()), SO=float(np.nanmean(V(arm, c, "SO"))),
                                lt=float(np.nanmean([D[(arm, c)][t]["lt"] for t in TAGS]))) for arm in ("e8F", "e8Fc") for c in SDS}
    cells["k0"] = dict(R=float(k0.mean()))
    json.dump(dict(verdicts=Vd, OUTCOME=oc, holm_P1=holm, code_P1=p1, slope_bits=slope, slope_SO_reported=so_slope,
                   per_SD=T, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
