"""Master the album as one: measure each track (EBU R128), set per-track targets (loud tracks -14 LUFS,
quiet ones a little lower), apply plain gain, a true-peak-safe limiter at -1.5 dBTP (alimiter limit 0.84), 50 ms fade-in and 100 ms fade-out."""
import json, re, subprocess, pathlib
TRACKS = [  # (n, take, title, target LUFS)
 (1, "r4-overture-b-tight", "Intro: Holiday Bells", -15.0),
 (2, "r3-clock", "Clocking Out", -14.0),
 (3, "r2-sweater", "Ugly Sweater", -14.0),
 (4, "r2-santa", "Secret Santa", -14.0),
 (5, "r2-train", "Last Train Home", -14.0),
 (6, "r2-snow", "Falling Snow", -15.5),
 (7, "r2-screen", "Christmas On Screen", -14.5),
 (8, "r2-tape", "Three AM Tape", -16.0),
 (9, "r2-crowns", "Paper Crowns", -15.5),
 (10, "r5-pizza", "Pizza Christmas", -14.0),
 (11, "r2-lights", "Lit For Christmas", -14.0),
 (12, "outro-tape", "Outro: Three AM Tape", -16.0),
]
def measure(path, extra=""):
    af = (extra + "," if extra else "") + "ebur128=peak=true"
    e = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", af, "-f", "null", "-"], capture_output=True, text=True).stderr
    s = e[e.rfind("Summary:"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)); LRA = float(re.search(r"LRA:\s+([\d.]+) LU", s).group(1))
    TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))
    return I, LRA, TP
out = []
for n, take, title, target in TRACKS:
    src = f"takes/{take}.mp3"; I, LRA, TP = measure(src)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    g = target - I
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    dst = f"final/album/{n:02d}-{slug}.wav"
    af = (f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=1:release=50:level=false,aresample=48000,"
          f"afade=t=in:d=0.05,afade=t=out:st={dur-0.1:.3f}:d=0.1")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-c:a", "pcm_s24le", dst], check=True)
    I2, LRA2, TP2 = measure(dst)
    out.append({"n": n, "take": take, "title": title, "file": dst, "seconds": round(dur, 1), "in_lufs": I, "in_tp": TP,
                "gain_db": round(g, 2), "out_lufs": I2, "out_tp": TP2, "lra": LRA2})
    print(f"{n:2d} {title:30s} {I:6.1f} -> {I2:6.1f} LUFS  TP {TP:5.1f} -> {TP2:5.1f}  LRA {LRA2:4.1f}  {dur:5.1f}s")
pathlib.Path("final/album/master.json").write_text(json.dumps(out, indent=1))
