"""The post's cover (one 1600 x 900 PNG), three candidates and a contact sheet.

The cover carries no words at all: no title, no message line, no labels. The picture alone says
it: a finished song is kept, and only one part of it is redone.

    uv run python analysis/cover.py      # docs/figures/cover_<name>.png and docs/figures/covers.png

A: the album's own print (art/hub-open.png, Nano Banana 3), cropped to 16:9: twelve lit windows,
   each a finished song.
B: two tape reels and the tape between them, one short piece spliced in, on an evergreen surface.
C: the real waveform of "Clocking Out" after its line fix (takes/al2-lines.mp3), with the four
   spans Lyria's map marked EDIT in gold and everything it copied left plain.
"""
import math
import os
import re
import subprocess

import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle
from PIL import Image

import plotkit as pk

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "docs", "figures")
TITLE = "Twelve Edits of Christmas: An Album Made with Lyria 4"  # contact sheet only

EVERGREEN = pk.Surface(name="evergreen", bg="#10372d", ink="#f6efe0", ink2="#b9c9bd", line="#2c5a4b",
                       accent="#e0453a", accent2="#f0c060", glow="#1d4d3f", note="Deep green")  # fmt: skip
BERRY = pk.Surface(name="berry", bg="#a8262b", ink="#fbf1e2", ink2="#f1c9bd", line="#c4484a",
                   accent="#ffd36b", accent2="#fbf1e2", glow=None, note="Christmas red")  # fmt: skip


def candidate_a():
    """The album print, cropped 16:9 around the top three rows of windows."""
    im = Image.open(os.path.join(ROOT, "art", "hub-open.png")).convert("RGB")
    w, h = im.size
    cw, ch = w, int(w * 9 / 16)
    top = int(h * 0.17)
    im = im.crop((0, top, cw, top + ch)).resize((1600, 900), Image.LANCZOS)
    path = os.path.join(FIG, "cover_candidate_a.png")
    im.save(path)
    return path


def candidate_b():
    """Two tape reels and the tape between them; one short piece is cut in, with slanted splices."""
    fig, ax, s = pk.cover_canvas(EVERGREEN, glow=(80, 52))
    tape = "#6b4a2b"
    # reels, cut by the frame on both sides
    for cx in (22, 138):
        ax.add_patch(Circle((cx, 52), 30, facecolor=pk.shade(s.bg, 0.22), edgecolor=pk.shade(s.bg, 0.4), lw=1.5, zorder=2))  # fmt: skip
        ax.add_patch(Circle((cx, 52), 21, facecolor=pk.shade(tape, -0.25), lw=0, zorder=2.5))  # wound tape
        ax.add_patch(Circle((cx, 52), 7.5, facecolor=pk.shade(s.bg, 0.3), lw=0, zorder=3))
        for k in range(3):
            ang = math.radians(90 + k * 120)
            ax.add_patch(Circle((cx + 14 * math.cos(ang), 52 + 14 * math.sin(ang)), 4.2,
                                facecolor=pk.shade(s.bg, 0.05), lw=0, zorder=3))  # fmt: skip
        ax.add_patch(Circle((cx, 52), 2, facecolor=s.ink2, lw=0, zorder=3.5))
    # the tape from reel to reel, along the bottom of the reels
    y0, hgt = 22, 9
    a, b, sl = 84, 104, 4  # the spliced-in piece
    ax.add_patch(Polygon([(22, y0), (a, y0), (a + sl, y0 + hgt), (22, y0 + hgt)], closed=True, facecolor=tape, lw=0, zorder=4))  # fmt: skip
    ax.add_patch(Polygon([(b, y0), (138, y0), (138, y0 + hgt), (b + sl, y0 + hgt)], closed=True, facecolor=tape, lw=0, zorder=4))  # fmt: skip
    ax.add_patch(Polygon([(a, y0), (b, y0), (b + sl, y0 + hgt), (a + sl, y0 + hgt)], closed=True, facecolor=s.accent, lw=0, zorder=4))  # fmt: skip
    ax.plot([22, 138], [y0 + hgt * 0.75] * 2, color="#ffffff", alpha=0.10, lw=4, zorder=5)
    for x in (a, b):  # splicing tape across each cut
        ax.add_patch(Rectangle((x - 1.2, y0 - 0.8), 2.4 + sl, hgt + 1.6, facecolor=s.ink, alpha=0.35, lw=0, zorder=6))  # fmt: skip
    rng = np.random.default_rng(3)
    for _ in range(80):
        x, y = rng.uniform(0, 160), rng.uniform(0, 90)
        ax.add_patch(Circle((x, y), rng.uniform(0.25, 0.55), color=s.ink, alpha=rng.uniform(0.2, 0.6), lw=0, zorder=1.5))  # fmt: skip
    return fig


def _mask(name):
    text = open(os.path.join(ROOT, "takes", f"{name}.md")).read()
    line = re.search(r"chunk_mask: (.*)", text).group(1)
    spans = []
    for kind, m0, s0, m1, s1 in re.findall(r"(COPY|EDIT|GENERATE) \[(\d+):([\d.]+)-(\d+):([\d.]+)\]", line):
        spans.append((kind, int(m0) * 60 + float(s0), int(m1) * 60 + float(s1)))
    return spans


def candidate_c():
    """The real waveform of al2-lines, EDIT spans from its map in gold."""
    fig, ax, s = pk.cover_canvas(BERRY)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, "takes", "al2-lines.mp3"),
                          "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout  # fmt: skip
    a = np.frombuffer(raw, np.float32)
    dur = len(a) / 8000
    n = 150
    edges = np.linspace(0, len(a), n + 1).astype(int)
    rms = np.array([math.sqrt(float(np.mean(a[edges[i]:edges[i + 1]] ** 2))) for i in range(n)])
    rms = rms / rms.max()
    spans = _mask("al2-lines")
    x0, x1, yc, amp = 10, 150, 45, 30
    bw = (x1 - x0) / n
    for i, r in enumerate(rms):
        t = (i + 0.5) / n * dur
        kind = next((k for k, t0, t1 in spans if t0 <= t < t1), "COPY")
        hot = kind != "COPY"
        hh = max(0.6, amp * r)
        ax.add_patch(FancyBboxPatch((x0 + i * bw + bw * 0.18, yc - hh), bw * 0.64, 2 * hh,
                                    boxstyle=f"round,pad=0,rounding_size={bw * 0.3}",
                                    facecolor=s.accent if hot else s.ink, alpha=1 if hot else 0.55,
                                    lw=0, zorder=3))  # fmt: skip
    return fig


if __name__ == "__main__":
    paths = [candidate_a()]
    paths += [pk.save_cover(f(), os.path.join(FIG, f"cover_{f.__name__}.png")) for f in (candidate_b, candidate_c)]
    print("wrote", pk.contact_sheet(paths, os.path.join(FIG, "covers.png"), title=TITLE))
