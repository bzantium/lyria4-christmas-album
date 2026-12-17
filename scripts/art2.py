"""Art round 2 (risograph and woodblock direction): art2.py NAME SIZE "PROMPT" [REF ...]"""
import sys, json, time, pathlib
from google import genai
from google.genai import types
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 600_000})
name, size, prompt, refs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
STYLE = ("Style: a hand-pulled three-ink risograph and Japanese shin-hanga woodblock print. Only three inks on warm cream paper: "
         "deep indigo, lamplight gold and holly red, with overprints making a few extra tones; visible paper grain, woodgrain texture "
         "in the sky, slight ink misregistration, flat shapes, clean confident linework, generous negative space, quiet and crafted. "
         "Absolutely no text, letters, numbers, signage or logos anywhere.")
parts = [types.Part.from_bytes(data=pathlib.Path(r).read_bytes(), mime_type="image/png") for r in refs]
parts.append(types.Part.from_text(text=prompt + "\n" + STYLE))
t = time.time()
r = c.models.generate_content(model="gemini-nano-banana-3", contents=parts,
    config=types.GenerateContentConfig(response_modalities=["IMAGE"], image_config=types.ImageConfig(aspect_ratio=__import__("os").environ.get("AR","1:1"), image_size=size)))
img = next((p.inline_data.data for p in r.candidates[0].content.parts if getattr(p, "inline_data", None)), None)
if img: pathlib.Path(f"art/{name}.png").write_bytes(img)
u = r.usage_metadata
open("art/log.jsonl", "a").write(json.dumps({"name": name, "size": size, "prompt": prompt, "refs": refs, "ok": bool(img), "usage": {"in": u.prompt_token_count, "out": u.candidates_token_count}}) + "\n")
print(name, "ok" if img else "NO IMAGE", round(time.time() - t, 1))
