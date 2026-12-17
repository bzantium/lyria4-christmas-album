"""Remove a span from a take on bar lines with a short crossfade (free local edit): cut.py SRC OUT START END"""
import subprocess, sys, json, shutil, pathlib, datetime
src, out, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
T = pathlib.Path("takes")
fc = (f"[0:a]atrim=0:{a+0.03},asetpts=N/SR/TB[x];[0:a]atrim={b}:,asetpts=N/SR/TB[y];"
      f"[x][y]acrossfade=d=0.03:c1=tri:c2=tri[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(T/f"{src}.mp3"), "-filter_complex", fc, "-map", "[o]",
                "-ar", "48000", "-b:a", "320k", str(T/f"{out}.mp3")], check=True)
md = (T/f"{src}.md").read_text()
(T/f"{out}.md").write_text(md.replace("\n", f"\n> local edit: removed {a:.2f}-{b:.2f}s of {src} on bar lines, 30 ms crossfade\n", 1))
rec = {"name": out, "prev": src, "model": "local-ffmpeg", "prompt": f"cut {a}-{b}s", "id": "local", "seconds": 0, "error": None,
       "time": datetime.datetime.now().isoformat(), "file": f"takes/{out}.mp3"}
open(T/"log.jsonl", "a").write(json.dumps(rec) + "\n")
print(out, "ok")
