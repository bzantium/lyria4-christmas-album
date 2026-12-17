"""Listen to a take with Gemini 3.1 Pro and get a producer's review as JSON: takes/<name>.review.json."""
import json, sys, time, pathlib
from google import genai
from google.genai import types
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 600_000})
T = pathlib.Path("takes")
PROMPT = """You are a demanding record producer, vocal coach, songwriter and mix engineer reviewing one track of a
Christmas pop album before release. Listen to the whole track carefully. Context: title "{title}", intended
style and story: {brief}. It was finished by an AI edit: {edit}. Lyric sheet (may differ from what is sung):
{lyrics}

Judge it like a real release. Report only issues a listener would notice, each with a timestamp (m:ss):
pitch or tuning problems, timing, mumbled or mispronounced words, words that differ from the sheet, a seam or
glitch where audio was edited (check around: {seams}), arrangement that drags or ends abruptly, mix problems
(vocal buried, harsh highs, muddy low end), and weak lyric lines. Also say what is genuinely strong.
Return JSON only:
{{"overall": 1-10, "strengths": [..], "issues": [{{"time": "m:ss", "kind": "pitch|timing|diction|lyric|seam|arrangement|mix|ending", "severity": "high|medium|low", "what": "...", "fix": "a concrete edit instruction for the section or time range"}}], "verdict": "release as is | fix then release | weak"}}"""
def run(name, title, brief, edit):
    md = (T / f"{name}.md").read_text()
    seams = ", ".join(l.split("chunk_mask: ")[1] for l in md.splitlines() if "chunk_mask:" in l) or "no edit range reported"
    lyr = "\n".join(l for l in md.splitlines() if l and not l.startswith(">"))[:6000]
    f = c.files.upload(file=str(T / f"{name}.mp3"))
    while f.state.name == "PROCESSING": time.sleep(2); f = c.files.get(name=f.name)
    r = c.models.generate_content(model="gemini-3.1-pro-preview", contents=[f, PROMPT.format(title=title, brief=brief, edit=edit, lyrics=lyr, seams=seams)],
        config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2))
    out = json.loads(r.text)
    if isinstance(out, list): out = out[0]
    (T / f"{name}.review.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(name, out.get("overall"), out.get("verdict"), len(out.get("issues", [])))
if __name__ == "__main__":
    run(*sys.argv[1:5])
