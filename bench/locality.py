"""E5, E6, E7: how far an edited take is from its parent, window by window, against the edit map
Lyria returned, and the MP3 re-encode floor. No API calls: reads takes/ (audio, sheets, call log)
and writes one raw JSON per parent -> child pair.

    BENCH_OUT=results/raw/<RUN_TAG> python bench/locality.py
"""
from __future__ import annotations

import os
import re
import subprocess
import tempfile

import numpy as np

import takes as T
from harness import failed, save

# (group, parent, child). E5: every Lyria 4 edit made for the album (from the call log, below).
# E6, E7: round 2 controls.
PAIRS = [
    # Round 2 (lyria-4, bench/round2_e6_e7.sh). E6: layer only on a fresh parent; lines only on an
    # edited parent. E7: the album model's own no-op. Kept out of E5 (x- takes are controls).
    ("E6-layer", "xm5", "x-layer-xm5"), ("E6-lines", "al6-bridge", "x-lines-al6"),
    ("E7-noop", "xm5", "x-noop-xm5"),
]


# The floor is measured on xm5, the fresh lyria-4 take the E7 no-op was asked to return unchanged.
FLOOR = "xm5"


def album_pairs():
    out = []
    for r in T.log():
        if r.get("model") != "lyria-4" or not r.get("prev") or not r.get("file") or r["name"].startswith("x-"):
            continue
        p = T.parent(r["name"])
        if p and os.path.exists(os.path.join(T.TAKES, f"{p}.mp3")):
            out.append(("E5-album", p, r["name"]))
    return out


def placement(prompt: str) -> str:
    """How the user's request places the change, checked in this order: by seconds (a time range
    or a point such as "after 0:12"; a target length is not a place), by quoting the lines to
    replace, by a word wherever it is sung, by naming sections, or nowhere."""
    # A time counts only as a place: a range (1:15 to 1:25) or a point (from, after, before, at 0:12).
    # A target length ("about 3:40 in total", "may run to about 3:20") places nothing.
    if re.search(r"\d:\d\d\s*(?:to|-)\s*\d:\d\d|(?i:\b(?:from|after|before|at)\s+(?:about\s+)?)\d:\d\d", prompt):
        return "seconds"
    if re.search(r"(?i)replace\s+[\"“']", prompt):
        return "lines"
    if re.search(r"(?i)\b(lines? (that|with|containing)|every line)\b", prompt):
        return "word"
    if re.search(r"(?i)\b(verse|chorus|bridge|intro|outro|pre-chorus|ending|break|opening)s?\b", prompt):
        return "sections"
    return "unplaced"


def mp3_floor(name: str) -> dict:
    """The difference an MP3 re-encode alone makes (same bitrate as the takes), as a floor."""
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "re.mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(T.TAKES, f"{name}.mp3"),
                        "-c:a", "libmp3lame", "-b:a", "192k", out], check=True)  # fmt: skip
        b = T.decode(out)
    a = T.load(name)
    # Re-encoding adds encoder delay; find it by cross-correlation on the first 10 s.
    seg = slice(10 * T.SR, 13 * T.SR)
    best = max(range(0, 4000), key=lambda k: float(np.dot(a[seg], b[seg.start + k:seg.stop + k])))
    ws = T.windows(a, b[best:], None)
    return {"group": "floor", "parent": name, "child": f"{name} re-encoded", "has_map": False,
            "lag_samples": best, "spans": [], "whole_rel": T.med(ws, "rel"), "whole_sym": T.med(ws, "sym"),
            "first20_rel": T.med(ws, "rel", lambda w: w["t"] < 20), "first20_sym": T.med(ws, "sym", lambda w: w["t"] < 20),
            "windows": [[w["t"], round(w["rel"], 4), round(w["sym"], 4), w["kind"]] for w in ws]}  # fmt: skip


def compare(group: str, par: str, child: str) -> dict:
    a, b = T.load(par), T.load(child)
    mk = T.mask(child)
    ws = T.windows(a, b, mk)
    spans = []
    for sp in mk:
        inside = lambda w, sp=sp: w["kind"] == sp["kind"] and sp["start"] <= w["t"] < sp["end"]  # noqa: E731
        spans.append({**sp, "n": sum(1 for w in ws if inside(w)),
                      "rel": T.med(ws, "rel", inside), "sym": T.med(ws, "sym", inside)})  # fmt: skip
    rec = T.record(child)
    return {"group": group, "parent": par, "child": child, "has_map": bool(mk),
            "placement": placement(rec.get("prompt", "")), "model": rec.get("model"),
            "parent_s": round(len(a) / T.SR, 1), "child_s": round(len(b) / T.SR, 1), "spans": spans,
            "copy_rel": T.med(ws, "rel", lambda w: w["kind"] == "COPY"),
            "copy_sym": T.med(ws, "sym", lambda w: w["kind"] == "COPY"),
            "copy_fit": T.med(ws, "fit", lambda w: w["kind"] == "COPY"),
            "copy_gain": T.med(ws, "gain", lambda w: w["kind"] == "COPY"),
            "changed_rel": T.med(ws, "rel", lambda w: w["kind"] in ("EDIT", "GENERATE")),
            "changed_sym": T.med(ws, "sym", lambda w: w["kind"] in ("EDIT", "GENERATE")),
            "whole_rel": T.med(ws, "rel"), "whole_sym": T.med(ws, "sym"), "whole_fit": T.med(ws, "fit"),
            "first20_rel": T.med(ws, "rel", lambda w: w["t"] < 20),
            "first20_sym": T.med(ws, "sym", lambda w: w["t"] < 20),
            "windows": [[w["t"], round(w["rel"], 4), round(w["sym"], 4), w["kind"]] for w in ws]}  # fmt: skip


if __name__ == "__main__":
    try:
        save(f"floor_{FLOOR}", mp3_floor(FLOOR), run={"workload": "locality", "kind": "floor"})
    except Exception as e:  # noqa: BLE001
        failed(f"floor_{FLOOR}", e, run={"workload": "locality", "kind": "floor"})
    for group, par, child in PAIRS + album_pairs():
        name = f"pair_{group}_{par}__{child}"
        run = {"workload": "locality", "group": group, "parent": par, "child": child}
        try:
            save(name, compare(group, par, child), run=run)
        except Exception as e:  # noqa: BLE001  (a missing or broken take is a result too)
            failed(name, e, run=run)
