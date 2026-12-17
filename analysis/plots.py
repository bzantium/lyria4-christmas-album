"""The edit-map figure with plotkit, drawn from the chunk_mask in each takes/<take>.md song sheet:
edit_maps.png and edit_maps-dark.png in docs/figures/.

    uv run python analysis/plots.py
"""
import os
import re

import plotkit as pk

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "docs", "figures")


MAPS = [  # (take, label): album edits whose sheet carries a chunk_mask, in post order
    ("al2-lines", "Clocking Out: lines"),
    ("r2-pizza-a", "Pizza Christmas: ending"),
    ("al7-intro-remake", "Last Train Home: intro"),
    ("al9-duet", "Ugly Sweater: duet"),
    ("al10-crowd", "Lit For Christmas: crowd"),
    ("al6-bridge", "Falling Snow: bridge"),
    ("al5-stem", "Secret Santa: brass"),
]


def chunk_mask(take):
    """[(kind, start_s, end_s)] from the chunk_mask line of Lyria's sheet, takes/<take>.md."""
    with open(os.path.join(ROOT, "takes", f"{take}.md")) as f:
        line = re.search(r"chunk_mask: (.*)", f.read()).group(1)
    pat = r"(COPY|EDIT|GENERATE) \[(\d+):([\d.]+)-(\d+):([\d.]+)\]"
    return [(k, int(a) * 60 + float(b), int(c) * 60 + float(d)) for k, a, b, c, d in re.findall(pat, line)]


def edit_maps(size="blog"):
    t = pk.current()
    fig, ax = pk.figure(size, height=4.4, left=2.45, top=1.45, title="Where Lyria remade each song",
                        subtitle="Lyria 4's chunk_mask per album edit: kept (COPY) or remade (EDIT, GENERATE), by time",
                        note="Source: the song sheet Lyria returned with each edit")  # fmt: skip
    for row, (take, label) in enumerate(MAPS):
        for kind, a, b in chunk_mask(take):
            color = t.axis if kind == "COPY" else (t.orange if kind == "EDIT" else t.blue)
            ax.barh(row, b - a, left=a, height=0.62, color=color, lw=0)
    ax.set_yticks(range(len(MAPS)), [m[1] for m in MAPS])
    ax.invert_yaxis()
    ax.set_xlim(0, 225)
    ticks = list(range(0, 225, 30))
    ax.set_xticks(ticks, [f"{s // 60}:{s % 60:02d}" for s in ticks])
    pk.style_axes(ax, None, "time in the edited song", grid="x", yfmt=None)
    ax.tick_params(axis="y", length=0)
    pk.legend(ax, [("kept (COPY)", t.axis), ("edited in place (EDIT)", t.orange), ("new music (GENERATE)", t.blue)],
              loc="lower left", bbox_to_anchor=(0, 1.0), ncol=3, frameon=False)
    return fig


if __name__ == "__main__":
    r = pk.render_both(edit_maps, "edit_maps", FIG, alt=(
        "Seven album edits on one time axis. Two lyric lines in Clocking Out remade four spans; Pizza "
        "Christmas kept its first 2:14 and got 1:26 of new music; Last Train Home got an 18-second new intro "
        "with the rest kept; the duet, the singalong, the piano bridge and the brass break each remade one "
        "section and kept the rest."))
    print(r.picture("docs/figures/"))
