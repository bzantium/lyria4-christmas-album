"""On CPU: the results pipeline (harness -> raw JSON -> TSV -> AUTO tables) and the measures and
rules behind docs/results.md (bench/takes.py windows, bench/locality.py placement, summary.album_case)."""
import json
import os
import pathlib
import subprocess
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pipeline(tmp_path):
    """harness.save -> raw JSON with _meta -> summary.calls (E4, with its cost column) -> AUTO block."""
    raw = tmp_path / "raw" / "cpu-test"
    env = {**os.environ, "BENCH_OUT": str(raw), "RUN_TAG": "cpu-test", "TORCH_HOME": "/private/path"}
    rec = {"model": "lyria-4", "calls": 3, "counts": {"ok": 2, "timeout": 1},
           "fresh_seconds_min_med_max": [30, 31, 32], "edit_seconds_min_med_max": []}
    code = f"import harness; harness.save('calls_lyria-4', {rec!r}, {{'workload': 'calls'}})"
    subprocess.run([sys.executable, "-c", code], cwd=ROOT / "bench", env=env, check=True)
    files = sorted(raw.glob("*.json"))
    assert len(files) == 1
    d = json.loads(files[0].read_text())
    assert {"calls", "counts", "_run", "_meta"} <= d.keys()
    assert d["_meta"]["env"]["RUN_TAG"] == "cpu-test"
    assert "host" not in d["_meta"] and not any(k.endswith(("_HOME", "_DIR")) for k in d["_meta"]["env"])

    sys.path.insert(0, str(ROOT / "analysis"))
    import summary

    header, rows = summary.calls([str(raw)])
    row = dict(zip(header, rows[0]))
    assert row["ok"] == 2 and row["failures"] == "timeout 1" and row["usd"] == "0.30"
    assert row["source"] == "cpu-test/calls_lyria-4.json"
    doc = tmp_path / "results.md"
    doc.write_text("x\n<!-- AUTO:calls -->\nold\n<!-- /AUTO:calls -->\ny\n<!-- AUTO:empty -->\n<!-- /AUTO:empty -->\n")
    summary.DOC = str(doc)
    assert summary.refresh_docs({"calls": (header, rows), "empty": (["a"], [])}) == ["calls", "empty"]
    text = doc.read_text()
    assert "old" not in text and "| usd |" in text and text.startswith("x\n")
    assert "y\n<!-- AUTO:empty -->\n(no rows)\n<!-- /AUTO:empty -->" in text
    assert summary.refresh_docs({"calls": (header, rows)}) == ["calls"]  # idempotent
    assert doc.read_text() == text


def test_album_length_matches_master():
    sys.path.insert(0, str(ROOT / "analysis"))
    import summary

    master = json.loads((ROOT / "final" / "album" / "master.json").read_text())
    header, rows = summary.album_length([])
    assert len(rows) == len(master) + 1 and rows[-1][0] == "all"
    total = round(sum(t["seconds"] for t in master), 1)
    assert rows[-1][3].startswith(f"{total:.1f} ")


def _tone(freq, seconds=6.0, seed=None):
    sys.path.insert(0, str(ROOT / "bench"))
    import takes

    t = np.arange(int(seconds * takes.SR)) / takes.SR
    if seed is not None:
        return (0.1 * np.random.default_rng(seed).standard_normal(t.size)).astype(np.float32)
    return (0.1 * np.sin(2 * np.pi * freq * t)).astype(np.float32)


def test_windows_identical_and_unrelated():
    """rel is 0 for a kept window; sym is about sqrt(2) for two unrelated signals of equal level."""
    sys.path.insert(0, str(ROOT / "bench"))
    import takes

    a = _tone(440)
    same = takes.windows(a, a.copy(), None)
    assert same and max(w["rel"] for w in same) < 1e-6
    other = takes.windows(_tone(0, seed=1), _tone(0, seed=2), None)
    assert abs(takes.med(other, "sym") - np.sqrt(2)) < 0.05
    # A moved COPY span is aligned on its own source time: child 0-3 s is parent 2-5 s.
    child = a[2 * takes.SR:5 * takes.SR]
    moved = takes.windows(a, child, [{"kind": "COPY", "start": 0.0, "end": 3.0, "src_start": 2.0}])
    assert len(moved) == 6 and max(w["rel"] for w in moved) < 1e-6


def test_placement_rule():
    """A time range or point places the change; a target length does not (E3-8)."""
    sys.path.insert(0, str(ROOT / "bench"))
    from locality import placement

    assert placement("Re-make 1:15 to 1:25 with bells") == "seconds"
    assert placement("Add a new intro before 0:12") == "seconds"
    assert placement("Make it longer, about 3:40 in total") == "unplaced"
    assert placement("Extend the ending; the song may run to about 3:20") == "sections"
    assert placement('Replace "old line" with "new line"') == "lines"
    assert placement("Add sleigh bells to every chorus") == "sections"
    assert placement("Make it warmer") == "unplaced"


def test_album_case_rule():
    """E5: (a) only when the COPY windows sit at or under the no-op level in rel."""
    sys.path.insert(0, str(ROOT / "analysis"))
    import summary

    lvl = 0.234
    assert summary.album_case({"has_map": True, "copy_rel": 0.2, "copy_fit": 0.1}, lvl) == "a"
    assert summary.album_case({"has_map": True, "copy_rel": 0.5, "copy_fit": 0.2}, lvl) == "kept, level-shifted"
    assert summary.album_case({"has_map": True, "copy_rel": 0.5, "copy_fit": 0.5}, lvl) == "map, COPY moved"
    assert summary.album_case({"has_map": True, "copy_rel": None}, lvl) == "map, no COPY span"
    assert summary.album_case({"has_map": False, "whole_rel": 1.2}, lvl) == "c"
    assert summary.album_case({"has_map": False, "whole_rel": 0.6}, lvl) == "b"


def test_env_values_lose_paths(monkeypatch):
    sys.path.insert(0, str(ROOT / "bench"))
    import harness

    monkeypatch.setenv("XLA_FLAGS", "--xla_dump_to=/srv/dumps --xla_foo=true")
    monkeypatch.setenv("LIBTPU_INIT_ARGS", "--cache=~/x")
    env = harness.meta()["env"]
    assert env["XLA_FLAGS"] == "--xla_dump_to=<path> --xla_foo=true"
    assert env["LIBTPU_INIT_ARGS"] == "--cache=<path>"


def test_table_cells_stay_on_one_row():
    sys.path.insert(0, str(ROOT / "analysis"))
    import summary

    out = summary.md_table(["source", "error", "ms"], [["a", "line1\nline2 | x", 1234.5]])
    assert out.splitlines()[-1] == "| a | line1 line2 \\| x | 1,234.5 |"
