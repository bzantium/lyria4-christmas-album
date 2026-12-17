"""Transcribe a take with Gemini (audio in, JSON out): each sung line with start/end seconds and
the section it belongs to, plus a short note on diction. Used to check that the lyrics were sung
as written and to find section times for localized edits. Paid Gemini call (a few cents a take).

    python scripts/transcribe.py takes/NAME.mp3      # writes takes/NAME.lines.json
"""
import json, pathlib, sys
from google import genai
from google.genai import types

MODEL = "gemini-3.1-pro-preview"
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})
for path in sys.argv[1:]:
    p = pathlib.Path(path)
    f = c.files.upload(file=str(p))
    prompt = ("Transcribe the sung lyrics of this song exactly as sung, in their original language. "
              "Return JSON: {\"lines\": [{\"start\": seconds, \"end\": seconds, \"section\": \"Verse 1|Pre-Chorus|Chorus|Verse 2|Bridge|Final Chorus|Intro|Outro\", \"text\": \"...\"}], "
              "\"instrumental_spans\": [[start, end]], \"diction\": \"one or two sentences on how clear and natural the pronunciation is\"}. "
              "Times in seconds from the start of the file, accurate to about 0.5 s.")
    r = c.models.generate_content(model=MODEL, contents=[f, prompt],
                                  config=types.GenerateContentConfig(response_mime_type="application/json"))
    out = p.with_suffix(".lines.json")
    out.write_text(r.text)
    d = json.loads(r.text)
    print(p.name, len(d.get("lines", [])), "lines |", d.get("diction", "")[:160])
