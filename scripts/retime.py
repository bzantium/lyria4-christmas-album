"""Re-time sung lines in 30 s chunks so Gemini's timestamps can't drift over a whole song.
Each chunk (4 s overlap) is transcribed on its own; a line belongs to the chunk whose core
window holds its start. Writes takes/retime/NN.json. Paid Gemini Flash calls (about 7 per track).

    python scripts/retime.py 06 [07 ...]
"""
import json, pathlib, subprocess, sys
from google import genai
from google.genai import types
MODEL = "gemini-3.8-flash"
CH, OV = 30.0, 4.0
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})
T = {f"{t['n']:02d}": t for t in json.load(open("demo/tracks.json"))}
out_dir = pathlib.Path("takes/retime"); out_dir.mkdir(exist_ok=True)
PROMPT = ("This is a {dur:.1f} s excerpt of a song. Transcribe the sung lyrics exactly as sung. One entry per sung phrase "
          "(a breath or a short line, at most about 10 words); split long sentences into phrases. "
          "Return JSON {{\"lines\": [{{\"start\": seconds, \"text\": \"...\"}}]}} with start = the moment the first word "
          "of the phrase is sung, in seconds from the start of THIS excerpt, accurate to 0.2 s. Skip background ad-libs and "
          "humming. Return an empty list if nothing is sung.")
for k in sys.argv[1:]:
    t = T[k]; src = t["src"].replace("audio/", "demo/audio/"); dur = t["sec"]; lines = []; cs = 0.0
    while cs < dur:
        ce = min(dur, cs + CH)
        wav = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(cs), "-t", str(ce - cs), "-i", src, "-ac", "1", "-ar", "16000", "-f", "mp3", "-b:a", "64k", "-"], capture_output=True).stdout
        for attempt in range(3):  # empty or broken JSON happens now and then; retry the chunk
            r = c.models.generate_content(model=MODEL, contents=[types.Part.from_bytes(data=wav, mime_type="audio/mp3"), PROMPT.format(dur=ce - cs)],
                                          config=types.GenerateContentConfig(response_mime_type="application/json"))
            try: d = json.loads(r.text or ""); break
            except json.JSONDecodeError: d = {"lines": []}
        d = d[0] if isinstance(d, list) else d
        lo = cs + (OV / 2 if cs > 0 else 0); hi = ce - (OV / 2 if ce < dur else -1)
        for ln in d.get("lines", []):
            a = cs + float(ln["start"])
            if lo <= a < hi and ln["text"].strip(): lines.append([round(a, 1), ln["text"].strip()])
        if ce >= dur: break
        cs = ce - OV
    lines.sort()
    (out_dir / f"{k}.json").write_text(json.dumps(lines, indent=0, ensure_ascii=False))
    print(k, len(lines), "lines", lines[:2], lines[-1:])
