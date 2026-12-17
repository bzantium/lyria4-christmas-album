"""Rate how Christmassy a take sounds (sound and words separately) with Gemini 3.1 Pro."""
import json, sys, time, pathlib
from google import genai
from google.genai import types
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 600_000})
n = sys.argv[1]
f = c.files.upload(file=f"takes/{n}.mp3")
while f.state.name == "PROCESSING": time.sleep(2); f = c.files.get(name=f.name)
P = """Listen to this whole track from a Christmas pop album. Rate how much it FEELS like Christmas to a casual
listener, 1-10, separately for (a) the sound alone (instruments, textures: sleigh bells, chimes, glockenspiel,
celesta, choir, brass fanfares, swing, warm reverb) and (b) the words. Say at which seconds the Christmas feel
is strongest and where it is absent for long stretches. Then suggest ONE light, specific sonic touch that would
add Christmas feel without changing the song's genre (e.g. sleigh bells on the chorus off-beats). JSON only:
{"sound": n, "words": n, "strong_at": "...", "absent": "...", "touch": "..."}"""
r = c.models.generate_content(model="gemini-3.1-pro-preview", contents=[f, P],
    config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2))
o = json.loads(r.text); o = o[0] if isinstance(o, list) else o
pathlib.Path(f"takes/{n}.xmas.json").write_text(json.dumps(o, indent=1))
print(f"{n}\tsound {o['sound']}\twords {o['words']}\tabsent: {o['absent'][:90]}\ttouch: {o['touch'][:140]}")
