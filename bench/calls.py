"""E4: what the calls cost in time and how they failed, from the call log (takes/log.jsonl).
No API calls.

    BENCH_OUT=results/raw/<RUN_TAG> python bench/calls.py
"""
from __future__ import annotations

import re

import numpy as np

import takes as T
from harness import save


def kind(r: dict) -> str:
    e = str(r.get("error"))
    if r.get("file") and e in ("None", ""):
        return "ok"
    if "Connection reset" in e:
        return "connection reset"
    if re.search(r"(?i)recitation", e):
        return "recitation block"
    if "prohibited_content" in e:
        return "prohibited content"
    if "400" in e:
        return "400 other"
    return "other"


for model in ("lyria-4",):
    rows = [r for r in T.log() if r.get("model") == model]
    ok = [float(r["seconds"]) for r in rows if kind(r) == "ok"]
    edits = [float(r["seconds"]) for r in rows if kind(r) == "ok" and r.get("prev")]
    fresh = [float(r["seconds"]) for r in rows if kind(r) == "ok" and not r.get("prev")]
    counts = {}
    for r in rows:
        counts[kind(r)] = counts.get(kind(r), 0) + 1
    q = lambda v: [round(float(np.percentile(v, p)), 1) for p in (0, 50, 100)] if v else None  # noqa: E731
    save(f"calls_{model}", {"model": model, "calls": len(rows), "counts": counts,
                            "seconds_min_med_max": q(ok), "edit_seconds_min_med_max": q(edits),
                            "fresh_seconds_min_med_max": q(fresh), "n_edits": len(edits), "n_fresh": len(fresh),
                            "errors": [str(r.get("error"))[:300] for r in rows if kind(r) != "ok"]},
         run={"workload": "calls", "model": model})  # fmt: skip
