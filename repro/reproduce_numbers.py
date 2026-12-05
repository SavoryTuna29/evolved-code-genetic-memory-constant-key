"""Paper 13: re-derive every number quoted in paper.md from the shipped run outputs (numpy only; no simulator is run).
    python reproduce_numbers.py      # prints each number with its label and writes numbers.json
Label prefixes:
  C.  hash checks (raw, LF-normalised or CRLF bytes; C.sha.*.match records which) and run counts. e1c_ratchet_b25.py
      is the simulator of batches 25 and 29 (registered there as e1c_ratchet.py); e1c_ratchet.py is batch 30's, which
      adds the shuffled arms and leaves every other arm byte-identical.
  G.  batch 25 pilot gate (b25_score.py --stage gate)
  E.  batch 25 main (b25_score.py --stage main); E.mancheck
  N.  batch 29 (b29_score.py); N.mancheck
  S.  batch 30 (b30_score.py); S.mancheck
  X.  exploratory (analysis/p13_extra.py)
  Y.  post hoc trust gene and sign accuracy readouts (analysis/p13_v2.py)
  A.  batch 44, positive control: a seeded code under the frame (b44_score.py); A.mancheck. OUTCOME "invalid" by its gate
  D.  batch 47, batch 44 on fresh seeds with the gate window corrected (b47_score.py); D.mancheck. Note: D.*.SOK_early
      is generations 1-5 (the P-6 gate window), whereas A.*.SOK_early is generations 1-20
  R.  post hoc numbers added after the version 3 red-team pass (analysis/p13_v6.py; batch 48 runs)
  M.  batch 52, a grounded bit plus free bits under the frame (b52_score.py; version 5); M.mancheck
  O.  post hoc numbers for batch 52's substance (analysis/p13_v8.py; version 5); O.q_* post hoc arm changes between
      windows in batches 54 and 56 (analysis/p13_v9.py; version 6)
  F.  batch 53, the shielded decoder (b53_score.py; version 6)      H.  batch 54, 2000 generations from scratch at four loads
  I.  batch 55, a grounded bit at low load (b55_score.py)          J.  batch 56, 10000 generations from scratch (b56_score.py)
  Q.  post hoc numbers added after the version 4 red-team pass (analysis/p13_v7.py; batches 48 and 51)
  L.  batch 51, encoder and decoder mutation lowered together, unseeded (b51_score.py; version 4); L.mancheck
  B.  batch 48, decoder mutation-rate sweep under the frame, unseeded (b48_score.py; version 3); B.mancheck
  P.  post hoc numbers added after the version 2 red-team pass (analysis/p13_v5.py): SOK by generation window, and
      each batch's gate statistic over the other batch's window
  T.  post hoc contrasts added after red-team review 1b (analysis/p13_v3.py): batch 38 genes vs fixed culture
  K.  batch 36, second world family F32 (b36_score.py); K.mancheck
  V.  batch 37, controls: redrawn world, constant key, winner shuffle (b37_score_d1.py: the frozen b37_score.py with
      its one-character syntax fix, deviation D1 in prereg/b37_RESULTS.md); V.mancheck
  W.  batch 38, rate-of-change sweep (b38_score.py); W.mancheck
  Z.  batch 39, genetic memory blocked by a shared random frame (b39_score.py); Z.mancheck
  U.  batch 41, per-feature precision (P) and trust floor (L) under the frame (b41_score.py); U.mancheck
  Simulators: e1c_ratchet_b30.py is batch 30's (registered as e1c_ratchet.py); e1c_ratchet.py is batch 36's (adds
  --world; registered in batches 36-39); e1d/e1e/e1f/e1g/e1j/e1l/e1n/e1o_ratchet.py are batches 37/38/39/41/44+47/48/51/52's.
Interval values are {mean, ci: [2.5%, 97.5%], ...} (percentile bootstrap over seeds, B 10000, seed 12345)."""
import hashlib
import json
import os
import subprocess
import sys

H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, "..", "prereg")
_25, _29, _30 = "b25_evolved_code.sha256", "b29_narrow_code.sha256", "b30_shuffled_code.sha256"
_36, _37, _38, _39 = "b36_second_world.sha256", "b37_code_controls.sha256", "b38_rate_sweep.sha256", "b39_frame_block.sha256"
_41 = "b41_precision.sha256"
_44, _47 = "b44_seeded_code.sha256", "b47_seeded_code_rerun.sha256"
_48 = "b48_decoder_sd.sha256"
_51 = "b51_total_load.sha256"
_52 = "b52_grounded_bit.sha256"
_53, _54, _55, _56 = "b53_shielded_decoder.sha256", "b54_long_low_load.sha256", "b55_grounded_low_load.sha256", "b56_very_long.sha256"
REG = {"e1c_ratchet_b25.py": ((_25, "e1c_ratchet.py"), (_29, "e1c_ratchet.py")), "e1c_ratchet_b30.py": ((_30, "e1c_ratchet.py"),),
       "e1c_ratchet.py": ((_36, None), (_37, None), (_38, None), (_39, None), (_41, None), (_44, None), (_47, None), (_48, None), (_51, None), (_52, None)),
       "e1d_ratchet.py": ((_37, None), (_38, None), (_39, None), (_41, None)), "e1e_ratchet.py": ((_38, None), (_39, None)),
       "e1f_ratchet.py": ((_39, None), (_41, None), (_44, None), (_47, None), (_48, None), (_51, None), (_52, None)), "e1o_ratchet.py": ((_52, None),), "e1l_ratchet.py": ((_48, None), (_51, None)), "e1n_ratchet.py": ((_51, None),), "e1g_ratchet.py": ((_41, None),), "e1j_ratchet.py": ((_44, None), (_47, None)),
       "e1b_ratchet.py": ((_25, None), (_29, None), (_30, None), (_36, None), (_37, None), (_38, None), (_39, None), (_41, None), (_44, None), (_47, None), (_48, None), (_51, None), (_52, None)),
       "mancheck.py": ((_25, None), (_29, None), (_30, None), (_36, None), (_37, None), (_38, None), (_39, None), (_41, None), (_44, None), (_47, None), (_48, None), (_51, None), (_52, None)),
       "b25_score.py": ((_25, None),), "../prereg/mancheck_b25.json": ((_25, None),), "runs/b25_queue_msi.json": ((_25, None),),
       "runs/b25pilot_queue_msi.json": ((_25, None),), "../prereg/b25_evolved_code.md": ((_25, None),),
       "b29_score.py": ((_29, None),), "../prereg/mancheck_b29.json": ((_29, None),), "runs/b29_queue_pit.json": ((_29, None),),
       "../prereg/b29_narrow_code.md": ((_29, None),),
       "b30_score.py": ((_30, None),), "../prereg/mancheck_b30.json": ((_30, None),), "runs/b30_queue_pit.json": ((_30, None),),
       "../prereg/b30_shuffled_code.md": ((_30, None),),
       "b36_score.py": ((_36, None),), "../prereg/mancheck_b36.json": ((_36, None),), "runs/b36_queue_msi.json": ((_36, None),),
       "../prereg/b36_second_world.md": ((_36, None),),
       "b37_score.py": ((_37, None),), "../prereg/mancheck_b37.json": ((_37, None),), "runs/b37_queue_msi.json": ((_37, None),),
       "../prereg/b37_code_controls.md": ((_37, None),),
       "b38_score.py": ((_38, None),), "../prereg/mancheck_b38.json": ((_38, None),), "runs/b38_queue_msi.json": ((_38, None),),
       "../prereg/b38_rate_sweep.md": ((_38, None),),
       "b39_score.py": ((_39, None),), "../prereg/mancheck_b39.json": ((_39, None),), "runs/b39_queue_msi.json": ((_39, None),),
       "../prereg/b39_frame_block.md": ((_39, None),),
       "b41_score.py": ((_41, None),), "../prereg/mancheck_b41.json": ((_41, None),), "runs/b41_queue_msi.json": ((_41, None),),
       "../prereg/b41_precision.md": ((_41, None),),
       "b44_score.py": ((_44, None),), "../prereg/mancheck_b44.json": ((_44, None),), "runs/b44_queue_msi.json": ((_44, None),),
       "../prereg/b44_seeded_code.md": ((_44, None),),
       "b47_score.py": ((_47, None),), "../prereg/mancheck_b47.json": ((_47, None),), "runs/b47_queue_msi.json": ((_47, None),),
       "../prereg/b47_seeded_code_rerun.md": ((_47, None),),
       "b48_score.py": ((_48, None),), "../prereg/mancheck_b48.json": ((_48, None),), "runs/b48_queue_msi.json": ((_48, None),),
       "../prereg/b48_decoder_sd.md": ((_48, None),),
       "b51_score.py": ((_51, None),), "../prereg/mancheck_b51.json": ((_51, None),), "runs/b51_queue_msi.json": ((_51, None),),
       "../prereg/b51_total_load.md": ((_51, None),),
       "b52_score.py": ((_52, None),), "../prereg/mancheck_b52.json": ((_52, None),), "runs/b52_queue_msi.json": ((_52, None),),
       "../prereg/b52_grounded_bit.md": ((_52, None),),
       "e1p_ratchet.py": ((_53, None), (_55, None)), "qalife_common.py": ((_53, None), (_54, None), (_55, None), (_56, None)),
       "b53_score.py": ((_53, None),), "../prereg/mancheck_b53.json": ((_53, None),), "runs/b53_queue_msi.json": ((_53, None),),
       "../prereg/b53_shielded_decoder.md": ((_53, None),),
       "b54_score.py": ((_54, None), (_56, None)), "../prereg/mancheck_b54.json": ((_54, None),), "runs/b54_queue_nucbox.json": ((_54, None),),
       "../prereg/b54_long_low_load.md": ((_54, None),),
       "b55_score.py": ((_55, None),), "../prereg/mancheck_b55.json": ((_55, None),), "runs/b55_queue_laptop.json": ((_55, None),),
       "../prereg/b55_grounded_low_load.md": ((_55, None),),
       "b56_score.py": ((_56, None),), "../prereg/mancheck_b56.json": ((_56, None),), "runs/b56_queue_msi.json": ((_56, None),),
       "../prereg/b56_very_long.md": ((_56, None),),
       "e1o_ratchet.py#53": ((_53, "e1o_ratchet.py"),), "e1n_ratchet.py#54": ((_54, "e1n_ratchet.py"),),
       "e1c_ratchet.py#53": ((_53, "e1c_ratchet.py"),), "e1b_ratchet.py#53": ((_53, "e1b_ratchet.py"),),
       "mancheck.py#53": ((_53, "mancheck.py"),)}
OUT = {}


def hash_match(path, reg_hash):
    raw = open(path, "rb").read()
    lf = raw.replace(b"\r\n", b"\n")
    for mode, b in (("raw", raw), ("lf", lf), ("crlf", lf.replace(b"\n", b"\r\n"))):
        if hashlib.sha256(b).hexdigest() == reg_hash:
            return mode
    return None


def registered(regfile, path, name=None):
    base = name or os.path.basename(path)
    if isinstance(regfile, tuple):  # (hash file, registered name): the batch 20 simulator, shipped as k3_sim_b20.py
        regfile, base = regfile
    for line in open(os.path.join(P, regfile), encoding="utf-8"):
        p = line.split()
        if len(p) == 2 and os.path.basename(p[1].lstrip("*")) == base:
            return p[0]
    raise SystemExit(f"{path} not in {regfile}")


def run(args, check=True, capture=False):
    return subprocess.run([sys.executable] + args, cwd=H, check=check, text=True,
                          stdout=subprocess.PIPE if capture else subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          env=dict(os.environ, PYTHONIOENCODING="utf-8"))


def mancheck(spec):
    r = run(["mancheck.py", spec, "--root", "runs/j2live"], check=False, capture=True)
    return dict(passed=r.returncode == 0, lines=[ln for ln in r.stdout.splitlines() if not ln.startswith("PASS field")])


def flat(prefix, d, depth=0):
    for k, v in d.items():
        key = f"{prefix}.{k}"
        if isinstance(v, dict) and not ({"mean", "ci"} <= set(v)) and depth < 3:
            flat(key, v, depth + 1)
        else:
            OUT[key] = v


def main():
    for key, regs in REG.items():
        path = key.split("#")[0]  # "file#NN": the same shipped file checked against another batch's hash list
        for reg, name in regs:
            mode = hash_match(os.path.join(H, path), registered(reg, path, name))
            OUT[f"C.sha.{os.path.basename(path)}.{reg.split('.')[0]}"] = dict(matches_registered=mode is not None, match=mode)
            if mode is None:
                raise SystemExit(f"{path} does not match its registered hash in {reg}")
    run(["b25_score.py", "--stage", "gate"])
    flat("G", json.load(open(os.path.join(H, "runs", "b25_gate.json"))))
    for key, spec, score, out in (("E", "mancheck_b25.json", ["b25_score.py", "--stage", "main"], "b25_score.json"),
                                  ("N", "mancheck_b29.json", ["b29_score.py"], "b29_score.json"),
                                  ("S", "mancheck_b30.json", ["b30_score.py"], "b30_score.json"),
                                  ("K", "mancheck_b36.json", ["b36_score.py"], "b36_score.json"),
                                  ("V", "mancheck_b37.json", ["b37_score_d1.py"], "b37_score.json"),
                                  ("W", "mancheck_b38.json", ["b38_score.py"], "b38_score.json"),
                                  ("Z", "mancheck_b39.json", ["b39_score.py"], "b39_score.json"),
                                  ("U", "mancheck_b41.json", ["b41_score.py"], "b41_score.json"),
                                  ("A", "mancheck_b44.json", ["b44_score.py"], "b44_score.json"),
                                  ("D", "mancheck_b47.json", ["b47_score.py"], "b47_score.json"),
                                  ("B", "mancheck_b48.json", ["b48_score.py"], "b48_score.json"),
                                  ("L", "mancheck_b51.json", ["b51_score.py"], "b51_score.json"),
                                  ("M", "mancheck_b52.json", ["b52_score.py"], "b52_score.json"),
                                  ("F", "mancheck_b53.json", ["b53_score.py"], "b53_score.json"),
                                  ("H", "mancheck_b54.json", ["b54_score.py"], "b54_score.json"),
                                  ("I", "mancheck_b55.json", ["b55_score.py"], "b55_score.json"),
                                  ("J", "mancheck_b56.json", ["b56_score.py"], "b56_score.json")):
        OUT[f"{key}.mancheck"] = mancheck(os.path.join("..", "prereg", spec))
        run(score)
        flat(key, json.load(open(os.path.join(H, "runs", out))))
    run(["analysis/p13_extra.py"])
    flat("X", json.load(open(os.path.join(H, "runs", "p13_extra.json"))))
    run(["analysis/p13_v2.py"])
    flat("Y", json.load(open(os.path.join(H, "runs", "p13_v2.json"))))
    run(["analysis/p13_v3.py"])
    flat("T", json.load(open(os.path.join(H, "runs", "p13_v3.json"))))
    run(["analysis/p13_v5.py"])
    flat("P", json.load(open(os.path.join(H, "runs", "p13_v5.json"))))
    run(["analysis/p13_v6.py"])
    flat("R", json.load(open(os.path.join(H, "runs", "p13_v6.json"))))
    run(["analysis/p13_v7.py"])
    flat("Q", json.load(open(os.path.join(H, "runs", "p13_v7.json"))))
    run(["analysis/p13_v8.py"])
    flat("O", json.load(open(os.path.join(H, "runs", "p13_v8.json"))))
    run(["analysis/p13_v9.py"])
    flat("O", json.load(open(os.path.join(H, "runs", "p13_v9.json"))))
    jd = os.path.join(H, "runs", "j2live")
    OUT["C.jobs"] = {b: sum(1 for d in os.listdir(jd) if f"_{b}_" in d) for b in ("b25p", "b25", "b29", "b30", "b36", "b37", "b38", "b39", "b41", "b44", "b47", "b48", "b51", "b52", "b53", "b54", "b55", "b56")}
    d1 = open(os.path.join(H, "b37_score.py"), encoding="utf-8").read(); d2 = open(os.path.join(H, "b37_score_d1.py"), encoding="utf-8").read()
    OUT["C.b37_d1_changed_lines"] = [i + 1 for i, (a, b) in enumerate(zip(d1.splitlines(), d2.splitlines())) if a != b]
    OUT["C.b37_d1_line_counts"] = [len(d1.splitlines()), len(d2.splitlines())]
    json.dump(OUT, open(os.path.join(H, "numbers.json"), "w"), indent=1, default=float)
    for k, v in OUT.items():
        print(k, json.dumps(v, default=float))


if __name__ == "__main__":
    main()
