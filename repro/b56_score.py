"""Batch 56 scorer (designs/b56_very_long.md; frozen with it). From-scratch frame arms at 10000 generations
(e1n_ratchet.py) at L1 = (enc 0.05, dec 0.02) anchor and L2 = (0.025, 0.005). Runs <root>/e1n_<arm>_<lvl>_g10000_b56_<b>
(arms e8F, e8Fc) and <root>/e1n_k0_g10000_b56_<b>; b = 0..2; tags _b56s00..29. Windows by generation number: late
6667-9999 (scored), mid 1334-1999, early 266-399, all read from the same runs. Columns R, sign_ok (SO), lt. Paired
bootstrap over tags, B 10000, seed 12345. Uses b54_score.score (frozen with batch 54 and again here).
  A(lvl, win) = R(e8F) - R(e8Fc); CODE(lvl) = A(late) CI lower > 0 AND SO(e8F, late) mean >= 0.60 with CI lower > 0.55
  VAL(lvl) R(e8Fc) - R(k0) (late) CI upper < 0.25
  P-1 (primary) CODE(L2)        P-2 (anchor) CODE(L1) misses
  P-3 GROW(L2, early) = A(late) - A(early) CI lower > 0       P-4 (primary) GROW(L2, mid) = A(late) - A(mid) CI lower > 0
  OUTCOME: "invalid" if VAL(L2) misses; "code from scratch by 10000 generations" if P-1 HIT; "the gain still grows
    after 2000 generations, no code" if P-4 HIT; "the gain grows then stalls, no code" if P-3 HIT; "no code and no
    growth by 10000 generations" otherwise.
Prints only "written".  python b56_score.py [--root runs/j2live] [--out runs/b56_score.json] [--tagfmt _b56s{:02d}]"""
import json

from b54_score import score
from qalife_common import hv


def main():
    a, r = score(56, ("L1", "L2"), ("L2",), 10000, {"late": (6667, 9999), "mid": (1334, 1999), "early": (266, 399)})
    if r is None:
        print("pending"); return
    T = r["T"]
    Vd = {"VAL": {c: hv(T[c]["valid"]) for c in T}, "P-1": hv(T["L2"]["code"]), "P-2": hv(not T["L1"]["code"]),
          "P-3": hv(T["L2"]["GROW"]["early"]["ci"][0] > 0), "P-4": hv(T["L2"]["GROW"]["mid"]["ci"][0] > 0)}
    if not T["L2"]["valid"]:
        oc = "invalid"
    elif Vd["P-1"] == "HIT":
        oc = "code from scratch by 10000 generations"
    elif Vd["P-4"] == "HIT":
        oc = "the gain still grows after 2000 generations, no code"
    elif Vd["P-3"] == "HIT":
        oc = "the gain grows then stalls, no code"
    else:
        oc = "no code and no growth by 10000 generations"
    json.dump(dict(verdicts=Vd, OUTCOME=oc, per_level=T, cells=r["cells"]), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
