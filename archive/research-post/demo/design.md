# Design

## Components
| component | job | serves (beat / criterion) | platform feature used |
|---|---|---|---|
| demo/index.html | layout, player, window hub, scene card, lyrics, edit notes, snow | beats 1-4, S1-S7 | none at view time |
| demo/tracks.json | per-track title, about, edits (what Lyria changed), sung lines [t, text] from 30 s chunked transcripts (scripts/retime.py), window box %, scene, video | S2, S3 | lyrics from Gemini transcripts of Lyria output |
| demo/img/hub-closed.webp, hub-open.webp | aligned closed/open prints; open crops reveal lit windows | beats 1-2 | Nano Banana 3 edit + 4K upscale |
| demo/video/NN.mp4 | 3.6-7.5 s muted loops, cut at best-matching frames | beat 2, S4 | Omni Flash (locked camera), local ffmpeg |
| demo/audio/NN.mp3 | mastered album tracks | beats 2-3 | Lyria 4 |
| ../scripts/loop_point.py, unzoom2.py | find loop points, undo push-in | S4 | local |

## Secrets and data flow
No secrets in the page. Generation scripts read GEMINI_API_KEY from env only.

## Trust boundaries
Static files only; tracks.json is first-party. Titles and lyrics are set with textContent.

## Failure modes
Autoplay blocked (play happens on a user tap); video slow on mobile (poster image shows first); localStorage unavailable (reads and writes are wrapped; count resets, page still works); tab hidden (rAF stops, so the 1-to-2 handoff falls back to the ended event with no gap timer).

## Milestones
M0 done (old advent page) -> v3 full-screen scenes -> v4 night palette + scene card (current).

## Safe checks
- `python3 ../scripts/serve.py` is already running on port 8797; open http://localhost:8797/demo/, `#test5` lights 8 windows and plays track 5.
- Headless Chrome screenshots: `google-chrome --headless=new --screenshot=... --window-size=W,H URL` (one instance at a time).
- From the repo root: `node -e` parse of the inline script; `.venv/bin/python scripts/loop_point.py --seam demo/video/*.mp4` (S4 metric, last vs first frame, pass under 8).
- `#testN@S` (e.g. `#test6@60`) plays track N from S seconds, lights 8 windows in memory only (never saved), and writes layout metrics to `body[data-m]` after 4 s (`--dump-dom`). Headless Chrome here has no audio clock, so playback timing (S3, S5) can't be checked headless.
- No paid API calls.

## Copy to the blog
Copy only `index.html tracks.json audio/ video/ img/ fonts/` to `demos/lyria4-christmas-album/`, then `grep -rn -e ts.net -e /home/ -e docs/` in the copy must print nothing. Run docs live in `docs/demo/`, outside the site folder.
