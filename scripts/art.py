"""Album artwork with Nano Banana 3: art.py NAME SIZE "PROMPT" [REF_IMAGE ...] -> art/NAME.png, log in art/log.jsonl"""
import sys, json, time, pathlib
from google import genai
from google.genai import types
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 600_000})
name, size, prompt, refs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
STYLE = ("Style: a warm mid-century Christmas card illustration in gouache on textured cream paper, soft grain, "
         "limited palette of deep night navy, warm window gold, holly red, pine green and cream, gentle light, cozy and witty. "
         "Absolutely no text, letters, numbers, signs with writing, logos or watermarks anywhere in the image.")
parts = [types.Part.from_bytes(data=pathlib.Path(r).read_bytes(), mime_type="image/png") for r in refs]
if refs: parts.append(types.Part.from_text(text="Match the illustration style, palette and paper texture of the reference image exactly."))
parts.append(types.Part.from_text(text=prompt + "\n" + STYLE))
t = time.time()
r = c.models.generate_content(model="gemini-nano-banana-3", contents=parts,
    config=types.GenerateContentConfig(response_modalities=["IMAGE"], image_config=types.ImageConfig(aspect_ratio="1:1", image_size=size)))
img = next((p.inline_data.data for p in r.candidates[0].content.parts if getattr(p, "inline_data", None)), None)
if img: pathlib.Path(f"art/{name}.png").write_bytes(img)
u = r.usage_metadata
rec = {"name": name, "size": size, "prompt": prompt, "refs": refs, "ok": bool(img), "seconds": round(time.time() - t, 1),
       "usage": {"in": u.prompt_token_count, "out": u.candidates_token_count}}
open("art/log.jsonl", "a").write(json.dumps(rec) + "\n"); print(name, "ok" if img else "NO IMAGE", rec["seconds"], rec["usage"])
