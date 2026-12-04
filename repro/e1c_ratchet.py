"""E1c: the paper 6 ratchet (e1b_ratchet.py, frozen in batch 2) with an EVOLVED message code (queue item 2;
designs/b25_evolved_code.md). Everything except the code is imported unchanged from e1b_ratchet.py: the world (rule w,
item maps), life (Bayesian rule learning + item memos), selection (best of 3 by training reward), the trust gene lt, the
transfer test on fresh maps (memo part zeroed: item indices exist on the training map only) and the ceiling.

Evolved code (arms "e<k>"): each agent carries an ENCODER E (k x Z) and a DECODER D (Z x k), Z = F + M = 80.
  sender:   z = [w_hat (F); memo m (M)] with m_i = ms_i / (mc_i + KAPPA) (0 for unvisited items); bits = sign(E z) in {-1,+1}^k
  receiver: u = D bits; the prior mean of the rule is u[:F] (precision exp(lt) on every feature) and the memo prior of item
            i is u[F+i] (entered as ki = C_MSG * u, kc = C_MSG, like the fixed code's memo entries)
  The child decodes with ITS OWN decoder the bits its tournament parent ENCODED with the parent's encoder (sender and
  receiver genes co-evolve within lineages). Founders: E ~ N(0, 1), D = 0 (no culture at generation 0).
  Mutation per birth: E += N(0, SD_E), D += N(0, SD_D).
Shuffled-message arms "e<k>s" (batch 30): as "e<k>", but each child decodes the bits of a RANDOM adult (drawn from a
separate stream, seed + 4242) instead of its tournament parent: bit statistics and decoder evolution are kept,
lineage-matched content is removed. Default arms are byte-identical to batch 25.
World families (batch 36, --world): "base" (default; e1b exactly, F 16 rule features) | "F32" (the rule has 32
features: e1b.F is set to 32 before the run, so the rule is harder to learn and to transmit; the fixed code's rule
bit-planes scale to F*Q = 128 bits). Nothing else changes.
Fixed-code arms "k<k>" call e1b's encode unchanged (paper 6's code, p evolvable), so evolved and fixed arms share
worlds, maps, seeds and the transfer test.
Extra log columns (evolved arms): rule_share = mean over agents of ||E[:, :F]||^2 / ||E||^2 * (scale-corrected: inputs
standardised, see below); dec_rule = mean |D[:F]| / mean |D[F:]|; sign_ok of the decoded rule as e1b.
  python e1c_ratchet.py --arm e16 --tags _x0,_x1 --gens 300 --outdir DIR"""
import argparse
import csv
import json
import math
import os
import time
import zlib

import numpy as np

import e1b_ratchet as B

F, M, N, KAPPA, C_MSG = B.F, B.M, B.N, B.KAPPA, B.C_MSG
Z = F + M
SD_E, SD_D = 0.05, 0.02


def z_of(wh, ms, mc):
    memo = np.where(mc > 0, ms / (mc + KAPPA), 0.0)
    return np.concatenate([wh, memo], 1)  # (n, Z)


def evo_encode(Ep, z):
    """Ep (n, k, Z) encoders of the senders; z (n, Z). Returns bits (n, k) in {-1, +1}."""
    return np.where(np.einsum("nkz,nz->nk", Ep, z) >= 0, 1.0, -1.0)


def evo_decode(D, bits):
    """D (n, Z, k) decoders of the receivers; bits (n, k). Returns an e1b message dict."""
    u = np.einsum("nzk,nk->nz", D, bits)
    n = bits.shape[0]
    msg = B.empty_msg(n)
    msg["mr"][:] = u[:, :F]
    msg["mm"][:] = 1.0
    msg["ki"][:] = C_MSG * u[:, F:]
    msg["kc"][:] = C_MSG
    return msg


def run(arm, tag, G, lw, tw):
    evo = arm.startswith("e")
    shuf = evo and arm.endswith("s")
    k = int(arm[1:].rstrip("s"))
    seed = zlib.crc32(f"e1b|{tag}".encode()) % (2 ** 31)  # same world as e1b for the same tag
    rng = np.random.default_rng(seed)
    w = B.new_world(rng)
    X, v = B.new_map(rng, w)
    trng = np.random.default_rng(seed + 777)
    tmaps = [B.new_map(trng, w) for _ in range(B.R_T)]
    TC = B.ceiling(seed, tmaps, w)
    srng = np.random.default_rng(seed + 4242)  # shuffled-message stream (batch 30); unused otherwise
    grng = np.random.default_rng(seed + 9090)  # gene stream (evolved code), separate from the life stream
    lt = np.full(N, B.LT0)
    p = np.full(N, B.P0)
    if evo:
        E = grng.normal(0, 1, (N, k, Z)); D = np.zeros((N, Z, k))
    msg = B.empty_msg(N)
    for g in range(G):
        R, R5, O, wh, ms, mc = B.live(rng, X, v, msg, lt)
        cand = rng.integers(0, N, size=(N, 3))
        par = cand[np.arange(N), R[cand].argmax(1)]
        if evo:
            z = z_of(wh, ms, mc)
            bits = evo_encode(E, z)  # every agent encodes; children receive their parent's bits
            Dn = D[par] + grng.normal(0, SD_D, D.shape)
            src = srng.integers(0, N, N) if shuf else par
            out = evo_decode(Dn, bits[src])  # child decodes with its own (mutated, inherited) decoder
            sent = evo_decode(D, bits)  # for the transfer test: each agent's own bits through its own decoder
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
        lw.writerow([tag, g, round(R.mean(), 5), round(R5.mean(), 5), round(O.mean(), 5), round(lt.mean(), 5),
                     round(so, 5), round(rule_share, 5), round(dec_rule, 5)])
        if g % B.TEVAL == 0 or g == G - 1:
            tm = dict(sent, ki=np.zeros((N, M)), kc=np.zeros((N, M)))
            tr = np.mean([[a.mean(), b5.mean(), o.mean()] for (a, b5, o, *_) in
                          (B.tlive(seed, j, Xt, vt, tm, lt) for j, (Xt, vt) in enumerate(tmaps))], 0)
            tw.writerow([tag, g, *(round(float(x), 5) for x in tr), round(TC, 5)])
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
    ap.add_argument("--gens", type=int, default=300)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--world", default="base", choices=("base", "F32"))
    a = ap.parse_args()
    if a.world == "F32":  # batch 36: second world family (set before anything reads F)
        global F, Z
        B.F = 32
        F, Z = B.F, B.F + B.M
    os.makedirs(a.outdir, exist_ok=True)
    t0 = time.time()
    src = open(os.path.abspath(__file__), "rb").read()
    cfg = dict(exp="E1c", arm=a.arm, tags=a.tags.split(","), gens=a.gens, code_crc32=zlib.crc32(src),
               consts=dict(SD_E=SD_E, SD_D=SD_D, Z=Z, F=F, WORLD=a.world, EVOLVED=int(a.arm.startswith("e")), K=int(a.arm[1:].rstrip("s")),
                         SHUFFLE=int(a.arm.startswith("e") and a.arm.endswith("s"))))
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    with open(os.path.join(a.outdir, "log.csv"), "w", newline="") as lf, open(os.path.join(a.outdir, "transfer.csv"), "w", newline="") as tf:
        lw, tw = csv.writer(lf), csv.writer(tf)
        lw.writerow(["tag", "gen", "R", "R5", "O", "lt", "sign_ok", "rule_share", "dec_rule"])
        tw.writerow(["tag", "gen", "TR", "TR5", "TO", "TC"])
        for tag in a.tags.split(","):
            run(a.arm, tag, a.gens, lw, tw)
            lf.flush(); tf.flush()
    cfg["minutes"] = round((time.time() - t0) / 60, 3)
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    print(json.dumps(dict(arm=a.arm, minutes=cfg["minutes"])))


if __name__ == "__main__":
    main()
