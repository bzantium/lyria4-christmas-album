"""Short audio clips for the post, cut from the takes (before and after an edit) or the mastered
album, loudness-matched to -16 LUFS with short fades.

    uv run python analysis/clips.py      # docs/figures/clips/<name>.mp3
"""
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "figures", "clips")

CLIPS = [  # (name, source file, start s, length s)
    ("lines-before", "takes/xm2.mp3", 16, 14),         # Clocking Out, first take: the old line at 0:22
    ("lines-after", "takes/al2-lines.mp3", 16, 14),    # the same seconds after the two-line edit
    ("bells-before", "takes/r3-pizza.mp3", 0, 15),     # Pizza Christmas before the sleigh bells
    ("bells-after", "takes/r5-pizza.mp3", 0, 15),      # after "add sleigh bells on the swing off-beats"
    ("join", "takes/r2-pizza-a.mp3", 124, 20),         # Pizza Christmas: kept to 2:14.3, new ending after
    ("intro-remake", "takes/al7-intro-remake.mp3", 0, 24),  # the re-made intro
    ("duet", "takes/al9-duet.mp3", 111, 16),           # Ugly Sweater bridge with the new voice
    ("singalong", "takes/al10-crowd.mp3", 141, 18),    # Lit For Christmas, the last Chorus
    ("musicbox", "final/album/12-outro-three-am-tape.mp3", 0, 18),  # the outro
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, src, start, length in CLIPS:
        dst = os.path.join(OUT, f"{name}.mp3")
        af = f"loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.3,afade=t=out:st={length - 0.8}:d=0.8"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(length), "-i", os.path.join(ROOT, src),
                        "-af", af, "-ar", "44100", "-b:a", "128k", dst], check=True)  # fmt: skip
        print(dst)
