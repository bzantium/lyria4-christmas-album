"""One Lyria 4 call per take (model lyria-4 unless LYRIA_MODEL says otherwise); every call is logged to takes/log.jsonl with its
interaction id (for multi-turn edits), the prompt, the model's song sheet (output_text), latency
and the audio file. GEMINI_API_KEY comes from the environment and is never printed.

    uv run --group gen python scripts/gen.py NAME "PROMPT"                  # a new song
    uv run --group gen python scripts/gen.py NAME "EDIT PROMPT" --prev ID   # an edit of an earlier take
    uv run --group gen python scripts/gen.py NAME "PROMPT" --audio FILE.wav # a song grown from an audio part

Exits 1 when the call fails, so the bench/*.sh call scripts can report it.
"""
import argparse, base64, json, os, pathlib, sys, time
from google import genai

ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("prompt"); ap.add_argument("--prev")
ap.add_argument("--audio", help="audio file sent before the prompt as an audio part (track 1's bell riff)")
ap.add_argument("--model", default=os.environ.get("LYRIA_MODEL", "lyria-4"))
a = ap.parse_args()
T = pathlib.Path("takes"); T.mkdir(exist_ok=True)
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})
kw = {"model": a.model, "input": a.prompt}
prompt = a.prompt
if a.audio:
    mime = {".mp3": "audio/mpeg"}.get(pathlib.Path(a.audio).suffix.lower(), "audio/wav")
    kw["input"] = [{"type": "audio", "data": base64.b64encode(open(a.audio, "rb").read()).decode(), "mime_type": mime},
                   {"type": "text", "text": a.prompt}]
    prompt = f"[audio:{a.audio}] {a.prompt}"
if a.prev:
    kw["previous_interaction_id"] = a.prev
t0 = time.time(); rec = {"name": a.name, "prev": a.prev, "model": a.model, "prompt": prompt, "date": time.strftime("%Y-%m-%d %H:%M:%S")}
try:
    r = c.interactions.create(**kw)
    (T / f"{a.name}.mp3").write_bytes(base64.b64decode(r.output_audio.data))
    (T / f"{a.name}.md").write_text(r.output_text or "")
    rec.update(id=r.id, status=r.status, file=f"takes/{a.name}.mp3", usage=r.model_dump().get("usage"))
except Exception as e:
    rec.update(error=str(e)[:400])
rec["seconds"] = round(time.time() - t0, 1)
with open(T / "log.jsonl", "a") as f:
    f.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
print(json.dumps({k: rec.get(k) for k in ("name", "id", "seconds", "error")}, ensure_ascii=False))
sys.exit(1 if "error" in rec else 0)
