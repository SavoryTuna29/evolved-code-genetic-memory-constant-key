"""E1g (batch 41): e1f_ratchet.py (frozen in batch 39) + two decoder-architecture flags, legal only with F:
  P  per-feature precision: each agent carries a gene vector q (Z = F + M), founders 0, mutation SD_Q per birth from a
     separate stream (seed + 7070). The received rule prior on feature f gets precision exp(lt + q_f) instead of
     exp(lt) on every feature; memo entry i gets weight C_MSG * exp(q_{F+i}) instead of C_MSG. So a decoder can trust
     informative features and ignore noisy ones. Logged per generation in qlog.csv: q_sd = mean over agents of the SD
     of q over the F rule features; q_mean; q_sd_memo.
  L  trust floor: the trust gene is used as max(lt, 0) (stored unclamped), so the received prior is never weaker
     than the no-culture default (precision LAM0 = 1).
  Without P and L a run is byte-identical to e1f_ratchet.py (checked before freezing). Original e1f notes follow.
E1f (batch 39): genetic memory BLOCKED BY DESIGN. A copy of e1d_ratchet.py (batch 37, frozen) plus flag F:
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
import math
import os
import re
import time
import zlib

import numpy as np

import e1b_ratchet as B
import e1c_ratchet as C

REDRAW_G = 10
SD_Q = 0.05


def parse(arm):
    m = re.fullmatch(r"([ek])(\d+)(R?)(F?)(P?)(L?)([cws]?)", arm)
    if not m or (m.group(4) and m.group(1) != "e") or ((m.group(5) or m.group(6)) and not m.group(4)):
        raise SystemExit(f"bad arm {arm}")
    return dict(evo=m.group(1) == "e", k=int(m.group(2)), redraw=m.group(3) == "R", frame=m.group(4) == "F",
                prec=m.group(5) == "P", floor=m.group(6) == "L", mode=m.group(7))


def decode_q(msg, lt_eff):
    """As e1b.decode, but lt_eff may be (n, F): per-feature log precision of the received rule prior."""
    lam = np.exp(lt_eff) if lt_eff.ndim == 2 else np.exp(lt_eff)[:, None]
    prec = np.where(msg["mm"] > 0, lam, B.LAM0)
    return prec, prec * msg["mr"], msg["ki"].copy(), msg["kc"].copy()


def live_q(rng, X, v, msg, lt_eff):
    """e1b.live with decode_q (identical random draws)."""
    F, M, S, L = B.F, B.M, B.S, B.L
    n = lt_eff.shape[0]
    prec, b, ms, mc = decode_q(msg, lt_eff)
    P = np.zeros((n, F, F))
    P[:, np.arange(F), np.arange(F)] = prec
    s2 = B.SIG_OBS ** 2 + B.SIG_EPS ** 2
    R = np.zeros(n); R5 = np.zeros(n); O = np.zeros(n)
    ar = np.arange(n)
    for t in range(L):
        wh = np.linalg.solve(P, b[:, :, None])[:, :, 0]
        off = rng.integers(0, M, size=(n, S))
        val = (X[off] @ wh[:, :, None])[:, :, 0] / math.sqrt(F) + np.take_along_axis(ms / (mc + B.KAPPA), off, 1)
        ch = val.argmax(1)
        ex = rng.random(n) < B.EXPL
        ch = np.where(ex, rng.integers(0, S, n), ch)
        it = off[ar, ch]
        r = v[it] + rng.normal(0, B.SIG_OBS, n)
        O += v[off].max(1)
        R += r
        if t < 5:
            R5 += r
        x = X[it] / math.sqrt(F)
        P += x[:, :, None] * x[:, None, :] / s2
        b += x * r[:, None] / s2
        res = r - (x * wh).sum(1)
        ms[ar, it] += res
        mc[ar, it] += 1.0
    wh = np.linalg.solve(P, b[:, :, None])[:, :, 0]
    return R / L, R5 / 5, O / L, wh, ms, mc


def run(arm, tag, G, lw, tw, qw=None):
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
    qrng = np.random.default_rng(seed + 7070)
    arch = a["prec"] or a["floor"]
    q = np.zeros((N, Z))
    lt = np.full(N, B.LT0)
    p = np.full(N, B.P0)
    if evo:
        E = grng.normal(0, 1, (N, k, Z)); D = np.zeros((N, Z, k))
    msg = B.empty_msg(N)
    for g in range(G):
        if a["redraw"] and g > 0 and g % REDRAW_G == 0:  # new world epoch (separate stream; other streams unchanged)
            w = B.new_world(wrng)
            X, v = B.new_map(wrng, w)
            tmaps = [B.new_map(wrng, w) for _ in range(B.R_T)]
            TC = B.ceiling(seed, tmaps, w)
        lt_use = np.maximum(lt, 0.0) if a["floor"] else lt
        lt_eff = lt_use[:, None] + q[:, :F] if a["prec"] else lt_use
        if arch:
            R, R5, O, wh, ms, mc = live_q(rng, X, v, msg, lt_eff)
        else:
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
            Dn = D[par] + grng.normal(0, C.SD_D, D.shape)
            if a["frame"]:
                if a["mode"] == "c":
                    rx = np.ones((N, k))
                elif a["mode"]:
                    raise SystemExit("F supports only the c mode")
                else:
                    rx = bits
                u = np.einsum("nzk,nk->nz", Dn, rx) * sfr  # decode, then undo the shared frame
                out = B.empty_msg(N)
                if a["prec"]:  # the children's own precision genes weight their memo prior
                    qn = q[par] + qrng.normal(0, SD_Q, q.shape)
                    wq = C.C_MSG * np.exp(qn[:, F:])
                else:
                    wq = C.C_MSG
                out["mr"][:] = u[:, :F]; out["mm"][:] = 1.0; out["ki"][:] = wq * u[:, F:]; out["kc"][:] = wq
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
            En = E[par] + grng.normal(0, C.SD_E, E.shape)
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
        lw.writerow([tag, g, round(R.mean(), 5), round(R5.mean(), 5), round(O.mean(), 5), round(lt.mean(), 5),
                     round(so, 5), round(rule_share, 5), round(dec_rule, 5)])
        if g % B.TEVAL == 0 or g == G - 1:
            tm = dict(sent, ki=np.zeros((N, B.M)), kc=np.zeros((N, B.M)))
            if arch:
                tr = np.mean([[x.mean(), b5.mean(), o.mean()] for (x, b5, o, *_) in
                              (live_q(np.random.default_rng([seed, 777, j]), Xt, vt, tm, lt_eff) for j, (Xt, vt) in enumerate(tmaps))], 0)
            else:
                tr = np.mean([[x.mean(), b5.mean(), o.mean()] for (x, b5, o, *_) in
                              (B.tlive(seed, j, Xt, vt, tm, lt) for j, (Xt, vt) in enumerate(tmaps))], 0)
            tw.writerow([tag, g, *(round(float(x), 5) for x in tr), round(TC, 5)])
        if a["prec"]:
            qw.writerow([tag, g, round(float(q[:, :F].std(1).mean()), 5), round(float(q[:, :F].mean()), 5),
                         round(float(q[:, F:].std(1).mean()), 5)])
            q = qn
        msg = out
        lt = lt[par] + rng.normal(0, B.SD_LT, N)
        if evo:
            E, D = En, Dn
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
    a = ap.parse_args()
    global REDRAW_G
    REDRAW_G = a.redraw
    pa = parse(a.arm)
    os.makedirs(a.outdir, exist_ok=True)
    t0 = time.time()
    src = open(os.path.abspath(__file__), "rb").read()
    cfg = dict(exp="E1g", arm=a.arm, tags=a.tags.split(","), gens=a.gens, code_crc32=zlib.crc32(src),
               consts=dict(SD_E=C.SD_E, SD_D=C.SD_D, Z=C.Z, F=B.F, EVOLVED=int(pa["evo"]), K=pa["k"],
                           REDRAW=int(pa["redraw"]), REDRAW_G=REDRAW_G, FRAME=int(pa["frame"]), PREC=int(pa["prec"]), FLOOR=int(pa["floor"]), SD_Q=SD_Q, MODE=pa["mode"] or "none"))
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    with open(os.path.join(a.outdir, "log.csv"), "w", newline="") as lf, open(os.path.join(a.outdir, "transfer.csv"), "w", newline="") as tf:
        lw, tw = csv.writer(lf), csv.writer(tf)
        lw.writerow(["tag", "gen", "R", "R5", "O", "lt", "sign_ok", "rule_share", "dec_rule"])
        tw.writerow(["tag", "gen", "TR", "TR5", "TO", "TC"])
        qf = open(os.path.join(a.outdir, "qlog.csv"), "w", newline="") if pa["prec"] else None
        qw = csv.writer(qf) if qf else None
        if qw:
            qw.writerow(["tag", "gen", "q_sd", "q_mean", "q_sd_memo"])
        for tag in a.tags.split(","):
            run(a.arm, tag, a.gens, lw, tw, qw)
            lf.flush(); tf.flush()
            if qf:
                qf.flush()
        if qf:
            qf.close()
    cfg["minutes"] = round((time.time() - t0) / 60, 3)
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    print(json.dumps(dict(arm=a.arm, minutes=cfg["minutes"])))


if __name__ == "__main__":
    main()
