"""Did the "key change up a whole step" in Pizza Christmas happen? Lyria's sheet for r2-pizza-a says
the last Chorus "modulates up a full whole step". This compares the pitch-class profile (librosa
chroma_cqt) of 8 s windows after the Bridge with the song's first 2:10 and reports the shift, in
semitones, that matches best. A whole-step modulation shows as a best shift of 2 in the last Chorus.

    uv run --group keycheck python analysis/keycheck.py   # results/keycheck.tsv
"""
import os

import librosa
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKES = ["takes/r2-pizza-a.mp3", "takes/r3-pizza.mp3", "takes/r5-pizza.mp3"]

rows = []
for f in TAKES:
    y, sr = librosa.load(os.path.join(ROOT, f), sr=22050, mono=True)
    hop = 2048
    C = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop)
    fps = sr / hop

    def prof(t0, t1):
        c = C[:, int(t0 * fps):int(t1 * fps)].mean(1)
        return c / np.linalg.norm(c)

    ref = prof(0, 130)
    for t in range(136, 216, 8):
        sc = [float(np.dot(np.roll(ref, k), prof(t, t + 8))) for k in range(12)]
        rows.append((f, t, t + 8, int(np.argmax(sc)), round(sc[0], 4), round(sc[2], 4)))
with open(os.path.join(ROOT, "results", "keycheck.tsv"), "w") as out:
    out.write("take\tstart_s\tend_s\tbest_shift\tscore_shift0\tscore_shift2\n")
    for r in rows:
        out.write("\t".join(map(str, r)) + "\n")
print("best shifts:", sorted({(r[0], r[3]) for r in rows}))
