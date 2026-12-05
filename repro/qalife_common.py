"""Q-ALIFE shared scorer helpers (frozen with batches 53-56). Reads finished runs (config.json has "minutes"), per-tag
window means by GENERATION NUMBER, and the paired bootstrap (B 10000, seed 12345, one index matrix per batch)."""
import csv
import json
import os

import numpy as np


def read(root, stem, tags, windows, cols):
    """{window: {tag: {col: mean over generations lo..hi}}} for runs <root>/<stem>_0..2, or None if any is unfinished.
    windows = {"late": (lo, hi), ...} inclusive generation numbers."""
    L = {}
    for b in range(3):
        d = os.path.join(root, f"{stem}_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for r in csv.DictReader(open(os.path.join(d, "log.csv"))):
            L.setdefault(r["tag"], []).append(r)
    out = {}
    for w, (lo, hi) in windows.items():
        out[w] = {}
        for t in tags:
            rs = [x for x in L[t] if lo <= int(x["gen"]) <= hi]
            out[w][t] = {c: float(np.nanmean([float(x[c]) for x in rs if x[c] not in ("", "nan")] or [np.nan])) for c in cols}
    return out


def boot(n):
    return np.random.default_rng(12345).integers(0, n, (10000, n))


def st(d, idx):
    bs = d[idx].mean(1)
    return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                pos=int((d > 0).sum()), p_le0=float((bs <= 0).mean()))


def hv(x):
    return "HIT" if x else "miss"
