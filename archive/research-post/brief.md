# Brief

> 2026-12-17: the work done on the early-access model before launch (the Korean test song r8 and
> its takes, E1 to E3, the probes and the genre rounds) was removed from the tree; the repo keeps
> only `lyria-4` work. Mentions below are history and point at files no longer in the tree.

- **Topic:** A twelve-track Christmas album made with Lyria 4 (ten songs plus an intro and an outro), each track finished by editing it, not regenerating it. Title of the album: "Twelve Edits of Christmas".
- **Environment:** Gemini API Interactions endpoint (v1beta), an early-access model (free until it
  retires right after launch, about 2026-12-16 03:00 KST), then `lyria-4` at USD 0.10 per song;
  google-genai 3.9.0, Python 3.12, local WSL (ffmpeg, numpy). Gemini 3.1 Pro for transcription.
- **Reader:** developers and creators who have tried a text-to-music model, got a song that was
  almost right, and want to know whether they can fix the part they don't like from code.
- **Promise:** with Lyria 4 you can keep a song you like and change one part of it (two lines, a
  new verse, a second voice) through the API. When the request names the lines or the seconds
  and changes only that part, Lyria returns a map of what it touched, and the rest comes back
  about as close as a "change nothing" request does (it re-renders the song, it doesn't copy
  bytes). When the request names no place, or lays an instrument over existing sections, it comes
  back with no map and the whole song is lightly redrawn, which is what happened to my last fix.
  (Narrowed 2026-12-16 after round 1, owner approved. Counts requoted in round E2 from
  docs/results.md AUTO:album_2x2, success = case (a), a map whose COPY windows stay at the no-op
  level: of 12 placed album requests that lay an instrument over existing sections, 2 are (a)
  and 10 lost the map; of 21 other placed requests, 16 are (a), 4 got a map but are not (a)
  (three overture edits kept the riff but quieter, al4-extend2 got an all-GENERATE map) and 1
  lost the map. E6 closed in round E3 under the "neither" branch fixed in docs/plan.md: a layer
  request on a fresh parent (x-layer-xm5, like r2-crowns) and a lines-only request on an edited
  parent (x-lines-al6) both kept their map, so the post names neither cause alone. By cell: layer
  requests on edited parents 1 of 11 kept a map (r2-train); layer requests on fresh parents 2 of
  2 (r2-crowns, x-layer-xm5); non-layer requests on edited parents 4 of 5 (r3-pizza,
  r4-overture-a/b, x-lines-al6; r3-clock lost it). One call per E6 cell: cases, not a rate.)
- **Proposed promise wording (round E3; superseded 2026-12-16 by the owner direction at the end
  of this file, which the owner gave as approval of the new promise):** "... When the request names no place, or asks for a new instrument
  layer on a song that was already an edit, it came back with no map and no record of what
  changed, and the whole song moved at least as far as a change-nothing request moves it, which
  is what happened to my last fixes." Twist row renamed "When the map went missing": layer
  requests on songs that were already edits (1 of 11 kept a map), r2-snow against x-lines-al6 as
  the one clean pair, r2-crowns and x-layer-xm5 as layer requests that kept their map, al3-remix
  as the unplaced case; no cause named.
- **Main question:** when I ask Lyria 4 to change one part of a song, what else changes?
- **Prior work:**
  - Gemini API music generation docs (Lyria 3 / 3.5): https://ai.google.dev/gemini-api/docs/music-generation
    (generation from text and images; no edit chain).
  - Suno Replace Section (UI, 10 to 30 s region, since 2024-10): https://help.suno.com/en/articles/3271873 ,
    https://suno.com/release-notes/replace-section (no API, no report of what stays).
  - Song Editor guide: https://help.suno.com/en/articles/6141505
  - Vertex AI Lyria 2 docs (instrumental, recitation checking): https://docs.cloud.google.com/vertex-ai/generative-ai/docs/music/generate-music
- **What this post adds:** a whole album finished by edits through the API, the edit range Lyria
  reports (chunk_mask) checked against the audio, and where editing broke (instrument layers across
  sections, unplaced requests, a map that regenerates everything).
- **Probe results:**
  - P1 call log (earlier snapshot, before the album; current counts are docs/results.md E4 and
    the post quotes only those): 65 calls, 61 ok; 2 connection resets, 2 recitation blocks
    (one a public-domain 1939 poem); full song 24 to 63 s, median 35 s.
  - P2 locality (results/probe/locality_probe.txt): outside the reported mask the edited take
    differs from its parent by a median 11 to 16% relative RMS per 0.5 s window; inside EDIT
    regions 39 to 127%, GENERATE about 100 to 118%. Not bit-identical: COPY seems to re-decode.
    The unscoped pronunciation request (e4) came back with no mask and differs everywhere (141%).
    Changed the promise from "the rest stays identical" to "close to".
  - P3 no-op (results/probe/locality_followup.txt): "return this exact song" twice: no map,
    median rel.diff 0.19 and 0.20 over the whole song. COPY windows (0.11 to 0.16) are no
    further than that: COPY is a re-render, not a byte copy.
  - P4 lyric sheet: Lyria's own sheet for e3 writes "내일 불터" three times: the sheet records
    the slip. Later sheets show 0, but the owner still hears it in e4, so the sheet is a hint, not
    a check.
- **Narrative style:** tutorial spine (one album, one kind of edit per step) with investigation beats where an
  edit misbehaves, because the material is a single chain of edits the reader can repeat, and the
  surprises (re-decode, whole-song rewrite) are the parts worth knowing.
- **Hypotheses:**
  - H1: outside the reported mask the audio stays much closer to the parent than inside
    (false if COPY windows differ about as much as EDIT windows, or than a fresh regeneration).
  - H2: the same scoped edit request, repeated, returns the same kind of mask and lands the new
    lyric most of the time (false if under 3 of 5 repeats land it or the mask moves around).
  - H3: requests fall in three cases: (a) a map comes back and the song changes only inside it,
    (b) no map but partial change, (c) no map and the song changes throughout. Scored from the
    audio on sections with no edited words (0 to 20 s): median rel.diff at or under the no-op
    level (about 0.2) = untouched; 0.2 to 1.0 = touched; above 1.0 = rewritten. False if a
    request that names the lines or seconds lands in (b) or (c), or an unplaced one lands in (a)
    most of the time.
    Round 1 (owner approved 2026-12-16): read with the narrowed promise, the placed class
    excludes requests that add a layer over existing sections; those join the unplaced class.
- **Structure:**

  | part | section | job | words |
  |---|---|---|---:|
  | hook | The album | play the album page; twelve tracks, each finished by an edit, not a regeneration | 120 |
  | setup | Why edit | regenerating loses what you liked; one call continues the song by its interaction id | 180 |
  | step | Fix two lines | al2-lines: new lines on the old melody; the map; the call | 250 |
  | step | Add a new part | al4-extend (new verse and key change after the last Chorus), al7-intro (new intro before 0:00) | 220 |
  | step | Change one section | al9-duet (a second voice in the Bridge and last Chorus), al6-bridge | 200 |
  | twist | The bells that lost the map (rename pending the owner's OK, see the proposed wording above) | layer requests on songs that were already edits came back with no map (1 of 11 kept one); r2-snow against x-lines-al6 as the one clean pair; r2-crowns and x-layer-xm5 kept their map; al3-remix as the unplaced, rewritten case; pointer to docs/results.md for the rest; no cause named (E6 "neither") | 180 |
  | check | What stays the same | album COPY windows against the no-op level, locality figure; one sentence on the Korean test bed (E2 5 of 5) | 220 |
  | how | The code | previous_interaction_id chain | 150 |
  | close | Limits and what I'd do next | cost, failures, the recitation filter (docs/results.md E4 only) | 120 |

- **One post or a series:** one post.
- **Title candidates:** "Twelve edits of Christmas: an album finished with Lyria 4"; "Don't
  regenerate, edit: a Christmas album with Lyria 4"; "Fixing songs one part at a time with Lyria 4".
- **Cover idea:** reel-to-reel tape with one short spliced piece of a different color: the song
  kept, one part replaced. Three pictures: tape splice on an editing block; a long tape strip with
  one bright patch; a waveform printed on paper with one section cut and taped in. No words.
- **Out of scope:** comparing Lyria with Suno or Udio by ear, music quality scores, multilingual
  versions (tried, owner found them dull), the lyric-writing attempts in detail.
- **Companion repo:** working folder lyria4-one-song; name approved by the owner on 2026-12-16: `lyria4-christmas-album` (private until the owner says otherwise).
- **Album page (demo):** `demo/` in this repo (state in docs/demo/), copied to the blog as `demos/lyria4-christmas-album/` (files: index.html tracks.json audio/ video/ img/ fonts/; drop the `#test` hook). The post embeds or links it. `demos/` goes live on merge, so the blog PR merges on the morning of 2026-12-23.
- **Published:** not yet; **Announced:** not yet
- **Going public:** not yet
- **Terms:** Lyria 4 launched 2026-12-15 (`lyria-4`, GA); the earlier EAP terms ("don't post before launch") no longer bind, and mentioning early access is allowed. No employer name.
- **Owner style rules:** body stays focused on the edit story, verification goes to the repo (fewer side comparisons); no middots or em dashes in user-facing text; cover carries no words; commits and PRs carry no Claude trailer or footer.

## Gate A

- **Approved:** 2026-12-16. Owner: English pop instead of Korean ("팝송으로 가고 싶어"), Christmas
  songs, keep all ten ("앨범으로 가자, 앨범 페이지까지 만들고 12/23 공개"). The post becomes a
  ten-track Christmas album where each track carries one Lyria 4 edit; an album page on the blog
  plays all ten. Publish 2026-12-23 09:00 KST. The Korean chain (r8 -> e6) and its measurements
  stay in the repo as the first test bed; the edit-locality checks are repeated on the album.
- **Compute cap:** lyria-4 at USD 0.10 per song, at most USD 4.00 in total, raised to USD 5.00 on 2026-12-16 by the owner ("상한 5달러로 올려줘") for the
  Christmas-sound pass. Album page artwork: Gemini image generation, at most USD 2.00 (owner approved 2026-12-16, "진행해줘"), advent-calendar concept with twelve doors. Per-track loop videos: Gemini Omni Flash (gemini-omni-1.2-flash), at most USD 10.00 (owner approved 2026-12-16, "영상 예산 10달러로 진행해줘"); art direction changed to a three-ink risograph and woodblock print (facade B).

## Owner direction, 2026-12-16 (supersedes the promise, narrative style, structure and titles above)

Owner: "뭔가 더 임팩트있고 홍보하는 느낌으로 글을 써줬으면 좋겠어. 뭔가 비판적인 느낌보다는 저번 서울의 하루 글처럼". Model post: `_posts/2026-12-09-seoul-nano-banana-3.md` on the blog's main branch (`git show origin/main:_posts/2026-12-09-seoul-nano-banana-3.md`).

- **Promise (new):** with Lyria 4 you can make a whole album and finish every track by editing it instead of regenerating it: fix a line, add sleigh bells that fit the genre, extend a song with a new verse and a key change, add a duet voice or a crowd singalong, turn a song into a music-box outro. The post shows how each edit was asked for, and the few habits that make edits land (name the seconds, one change per request, add new layers to a fresh take, re-make an intro instead of prepending, master the loudness).
- **Narrative style:** showcase build story, like the Seoul post: open with the album and the page link, "I made this with Lyria 4 (early access, then launch day)", then follow the build in order, each section leaning on one Lyria 4 edit feature with a short audio example from the page. Upbeat; limits appear as practical tips, phrased as what works. A short "What's still not right" near the end (two or three items), then "What this opens up".
- **Measurements:** the locality and map results stay in the repo (docs/results.md); the post carries one short "how I checked" line and link. The missing-map finding becomes a tip ("name the place and add a new layer to a fresh take; then Lyria tells you exactly what it touched"), not a twist section.
- **Structure (new):**

  | part | section | job | words |
  |---|---|---|---:|
  | hook | (no heading) | the album page, twelve windows, made with Lyria 4; what the post covers | 200 |
  | step | Ten songs from ten prompts | the first takes, genres, lyrics | 200 |
  | step | Fix a line, keep the take | time-ranged lyric edits; the map of what changed | 250 |
  | step | Christmas in every genre | genre-fit bells, celesta, music box, choir added by edit | 250 |
  | step | Longer, and a key change | extending Pizza Christmas with a new verse | 200 |
  | step | A new intro, a duet, a singalong | re-made intro, duet voice, crowd chorus | 220 |
  | step | From song to music box | the outro from track 8 | 150 |
  | tips | Five habits for edits that land | the habits above, one paragraph each | 300 |
  | page | The album page | Nano Banana 3 print, Omni Flash window loops, built in a day | 180 |
  | close | What's still not right / What this opens up | 2-3 limits as tips; what editing makes possible | 200 |

- **Title candidates (new):** "Twelve Edits of Christmas: An Album Made with Lyria 4"; "A Christmas Album, Finished by Editing, with Lyria 4"; "Don't Regenerate, Edit: Twelve Christmas Songs with Lyria 4".
- **Cover idea:** keep "no words"; the album's own print world (the night building with lit windows) is a strong candidate, alongside the tape-splice ideas.

### Owner addition, 2026-12-16: show the whole Google stack

Owner: "데모 페이지 만들 때 썼던 거 추가로 gemini 동영상 기술 이런것도 언급해주면 좋을 듯? 구글 제품 홍보하는 느낌의 글이니까". The post presents the album as made end to end with Google models, each named where it did its job:

- **Lyria 4** (`lyria-4`): every song and every edit (the core of the post).
- **Gemini Omni Flash** (`gemini-omni-1.2-flash`, Interactions API, v1beta): turned each window's still into a moving scene (image in, 8 s 720p clip out) in the same print style, with a locked camera so the loops repeat cleanly; about USD 0.07 per second of video.
- **Nano Banana 3** (`gemini-nano-banana-3`): the risograph and woodblock print of the building, its curtained and lit versions edited to stay aligned window for window, a 4K upscale, twelve scenes with the same ginger cat, and the snowy town along the page bottom.
- **Gemini** (3.x Pro and Flash, audio understanding): transcribed what was actually sung, timed every lyric line for the page in 30 s chunks, and listened to takes as a second pair of ears (A/B checks that the added bells were audible).
- The "The album page" section grows to about 250 words to cover Omni Flash and Nano Banana 3; the hook names all four in one sentence; "What this opens up" can mention that the whole pipeline is API calls a reader can repeat.
- Costs, when given, stay short and upbeat (whole album under USD 5 of Lyria calls).

## Gate B answers, 2026-12-16

- **Cover:** A (the night building with lit windows), the one already in the post. Candidates B and C removed from the blog branch (aead2a1).
