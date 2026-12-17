# Brief (album page demo)

- **Idea:** an interactive page for the 12-track Lyria 4 Christmas album "Twelve Edits of Christmas": one print of a snowy building, each window a song.
- **Platform and access:** Lyria 4 (`lyria-4`, GA 2026-12-15) made the music; Nano Banana 3 (`gemini-nano-banana-3`) made the print and scenes; Gemini Omni Flash (`gemini-omni-1.2-flash`, v1beta) made the window loops. The page itself is static HTML/JS (no API calls at view time). Key in `~/.zshrc` (GEMINI_API_KEY), never printed.
- **Audience:** readers of the 12/23 blog post (bzantium.github.io), mostly on phones from LinkedIn; developers curious what Lyria 4 can do.
- **Pitch:** "A whole Christmas album made and finished with Lyria 4 edits: open a window, hear its song."
- **Why this platform:** Lyria 4 time-ranged edits (fix a line, add bells, extend with a key change) finished every track without regenerating; Omni Flash animates the same print style with a locked camera; Nano Banana 3 keeps one style and a recurring cat across 14 images and gives aligned closed/open variants.
- **What comparable products are used for:** Google Santa Tracker (village map, each house a mini-experience), Christmas Experiments "House" (one building, rooms as entries), UNIT9 Telekom advent calendar (doors reveal daily content), Windows of New York (grid of windows as an index), Önnu Jónu Son (print-shop risograph look).
- **What the research changed:** hub became a single straight-on facade (not a map); print/riso style with a recurring ginger cat; windows as the track index; ambient loops instead of narrative clips.
- **Scenario (story beats):**
  1. Land: a night print of a building with twelve dark windows, the title, "Play the album". Understood in 5 s.
  2. Tap a window: it lights, its song starts, the window flies into a framed moving scene with sung lyrics.
  3. Keep listening: the album walks window to window (intro runs gapless into track 2, 1.5 s between others).
  4. Payoff: all twelve windows lit, "Merry Christmas"; credits say how it was made.
- **Success criteria:**
  - S1: first view (desktop 1440x900 and phone 390x844) shows the whole building, title and a play control without scrolling on desktop; nothing overflows horizontally on phone.
  - S2: tapping any window starts that track and shows its loop video, title and lyrics; the window stays lit after reload.
  - S3: the highlighted lyric line matches the sung line within about 0.5 s.
  - S4: every loop video repeats without a visible jump (frame-difference score at the seam under 8 on the 96x54 grayscale metric of scripts/loop_point.py).
  - S5: play-all advances 1 to 12; 1 to 2 has no gap; others 1.5 s.
  - S6: phone: while playing, the scene and current lyric stay visible as the building and list scroll.
  - S7: keyboard and reduced-motion work; no middots or em dashes; palette and type come from the print, not the default Claude look (owner rule).
- **Deliverables:** the page (demo/), copied to blog `demos/lyria4-christmas-album/` for the 12/23 post.
- **Confidentiality terms:** none now (Lyria 4 and Omni Flash are launched; EAP participation may be mentioned).
- **Budget:** images USD 2 (spent about 1.54), video USD 10 (spent 9.74), music USD 5 (spent about 4.60). Remaining paid budget is small; this run's work is code and local media edits only.
- **Non-goals:** new songs, new paid video, accounts or comments, analytics.
- **Repo:** lyria4-one-song locally, to be `lyria4-christmas-album` (private) with the post.
- **Going public:** not yet (blog demo merges on the morning of 12/23).

## Gate A

- **Approved:** 2026-12-16 in conversation, before this skill was invoked: facade B as hub, per-track loop videos (USD 10), images (USD 2), final versions only, outro track. Owner then asked (12/16) for no Claude look and a better-than-full-screen video view, and invoked this skill to improve the demo further.
- **Budget cap:** the remaining amounts above; no new paid generation without asking.
- **Deliverables:** the page.
