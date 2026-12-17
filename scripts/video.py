"""Loop video from a still with Gemini Omni Flash: video.py NAME STILL "PROMPT" [SECONDS] -> video/NAME.mp4, log in video/log.jsonl"""
import sys, json, time, base64, pathlib
from google import genai
c = genai.Client(http_options={"api_version": "v1beta", "timeout": 900_000})
name, still, prompt = sys.argv[1], sys.argv[2], sys.argv[3]; secs = sys.argv[4] if len(sys.argv) > 4 else "8"
LOOK = ("Keep the exact illustration style of the image: a three-ink risograph and woodblock print with paper grain, flat shapes and "
        "the same palette; it must stay a moving print, never photorealistic, never 3D. Gentle, slow, minimal motion, a fixed camera "
        "or a very slow push-in. The last frame should match the first so the clip loops seamlessly. No text. No dialogue.")
t = time.time()
it = c.interactions.create(model="gemini-omni-1.2-flash",
    input=[{"type": "image", "data": base64.b64encode(pathlib.Path(still).read_bytes()).decode(), "mime_type": "image/png"},
           {"type": "text", "text": prompt + " " + LOOK}],
    response_format={"duration": f"{secs}s"})
v = it.output_video
data = base64.b64decode(v.data) if getattr(v, "data", None) else None
if data is None and getattr(v, "uri", None):
    fid = v.uri.split("/")[-1]
    while c.files.get(name=f"files/{fid}").state.name != "ACTIVE": time.sleep(3)
    data = c.files.download(file=f"files/{fid}")
pathlib.Path(f"video/{name}.mp4").write_bytes(data)
u = getattr(it, "usage", None)
rec = {"name": name, "still": still, "prompt": prompt, "seconds_req": secs, "secs": round(time.time() - t, 1), "id": it.id,
       "usage": u.model_dump() if hasattr(u, "model_dump") else str(u)}
open("video/log.jsonl", "a").write(json.dumps(rec, default=str) + "\n"); print(name, "ok", rec["secs"], "s")
