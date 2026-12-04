"""Batch 52 scorer (designs/b52_grounded_bit.md; frozen with it). Grounded signal under the frame (e1o_ratchet.py).
Runs: <root>/e1o_<arm>_<g>_b52_<b>, arms e8FG (grounded bit 0 + 7 free bits), e8FGc (constant key), e8FG1 (grounded
bit only), at g400 (400 generations) and g2000 (2000 generations); <root>/e1o_k0_g400_b52_<b>. b = 0..2; tags
_b52s00..29. Readouts per tag over the last third of each run: R; SO0 (decoded sign accuracy on rule feature 0);
SOR (decoded sign accuracy over rule features 1..15).
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
  ONTOP(g) = R(e8FG) - R(e8FG1) CI lower > 0 AND SOR(e8FG) mean >= 0.60 with CI lower > 0.55
  V-G (validity, g400) R(e8FG1) - R(e8FGc) CI lower > 0 AND SO0(e8FG1) mean >= 0.75: the grounded bit works and pays
  V-K (validity, g400) R(e8FGc) - R(k0) CI upper < 0.25: the frame still blocks the genetic prior
  P-1 (primary) ONTOP(g400)            P-2 R(e8FG) - R(e8FG1) CI lower > 0, g400
  P-3 SOR(e8FG) - SOR(e8FG1) CI lower > 0, g400
  P-4 (primary) ONTOP(g2000)           P-5 SOR(e8FG) - SOR(e8FG1) CI lower > 0, g2000
  OUTCOME: "invalid" if V-G misses; else "code builds on a grounded bit" if P-1 or P-4 HIT; else "partial extension"
           if any of P-2, P-3, P-5 HIT; else "no extension". Prints only "written".
  python b52_score.py [--root runs/j2live] [--out runs/b52_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b52s{i:02d}" for i in range(30)]
ARMS = ["e8FG", "e8FGc", "e8FG1"]


def read(root, stem):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"{stem}_b52_{b}")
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
        out[tag] = dict(R=f("R"), SO0=f("so0"), SOR=f("sor"), lt=f("lt"))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b52_score.json"))
    a = ap.parse_args()
    D = {(arm, g): read(a.root, f"e1o_{arm}_{g}") for arm in ARMS for g in ("g400", "g2000")}
    K0 = read(a.root, "e1o_k0_g400")
    if K0 is None or any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, g, c="R": np.array([D[(arm, g)][t][c] for t in TAGS])  # noqa: E731
    k0 = np.array([K0[t]["R"] for t in TAGS])
    idx = np.random.default_rng(12345).integers(0, len(TAGS), (10000, len(TAGS)))

    def st(d):
        bs = d[idx].mean(1)
        return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))

    def ontop(g):
        r, s = st(V("e8FG", g) - V("e8FG1", g)), st(V("e8FG", g, "SOR"))
        return dict(R_vs_G1=r, SOR=s, hit=bool(r["ci"][0] > 0 and s["mean"] >= 0.60 and s["ci"][0] > 0.55))

    vg_r = st(V("e8FG1", "g400") - V("e8FGc", "g400")); vg_s = st(V("e8FG1", "g400", "SO0"))
    vk = st(V("e8FGc", "g400") - k0)
    T = {"V-G": dict(R_G1_minus_key=vg_r, SO0_G1=vg_s), "V-K": dict(key_minus_k0=vk),
         "P-1": ontop("g400"), "P-2": st(V("e8FG", "g400") - V("e8FG1", "g400")),
         "P-3": st(V("e8FG", "g400", "SOR") - V("e8FG1", "g400", "SOR")),
         "P-4": ontop("g2000"), "P-5": st(V("e8FG", "g2000", "SOR") - V("e8FG1", "g2000", "SOR"))}
    vgh = vg_r["ci"][0] > 0 and vg_s["mean"] >= 0.75
    Vd = {"V-G": "HIT" if vgh else "miss", "V-K": "HIT" if vk["ci"][1] < 0.25 else "miss",
          "P-1": "HIT" if T["P-1"]["hit"] else "miss", "P-2": "HIT" if T["P-2"]["ci"][0] > 0 else "miss",
          "P-3": "HIT" if T["P-3"]["ci"][0] > 0 else "miss", "P-4": "HIT" if T["P-4"]["hit"] else "miss",
          "P-5": "HIT" if T["P-5"]["ci"][0] > 0 else "miss"}
    if not vgh:
        oc = "invalid"
    elif "HIT" in (Vd["P-1"], Vd["P-4"]):
        oc = "code builds on a grounded bit"
    elif "HIT" in (Vd["P-2"], Vd["P-3"], Vd["P-5"]):
        oc = "partial extension"
    else:
        oc = "no extension"
    rep = {"SOR_FG_2000_minus_400": st(V("e8FG", "g2000", "SOR") - V("e8FG", "g400", "SOR")),
           "R_FG_minus_k0_g400": st(V("e8FG", "g400") - k0), "R_FG1_minus_k0_g400": st(V("e8FG1", "g400") - k0),
           "R_FG_minus_G1_g2000": st(V("e8FG", "g2000") - V("e8FG1", "g2000"))}
    cells = {f"{arm}_{g}": {c: float(np.nanmean(V(arm, g, c))) for c in ("R", "SO0", "SOR", "lt")} for arm in ARMS for g in ("g400", "g2000")}
    cells["k0_g400"] = dict(R=float(k0.mean()))
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
