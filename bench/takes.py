"""Shared helpers for the analysis workloads: read the call log, decode takes, parse the edit map
(chunk_mask) Lyria writes into each take's sheet (takes/NAME.md), and compare two takes window by
window.

Two difference measures per 0.5 s window, x = parent, y = child at the aligned time:
  rel  = rms(x - y) / rms(x)                       pre-registered in docs/plan.md (H1-H3 rules)
  sym  = rms(x - y) / sqrt((rms(x)^2 + rms(y)^2)/2) bounded, no blow-up on a near-silent parent
  fit  = rms(y - g*x) / rms(y), g one least-squares gain per map span: what is left once a level
         change over the whole span is taken out
Two unrelated signals of equal loudness give sym about 1.41 (sqrt 2). Windows where both sides are
quieter than SILENT (rms, full scale 1.0) are dropped from both measures.
"""
from __future__ import annotations

import functools
import json
import os
import re
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKES = os.path.join(ROOT, "takes")
SR = 48000
WIN = SR // 2
SILENT = 1e-3


@functools.lru_cache(maxsize=None)
def log() -> tuple:
    with open(os.path.join(TAKES, "log.jsonl")) as f:
        return tuple(json.loads(line) for line in f)


def by_id() -> dict:
    return {r["id"]: r["name"] for r in log() if r.get("id")}


def record(name: str) -> dict:
    """The last successful log record of a take."""
    ok = [r for r in log() if r["name"] == name and r.get("file") and r.get("error") in (None, "None")]
    return ok[-1]


def parent(name: str) -> str | None:
    prev = record(name).get("prev")
    if not prev:
        return None
    return by_id().get(prev, prev)  # local edits name the parent take directly


@functools.lru_cache(maxsize=64)
def load(name: str) -> np.ndarray:
    return decode(os.path.join(TAKES, f"{name}.mp3"))


def decode(path: str) -> np.ndarray:
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout  # fmt: skip
    return np.frombuffer(b, np.float32)


def _sec(s: str) -> float:
    m, x = s.split(":")
    return int(m) * 60 + float(x)


def mask(name: str) -> list[dict]:
    """chunk_mask spans: kind, start, end (child time) and src_start (parent time) for COPY spans
    that Lyria moved, as in COPY [0:12.0-3:11.4](<=src[0:00.0-2:59.4])."""
    text = open(os.path.join(TAKES, f"{name}.md")).read()
    m = re.search(r"chunk_mask: (.*)", text)
    if not m:
        return []
    out = []
    for kind, a, b, sa in re.findall(r"(\w+) \[([\d:.]+)-([\d:.]+)\](?:\(<=src\[([\d:.]+)-[\d:.]+\]\))?", m.group(1)):
        s, e = _sec(a), _sec(b)
        out.append({"kind": kind, "start": s, "end": e, "src_start": _sec(sa) if sa else s})
    return out


def sheet(name: str) -> str:
    return open(os.path.join(TAKES, f"{name}.md")).read()


def _rms(v: np.ndarray) -> float:
    return float(np.sqrt(np.mean(v.astype(np.float64) ** 2)))


def windows(a: np.ndarray, b: np.ndarray, spans: list[dict] | None) -> list[dict]:
    """Per-window rel and sym of child b against parent a. With a map, each span is aligned on its
    own (src_start for moved COPY spans); without one, the songs are compared at the same times."""
    if not spans:
        spans = [{"kind": "NONE", "start": 0.0, "end": min(len(a), len(b)) / SR, "src_start": 0.0}]
    out = []
    for sp in spans:
        i0 = int(np.ceil(sp["start"] * 2))
        i1 = int(np.floor(sp["end"] * 2))
        shift = int(round((sp["src_start"] - sp["start"]) * SR))
        lo, hi = max(i0 * WIN, -shift, 0), min(i1 * WIN, len(b), len(a) - shift)
        xs, ys = a[lo + shift:hi + shift].astype(np.float64), b[lo:hi].astype(np.float64)
        g = float(np.dot(xs, ys) / np.dot(xs, xs)) if hi > lo and np.dot(xs, xs) > 0 else 1.0
        for i in range(i0, i1):
            cb, ca = i * WIN, i * WIN + shift
            if ca < 0 or ca + WIN > len(a) or cb + WIN > len(b):
                continue
            x, y = a[ca:ca + WIN], b[cb:cb + WIN]
            rx, ry = _rms(x), _rms(y)
            if rx < SILENT and ry < SILENT:
                continue
            d = _rms(x - y)
            out.append({"t": i / 2, "kind": sp["kind"], "rel": d / max(rx, SILENT),
                        "sym": d / np.sqrt((rx ** 2 + ry ** 2) / 2),
                        "fit": _rms(y - g * x) / max(ry, SILENT), "gain": g})  # fmt: skip
    return out


def med(ws: list[dict], key: str, pred=lambda w: True) -> float | None:
    v = [w[key] for w in ws if pred(w)]
    return round(float(np.median(v)), 4) if v else None
