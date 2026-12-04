"""E1e (batch 38): rate-of-change sweep for the evolved code. A thin wrapper over e1d_ratchet.py (unchanged, frozen
in batch 37): it sets e1d.REDRAW_G (the world is redrawn every G generations, g > 0, g % G == 0) and calls e1d.run.
Arms are e1d's (<e|k><k>[R][c|w|s]); with G = 10 a run is byte-identical to e1d's run of the same arm and tag.
  python e1e_ratchet.py --arm e8Rc --redraw 25 --tags _x0 --gens 400 --outdir DIR"""
import argparse
import csv
import json
import os
import time
import zlib

import e1d_ratchet as E
import e1c_ratchet as C
import e1b_ratchet as B


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True)
    ap.add_argument("--redraw", type=int, required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--gens", type=int, default=400)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args()
    assert a.redraw >= 1
    E.REDRAW_G = a.redraw
    pa = E.parse(a.arm)
    os.makedirs(a.outdir, exist_ok=True)
    t0 = time.time()
    crc = lambda f: zlib.crc32(open(os.path.abspath(f), "rb").read())
    cfg = dict(exp="E1e", arm=a.arm, tags=a.tags.split(","), gens=a.gens, code_crc32=crc(__file__),
               e1d_crc32=crc(E.__file__),
               consts=dict(SD_E=C.SD_E, SD_D=C.SD_D, Z=C.Z, F=B.F, EVOLVED=int(pa["evo"]), K=pa["k"],
                           REDRAW=int(pa["redraw"]), REDRAW_G=E.REDRAW_G, MODE=pa["mode"] or "none"))
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    with open(os.path.join(a.outdir, "log.csv"), "w", newline="") as lf, open(os.path.join(a.outdir, "transfer.csv"), "w", newline="") as tf:
        lw, tw = csv.writer(lf), csv.writer(tf)
        lw.writerow(["tag", "gen", "R", "R5", "O", "lt", "sign_ok", "rule_share", "dec_rule"])
        tw.writerow(["tag", "gen", "TR", "TR5", "TO", "TC"])
        for tag in a.tags.split(","):
            E.run(a.arm, tag, a.gens, lw, tw)
            lf.flush(); tf.flush()
    cfg["minutes"] = round((time.time() - t0) / 60, 3)
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    print(json.dumps(dict(arm=a.arm, redraw=a.redraw, minutes=cfg["minutes"])))


if __name__ == "__main__":
    main()
