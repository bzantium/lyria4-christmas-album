"""S3 spot check: for sampled lines, cut an 8 s clip centred on the claimed start and ask Gemini Flash
when the phrase begins inside the clip (expected 4.0 s). A small window keeps the answer local.
    python scripts/spotcheck_lyrics.py takes/retime  (or demo for demo/tracks.json)"""
import json, pathlib, random, subprocess, sys
from google import genai
from google.genai import types
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 120_000})
random.seed(7)
src = sys.argv[1]
T = {f"{t['n']:02d}": t for t in json.load(open("demo/tracks.json"))}
res = {}
for k, t in T.items():
    f = pathlib.Path(f"{src}/{k}.json")
    lines = (json.load(open(f)) if f.exists() else []) if src != "demo" else t["lines"]
    beyond = [l for l in lines if l[0] >= t["sec"] - 1]
    lines = [l for l in lines if l[0] < t["sec"] - 1]
    if beyond: print(k, "lines past the end:", len(beyond))
    if not lines: continue
    errs = []
    for a, txt in random.sample(lines, min(3, len(lines))):
        s0 = max(0, a - 4)
        clip = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s0), "-t", "8", "-i", t["src"].replace("audio/", "demo/audio/"), "-ac", "1", "-f", "mp3", "-b:a", "96k", "-"], capture_output=True).stdout
        q = (f"In this 8 second clip, when is the first word of the sung phrase \"{txt}\" sung? "
             "Return JSON {\"start\": seconds from the start of the clip, accurate to 0.2 s, or null if it is not sung in the clip}.")
        for _ in range(3):
            r = c.models.generate_content(model="gemini-3.8-flash", contents=[types.Part.from_bytes(data=clip, mime_type="audio/mp3"), q],
                                          config=types.GenerateContentConfig(response_mime_type="application/json"))
            try: d = json.loads(r.text); break
            except Exception: d = {"start": None}
        d = d[0] if isinstance(d, list) else d
        st = d.get("start")
        errs.append(None if st is None else round(s0 + float(st) - a, 2))
    res[k] = errs; print(k, errs, flush=True)
json.dump(res, open(f"takes/retime/spotcheck-{src.replace('/', '_')}.json", "w"))
