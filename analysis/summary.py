"""Raw run JSON -> results/*.tsv -> the AUTO tables in docs/results.md. Nothing is typed by hand.

    python analysis/summary.py results/raw/<RUN_TAG> [results/raw/<RUN_TAG2> ...]

Each table is a function in TABLES that reads the raw files and returns (header, rows). The rows
carry a ``source`` column (run tag and file) so every number traces to a run. docs/results.md
holds each table between ``<!-- AUTO:<name> -->`` and ``<!-- /AUTO:<name> -->``; a rerun replaces
exactly that block and leaves the hand-written text around it.
"""
from __future__ import annotations

import csv
import glob
import json
import os
import re
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
DOC = os.path.join(ROOT, "docs", "results.md")


def runs(dirs):
    """Yield (run_tag, relative file, data) for every JSON file under the given run folders."""
    for d in dirs:
        tag = os.path.basename(os.path.normpath(d))
        for p in sorted(glob.glob(os.path.join(d, "**", "*.json"), recursive=True)):
            with open(p) as f:
                yield tag, os.path.relpath(p, d), json.load(f)


# ------------------------------------------------------------------------- tables (edit these)
def _rows(dirs, pred):
    for tag, rel, d in runs(dirs):
        if not d.get("failed") and pred(d):
            yield f"{tag}/{rel}", d


def noop_level(dirs):
    """The "untouched" bound: the whole-song median (rel) of the lyria-4 no-op edit (E7, xm5 asked
    to come back unchanged)."""
    v = [d["whole_rel"] for _, d in _rows(dirs, lambda d: d.get("group") == "E7-noop")]
    return max(v) if v else None


def album_case(d, level):
    """E5: a mapped edit is (a) if its COPY windows are at or under the no-op level in rel. A COPY span that only passes after one gain per span (fit) is reported
    apart as "kept, level-shifted", not as (a). An unmapped edit is (b) or (c) by its whole-song rel."""
    if d["has_map"]:
        if d.get("copy_rel") is None:
            return "map, no COPY span"
        if d["copy_rel"] <= level:
            return "a"
        return "kept, level-shifted" if d["copy_fit"] <= level else "map, COPY moved"
    return "c" if d["whole_rel"] > 1.0 else "b"


def edited_takes():
    """Names of takes that are themselves edits (their call carried a previous interaction id)."""
    out = set()
    with open(os.path.join(ROOT, "takes", "log.jsonl")) as f:
        for line in f:
            d = json.loads(line)
            if d.get("prev"):
                out.add(d["name"])
    return out


def layer_labels():
    """results/album_layer.tsv: hand label per child, read from the request text."""
    out = {}
    with open(os.path.join(RES, "album_layer.tsv")) as f:
        rows = [line for line in f if not line.startswith("#")]
    for r in list(csv.DictReader(rows, delimiter="\t")):
        out[r["child"]] = r["layer"]
    return out


def copy_share(d):
    """How much of the child the map kept: COPY windows over all windows inside map spans. Case (a)
    says the COPY windows stayed close, not that the map is small; this column shows the extent."""
    n = sum(sp.get("n", 0) for sp in d.get("spans", []))
    if not d.get("has_map") or not n:
        return ""
    return round(sum(sp.get("n", 0) for sp in d["spans"] if sp["kind"] == "COPY") / n, 2)


def named_ranges():
    """results/album_named.tsv: the seconds each unmapped, placed-by-seconds request asked to keep."""
    with open(os.path.join(RES, "album_named.tsv")) as f:
        rows = [line for line in f if not line.startswith("#")]
    return {r["child"]: r for r in csv.DictReader(rows, delimiter="\t")}


def floor(dirs):
    """The floor: an MP3 re-encode of a lyria-4 take at the takes' own bitrate, against the take."""
    header = ["parent", "child", "whole_rel", "whole_sym", "first20_rel", "source"]
    rows = [[d["parent"], d["child"], d["whole_rel"], d["whole_sym"], d["first20_rel"], src]
            for src, d in _rows(dirs, lambda d: d.get("group") == "floor")]  # fmt: skip
    return header, sorted(rows)


def album(dirs):
    """E5: every Lyria 4 edit on the album, same measures (sym is the bounded one)."""
    level = noop_level(dirs)
    edits, layers = edited_takes(), layer_labels()
    header = ["child", "parent", "parent_is_edit", "placement", "layer", "map", "copy_rel", "copy_fit",
              "copy_gain", "changed_sym", "whole_rel", "case", "copy_share", "source"]  # fmt: skip
    rows = []
    for src, d in _rows(dirs, lambda d: d.get("group") == "E5-album"):
        rows.append([d["child"], d["parent"], "yes" if d["parent"] in edits else "no", d["placement"],
                     layers.get(d["child"], "no"), "yes" if d["has_map"] else "no",
                     *[d[k] if d.get(k) is not None else "" for k in ("copy_rel", "copy_fit", "copy_gain", "changed_sym", "whole_rel")],
                     album_case(d, level), copy_share(d), src])  # fmt: skip
    return header, sorted(rows)


def album_2x2(dirs):
    """E5 by layer and by parent: every placed album request (lines, seconds or sections).
    Success = case (a): a map with COPY windows at or under the no-op level in rel."""
    _, rows = album(dirs)
    header = ["layer", "parent_is_edit", "placed", "mapped", "case_a", "children_not_a"]
    out = []
    for layer in ("yes", "no"):
        for pe in ("no", "yes"):
            g = [r for r in rows if r[3] != "unplaced" and r[4] == layer and r[2] == pe]
            out.append([layer, pe, len(g), sum(r[5] == "yes" for r in g), sum(r[11] == "a" for r in g),
                        " ".join(f"{r[0]} ({r[11]})" for r in g if r[11] != "a") or "none"])  # fmt: skip
    return header, out


def round2(dirs):
    """E6 and E7 (round 2, lyria-4 controls): the same measures and E5 case rule per take."""
    level = noop_level(dirs)
    edits, layers = edited_takes(), layer_labels()
    header = ["group", "parent", "child", "parent_is_edit", "placement", "layer", "map", "copy_rel",
              "changed_rel", "whole_rel", "first20_rel", "case", "copy_share", "source"]  # fmt: skip
    rows = []
    for src, d in _rows(dirs, lambda d: str(d.get("group", ""))[:2] in ("E6", "E7")):
        rows.append([d["group"], d["parent"], d["child"], "yes" if d["parent"] in edits else "no", d["placement"],
                     layers.get(d["child"], "no"), "yes" if d["has_map"] else "no",
                     *[d[k] if d.get(k) is not None else "" for k in ("copy_rel", "changed_rel", "whole_rel", "first20_rel")],
                     album_case(d, level) if d["group"] != "E7-noop" else "no-op", copy_share(d), src])  # fmt: skip
    return header, sorted(rows)


def album_bound(dirs):
    """E7: E5 scored against the lyria-4 no-op level (one no-op on xm5, whole-song rel)."""
    _, rows = album(dirs)
    level = noop_level(dirs)
    header = ["bound", "level", "case_a", "kept_level_shifted", "unmapped_at_or_under_level", "unmapped_over_level"]
    if level is None:
        return header, []
    mapped = [r for r in rows if r[5] == "yes" and r[6] != ""]
    un = [r for r in rows if r[5] == "no"]
    return header, [["lyria-4 no-op (E7)", level, sum(r[6] <= level for r in mapped),
                     sum(r[6] > level and r[7] <= level for r in mapped),
                     " ".join(f"{r[0]} ({r[10]})" for r in un if r[10] <= level) or "none",
                     sum(r[10] > level for r in un)]]  # fmt: skip


def outside_named(dirs):
    """Round E3 (E3-2): unmapped album requests that placed their change by seconds, scored only on
    the part they asked to keep (results/album_named.tsv) and on the part they asked to change.
    Unmapped takes are compared at the same times, so drift in timing raises later windows too."""
    named = named_ranges()
    header = ["child", "parent", "keep", "keep_windows", "keep_rel", "asked_rel", "whole_rel", "source"]
    rows = []
    for src, d in _rows(dirs, lambda d: d.get("group") == "E5-album" and not d["has_map"] and d["child"] in named):
        r = named[d["child"]]
        lo, hi = float(r["keep_from"]), float(r["keep_to"]) if r["keep_to"] else float("inf")
        keep = [w[1] for w in d["windows"] if lo <= w[0] < hi]
        asked = [w[1] for w in d["windows"] if not lo <= w[0] < hi]
        med = lambda v: round(statistics.median(v), 4) if v else ""  # noqa: E731
        rows.append([d["child"], d["parent"], f"{r['keep_from']}-{r['keep_to'] or 'end'} s", len(keep),
                     med(keep), med(asked), d["whole_rel"], src])  # fmt: skip
    return header, sorted(rows)


# USD per call on 2026-12-16 (docs/brief.md Environment): lyria-4 is USD 0.10 a song.
PRICE_USD = {"lyria-4": 0.10}


def calls(dirs):
    """E4: calls, outcomes, wall time and cost per model, from the call log."""
    header = ["model", "calls", "ok", "failures", "fresh_s_min_med_max", "edit_s_min_med_max", "usd", "source"]
    rows = []
    for src, d in _rows(dirs, lambda d: d.get("_run", {}).get("workload") == "calls"):
        c = dict(d["counts"])
        ok = c.pop("ok", 0)
        fmt = lambda v: " / ".join(f"{x:g}" for x in v) if v else ""  # noqa: E731
        rows.append([d["model"], d["calls"], ok, ", ".join(f"{k} {v}" for k, v in sorted(c.items())) or "none",
                     fmt(d["fresh_seconds_min_med_max"]), fmt(d["edit_seconds_min_med_max"]),
                     f"{d['calls'] * PRICE_USD[d['model']]:.2f}", src])  # fmt: skip
    return header, rows


def album_length(dirs):
    """The album: track lengths from final/album/master.json (written by scripts/master.py)."""
    src = "final/album/master.json"
    with open(os.path.join(ROOT, src)) as f:
        tracks = json.load(f)
    rows = [[t["n"], t["title"], t["take"], f"{t['seconds']:.1f}", src] for t in tracks]
    total = sum(t["seconds"] for t in tracks)
    rows.append(["all", f"{len(tracks)} tracks", "", f"{total:.1f} ({total / 60:.1f} min)", src])
    return ["n", "title", "take", "seconds", "source"], rows


def failures(dirs):
    rows = [[f"{t}/{r}", d.get("error", "")[:120]] for t, r, d in runs(dirs) if d.get("failed")]
    return ["source", "error"], rows


TABLES = {"floor": floor, "album": album, "album_2x2": album_2x2,
          "round2": round2, "album_bound": album_bound, "outside_named": outside_named,
          "calls": calls, "album_length": album_length,
          "failures": failures}  # name -> function; name is the TSV and AUTO key


# ------------------------------------------------------------------------------------ plumbing
def env(dirs):
    """results/env.tsv: provenance of every result file, from its _meta."""
    header = ["source", "git_sha", "time", "platform", "python", "versions", "env"]
    rows = []
    for tag, rel, d in runs(dirs):
        m = d.get("_meta", {})
        rows.append([f"{tag}/{rel}", m.get("git_sha", ""), m.get("time", ""), m.get("platform", ""),
                     m.get("python", ""), " ".join(f"{k}={v}" for k, v in m.get("versions", {}).items()),
                     " ".join(f"{k}={v}" for k, v in m.get("env", {}).items())])  # fmt: skip
    return header, rows


def write_tsv(name, header, rows):
    os.makedirs(RES, exist_ok=True)
    path = os.path.join(RES, f"{name}.tsv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def md_table(header, rows):
    def cell(v):
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return f"{v:,}"  # thousands with commas, ints and floats alike
        return " ".join(str(v).split()).replace("|", "\\|")  # one line, no stray column breaks
    num = [bool(rows) and all(isinstance(r[i], (int, float)) for r in rows) for i in range(len(header))]
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join("---:" if n else "---" for n in num) + "|"]  # fmt: skip
    out += ["| " + " | ".join(cell(v) for v in r) + " |" for r in rows]
    return "\n".join(out)


def refresh_docs(tables):
    if not os.path.exists(DOC):
        return []
    text = open(DOC).read()
    done = []
    for name, (header, rows) in tables.items():
        pat = re.compile(rf"(<!-- AUTO:{re.escape(name)} -->).*?(<!-- /AUTO:{re.escape(name)} -->)", re.S)
        if pat.search(text):
            table = md_table(header, rows) if rows else "(no rows)"
            text = pat.sub(lambda m: f"{m.group(1)}\n{table}\n{m.group(2)}", text)
            done.append(name)
    open(DOC, "w").write(text)
    return done


def main(dirs):
    if not dirs:
        sys.exit("usage: python analysis/summary.py results/raw/<RUN_TAG> [...]")
    tables = {name: fn(dirs) for name, fn in TABLES.items()}
    for name, (header, rows) in {**tables, "env": env(dirs)}.items():
        print("wrote", write_tsv(name, header, rows), f"({len(rows)} rows)")
    print("refreshed AUTO blocks:", ", ".join(refresh_docs(tables)) or "none")


if __name__ == "__main__":
    main(sys.argv[1:])
