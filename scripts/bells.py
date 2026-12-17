"""The album opener's seed: a 20 s bell-like arpeggio written in code (G, Em, C, D twice, 96 BPM),
saved as results/probe/upload/bells.wav and sent to lyria-4 as an audio part (take al0-overture,
`scripts/gen.py al0-overture "..." --audio results/probe/upload/bells.wav`).

    uv run python scripts/bells.py [OUT]
"""
import sys, wave
import numpy as np

sr = 48000; beat = 60 / 96


def bell(f, d):
    t = np.arange(int(sr * d)) / sr
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-6 * t)
            + 0.25 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-9 * t)) * np.exp(-2.5 * t)


chords = [[392.0, 493.9, 587.3], [329.6, 392.0, 493.9], [261.6, 329.6, 392.0], [293.7, 370.0, 440.0]] * 2
out = [bell(ch[k % 3] * (2 if k == 3 else 1), beat) for ch in chords for k in range(4)]
x = np.concatenate(out); x = (x / np.abs(x).max() * 0.6 * 32767).astype(np.int16)
dst = sys.argv[1] if len(sys.argv) > 1 else "results/probe/upload/bells.wav"
w = wave.open(dst, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes()); w.close()
print(dst)
