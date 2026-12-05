"""E1p (Q-ALIFE batches 53, 55): e1o_ratchet.py (batch 52, frozen) + flag S and --sd-e/--sd-d.
  S   shielded decoder (with G only): the free bits' decoder columns cannot write onto rule feature 0. D[:, 0, 1:] is
      held at 0: at founding, on the child's freshly mutated decoder Dn BEFORE it decodes, and after inheritance. The
      grounded column is handled exactly as in G (it keeps e1o's one generation of fresh decode noise). The mutation
      draw is made in full as in e1o (the overwritten values are discarded), so every random stream is unchanged.
  --sd-e / --sd-d  encoder / decoder mutation SD per birth (defaults C.SD_E = 0.05, C.SD_D = 0.02 reproduce e1o).
  Without S and at the default SDs, e1p equals e1o in every log column and in transfer.csv (checked before freezing).
--- e1o docstring follows ---
E1o (batch 52; grounded signal): e1f_ratchet.py (batch 39, frozen) + flags G and G1 (evolved arms with F only).
  G   grounded bit: bit 0 of the code is fixed from the start and never mutates. Encoder row 0 is the unit vector on
      rule feature 0 (bit 0 = sign of the framed estimate of feature 0); decoder column 0 has a single entry
      D[0, 0] = B.LEVEL[0][0] (the fixed code's sign-only magnitude). Through the frame this delivers the sign of the
      parent's estimate of rule feature 0. Bits 1..k-1 are free: founders and mutation as e1f.
  G1  grounded bit only: as G, but decoder columns 1..k-1 are held at 0 for ever, so only bit 0 reaches the child.
      This is the ceiling the free bits must beat.
  All random draws are made as in e1f (overwritten values are discarded), so other streams are unchanged.
  Extra log columns: so0 = decoded sign accuracy on rule feature 0; sor = decoded sign accuracy over rule features
  1..15 (a decoded mean of exactly 0 counts 0.5). Without G/G1 the run equals e1f in every e1f column.
--- e1f docstring follows ---
E1f (batch 39 DRAFT): genetic memory BLOCKED BY DESIGN. A copy of e1d_ratchet.py (batch 37, frozen) plus flag F:
  F  random transmission frame (evolved arms): for every birth, a fresh sign vector s in {-1,+1}^Z (Z = F + M) is
     drawn (stream seed + 6060). The sender encodes s * z (its estimate seen through the frame) and the receiver's
     decoded vector u is mapped back as s * u. Sender and receiver share the frame, so a working code still carries
     the world (a sign-equivariant code reproduces z), but a fixed genetic prior (constant key, or bits ignored)
     becomes s * u: a random sign per feature, mean zero over births. The decoder genes cannot store the world.
  Fixed-code arms are unchanged by F (their code is already world-general), so F is only legal on evolved arms.
  With F absent the run is byte-identical to e1d_ratchet.py (checked before freezing).
Original e1d notes follow.
E1d (batch 37; paper 13 red team M1/M2): controls for the evolved message code of e1c_ratchet.py.
The world, life, selection, encoder/decoder genes and readouts are e1c's (imported; e1c's own run() is not used, the loop
below reproduces it and adds three switches). Arm names: <e|k><k>[R][c|w|s].
  R  redrawn world: every REDRAW_G generations (g > 0, g % REDRAW_G == 0) the rule w, the training map (X, v), the 3
     transfer maps and the ceiling are drawn afresh from a separate stream (seed + 5555), so genes cannot memorise the
     world; only culture (and the genes' general ability to learn and encode) can carry knowledge between epochs.
  c  constant key (evolved arms): the child decodes a constant all-(+1) bit vector with its own inherited decoder
     instead of the parent's bits: a pure genetic prior through the same decoder (what the genes alone can store).
  w  winner shuffle (evolved arms): the child decodes the bits of ANOTHER child's tournament parent (a random
     permutation of the parent list, separate stream seed + 4243): sender quality kept, lineage match broken.
  s  random-adult shuffle as e1c's e<k>s (stream seed + 4242), kept for comparison.
With none of R/c/w/s the arm reproduces e1c_ratchet.py's e<k> / k<k> exactly (checked before freezing).
  python e1f_ratchet.py --arm e8RF --tags _x0 --gens 400 --outdir DIR"""
import argparse
import csv
import json
import os
import re
import time
import zlib

import numpy as np

import e1b_ratchet as B
import e1c_ratchet as C

REDRAW_G = 10
SD_D = C.SD_D
SD_E = C.SD_E


def parse(arm):
    m = re.fullmatch(r"([ek])(\d+)(R?)(F?)(G1|G)?(S?)([cws]?)", arm)
    if not m or (m.group(4) and m.group(1) != "e") or (m.group(5) and not m.group(4)) or (m.group(6) and m.group(5) != "G"):
        raise SystemExit(f"bad arm {arm}")
    return dict(evo=m.group(1) == "e", k=int(m.group(2)), redraw=m.group(3) == "R", frame=m.group(4) == "F",
                ground=m.group(5) or "", shield=m.group(6) == "S", mode=m.group(7))


def ground(E, D, mode, shield=False):
    """Hold the grounded bit (and, for G1, the silenced free bits; for S, the free bits' feature-0 row) fixed, in place."""
    E[:, 0, :] = 0.0; E[:, 0, 0] = 1.0
    D[:, :, 0] = 0.0; D[:, 0, 0] = B.LEVEL[0][0]
    if mode == "G1":
        D[:, :, 1:] = 0.0
    if shield:
        D[:, 0, 1:] = 0.0


def run(arm, tag, G, lw, tw):
    a = parse(arm)
    evo, k = a["evo"], a["k"]
    N, F, Z = B.N, B.F, C.Z
    seed = zlib.crc32(f"e1b|{tag}".encode()) % (2 ** 31)
    rng = np.random.default_rng(seed)
    w = B.new_world(rng)
    X, v = B.new_map(rng, w)
    trng = np.random.default_rng(seed + 777)
    tmaps = [B.new_map(trng, w) for _ in range(B.R_T)]
    TC = B.ceiling(seed, tmaps, w)
    grng = np.random.default_rng(seed + 9090)
    srng = np.random.default_rng(seed + 4242)
    wsrng = np.random.default_rng(seed + 4243)
    wrng = np.random.default_rng(seed + 5555)
    frng = np.random.default_rng(seed + 6060)
    lt = np.full(N, B.LT0)
    p = np.full(N, B.P0)
    if evo:
        E = grng.normal(0, 1, (N, k, Z)); D = np.zeros((N, Z, k))
        if a["ground"]:
            ground(E, D, a["ground"], a["shield"])
    msg = B.empty_msg(N)
    for g in range(G):
        if a["redraw"] and g > 0 and g % REDRAW_G == 0:  # new world epoch (separate stream; other streams unchanged)
            w = B.new_world(wrng)
            X, v = B.new_map(wrng, w)
            tmaps = [B.new_map(wrng, w) for _ in range(B.R_T)]
            TC = B.ceiling(seed, tmaps, w)
        R, R5, O, wh, ms, mc = B.live(rng, X, v, msg, lt)
        cand = rng.integers(0, N, size=(N, 3))
        par = cand[np.arange(N), R[cand].argmax(1)]
        if evo:
            z = C.z_of(wh, ms, mc)
            if a["frame"]:  # one frame per birth i, shared by the sender par[i] and the child i
                sfr = frng.choice((-1.0, 1.0), size=(N, Z))
                bits = C.evo_encode(E[par], sfr * z[par])  # bits[i] = what parent par[i] sends to child i
            else:
                bits = C.evo_encode(E, z)
            Dn = D[par] + grng.normal(0, SD_D, D.shape)
            if a["shield"]:
                Dn[:, 0, 1:] = 0.0  # S: the free bits cannot write onto rule feature 0, also at this decode
            if a["frame"]:
                if a["mode"] == "c":
                    rx = np.ones((N, k))
                elif a["mode"]:
                    raise SystemExit("F supports only the c mode")
                else:
                    rx = bits
                u = np.einsum("nzk,nk->nz", Dn, rx) * sfr  # decode, then undo the shared frame
                out = B.empty_msg(N)
                out["mr"][:] = u[:, :F]; out["mm"][:] = 1.0; out["ki"][:] = C.C_MSG * u[:, F:]; out["kc"][:] = C.C_MSG
                sent = out  # sign_ok is read on what the children receive (frame arms only)
            else:
                if a["mode"] == "c":
                    rx = np.ones((N, k))
                elif a["mode"] == "s":
                    rx = bits[srng.integers(0, N, N)]
                elif a["mode"] == "w":
                    rx = bits[par[wsrng.permutation(N)]]
                else:
                    rx = bits[par]
                out = C.evo_decode(Dn, rx)
                sent = C.evo_decode(D, np.ones((N, k)) if a["mode"] == "c" else bits)
            En = E[par] + grng.normal(0, SD_E, E.shape)
            zs = z.std(0) + 1e-9
            rs = (E[:, :, :F] * zs[:F]) ** 2; ms_ = (E[:, :, F:] * zs[F:]) ** 2
            rule_share = float((rs.sum((1, 2)) / (rs.sum((1, 2)) + ms_.sum((1, 2)))).mean())
            dec_rule = float(np.abs(D[:, :F]).mean() / (np.abs(D[:, F:]).mean() + 1e-12))
        else:
            out_all = B.encode(rng, k, p, wh, ms, mc, X)
            out = B.take(out_all, par)
            sent = out_all
            rule_share = float("nan"); dec_rule = float("nan")
        cov = sent["mm"] > 0
        so = float(((sent["mr"] * w[None, :]) > 0)[cov].mean()) if cov.any() else float("nan")
        hit = np.where(sent["mr"] == 0, 0.5, ((sent["mr"] * w[None, :]) > 0).astype(float))
        so0 = float(hit[:, 0].mean()); sor = float(hit[:, 1:].mean())
        lw.writerow([tag, g, round(R.mean(), 5), round(R5.mean(), 5), round(O.mean(), 5), round(lt.mean(), 5),
                     round(so, 5), round(rule_share, 5), round(dec_rule, 5), round(so0, 5), round(sor, 5)])
        if g % B.TEVAL == 0 or g == G - 1:
            tm = dict(sent, ki=np.zeros((N, B.M)), kc=np.zeros((N, B.M)))
            tr = np.mean([[x.mean(), b5.mean(), o.mean()] for (x, b5, o, *_) in
                          (B.tlive(seed, j, Xt, vt, tm, lt) for j, (Xt, vt) in enumerate(tmaps))], 0)
            tw.writerow([tag, g, *(round(float(x), 5) for x in tr), round(TC, 5)])
        msg = out
        lt = lt[par] + rng.normal(0, B.SD_LT, N)
        if evo:
            E, D = En, Dn
            if a["ground"]:
                ground(E, D, a["ground"], a["shield"])
        else:
            p = np.clip(p[par] + rng.normal(0, B.SD_P, N), 0.0, 1.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--gens", type=int, default=400)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--redraw", type=int, default=10)
    ap.add_argument("--sd-d", type=float, default=C.SD_D)
    ap.add_argument("--sd-e", type=float, default=C.SD_E)
    a = ap.parse_args()
    global REDRAW_G, SD_D, SD_E
    REDRAW_G = a.redraw
    SD_D = a.sd_d
    SD_E = a.sd_e
    pa = parse(a.arm)
    os.makedirs(a.outdir, exist_ok=True)
    t0 = time.time()
    src = open(os.path.abspath(__file__), "rb").read()
    cfg = dict(exp="E1p", arm=a.arm, tags=a.tags.split(","), gens=a.gens, code_crc32=zlib.crc32(src),
               consts=dict(SD_E=SD_E, SD_D=SD_D, Z=C.Z, F=B.F, EVOLVED=int(pa["evo"]), K=pa["k"],
                           REDRAW=int(pa["redraw"]), REDRAW_G=REDRAW_G, FRAME=int(pa["frame"]), MODE=pa["mode"] or "none",
                           GROUND=pa["ground"] or "none", SHIELD=int(pa["shield"])))
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    with open(os.path.join(a.outdir, "log.csv"), "w", newline="") as lf, open(os.path.join(a.outdir, "transfer.csv"), "w", newline="") as tf:
        lw, tw = csv.writer(lf), csv.writer(tf)
        lw.writerow(["tag", "gen", "R", "R5", "O", "lt", "sign_ok", "rule_share", "dec_rule", "so0", "sor"])
        tw.writerow(["tag", "gen", "TR", "TR5", "TO", "TC"])
        for tag in a.tags.split(","):
            run(a.arm, tag, a.gens, lw, tw)
            lf.flush(); tf.flush()
    cfg["minutes"] = round((time.time() - t0) / 60, 3)
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    print(json.dumps(dict(arm=a.arm, minutes=cfg["minutes"])))


if __name__ == "__main__":
    main()
