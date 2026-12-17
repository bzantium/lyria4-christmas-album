"""Ask Gemini which Christmas instruments the edit B added over its parent A, and where."""
import json, sys, time
from google import genai
from google.genai import types
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 600_000})
a, b = sys.argv[1], sys.argv[2]
fs = []
for n in (a, b):
    f = c.files.upload(file=f"takes/{n}.mp3")
    while f.state.name == "PROCESSING": time.sleep(2); f = c.files.get(name=f.name)
    fs.append(f)
P = """Track A is a song; track B is an edited version of it. Listen to both fully. List Christmas-sounding
instruments or textures (sleigh bells, glockenspiel, celesta, chimes, bell synths, music box, choir) that are
clearly audible in B but not in A, with time ranges in B, and rate how noticeable each is to a casual listener
(1 barely, 5 obvious). JSON only: {"added": [{"what": "...", "where": "m:ss-m:ss", "noticeable": n}], "summary": "..."}"""
r = c.models.generate_content(model="gemini-3.1-pro-preview", contents=["Track A:", fs[0], "Track B:", fs[1], P],
    config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2))
o = json.loads(r.text); o = o[0] if isinstance(o, list) else o
open(f"takes/{b}.ab.json", "w").write(json.dumps(o, indent=1))
print(b, "|", "; ".join(f"{x['what']} {x['where']} ({x['noticeable']})" for x in o.get("added", []))[:300] or "nothing added")
