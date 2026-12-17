# Journal

> 2026-12-17: the work done on the early-access model before launch (the Korean test song r8 and
> its takes, E1 to E3, the probes and the genre rounds) was removed from the tree; the repo keeps
> only `lyria-4` work. Mentions below are history and point at files no longer in the tree.

## Round 1: Phase 1, step plan-review, 2026-12-15

- **Ran:** probes P1-P4; E2/E3 generations ahead of Gate A (14 + 7 free early-access calls), because the free model retires about 2026-12-16 03:00 KST and these calls cost nothing.
- **Compute:** 21 early-access calls (free), about 25 Gemini transcription calls (cents).
- **Review:** 10 gaps confirmed (1 high, 5 medium, 4 low), 1 refuted.
- **Decisions:** H3 restated as three cases scored from audio (P1-1); no-op control replaces the regen ceiling (P1-2); multilingual and lyric threads parked (P1-6); duet repeats kept, used only if a sentence needs them (P1-8).
- **Next:** Gate A.

## 2026-12-16 Christmas round (lyria-4)

Owner: English pop, Christmas. 10 calls on lyria-4 (USD 1.00 of a 4.00 cap). zsh arrays are 1-based, so the theme list shifted by one: xm1 ran with no theme, xm2-xm10 got themes 1-9, the voicemail ballad did not run.

## 2026-12-16 Album round 2

Owner raised the cap to USD 5.00 and asked for Christmas sounds that fit each genre. Round 2 = one edit per track (lyric fixes plus a genre-fit Christmas texture in intro and choruses); Pizza split into two steps (option B). Owner on length: songs need not stop at 3:00; up to about 4:00 is fine when it sounds more natural ("최대 4분 정도까지도 괜찮을 듯"). Apply in later prompts that touch endings.

## 2026-12-16 Phase 2, step exp-review-1 (prep)
Brief brought up to date with the owner's decisions: twelve tracks (intro and outro added), album title, approved repo name lyria4-christmas-album, album page in demo/ with its own research-demo state in docs/demo/, Lyria 4 launched so EAP terms lapsed, owner style rules. Owner asked to run the post through the research-post workflow (run.js).
Next: exp-review-1 via workflows/run.js.

## 2026-12-16 Phase 2, step exp-review-1 (round 1: run and read)

- **Ran:** `RUN_TAG=wsl-2026-12-16 bash scripts/run_all.sh` (commit cc2803a): bench/locality.py (E1, E3, E5: 2 drift + 1 floor + 55 pairs), bench/repeats.py (E2), bench/calls.py (E4). Analysis only, on the takes already made.
- **Compute:** 0 Lyria calls this round. 6 Gemini 3.1 Pro transcriptions (r8e1, x-e1-1..5; a few cents; r8e1.lines.json overwritten by the rerun). Lyria 4 spend so far, from takes/log.jsonl: 46 calls, USD 4.60 of the USD 5.00 cap. Media budgets (art, video) are not touched by this round.
- **Read:**
  - H1 holds. COPY windows rel 0.13 to 0.15 on the chain, under the no-op edits (0.185, 0.197), far from EDIT/GENERATE (0.45 to 1.16) and fresh regenerations (1.39, 1.42); MP3 re-encode floor 0.05. `copy_fit` equals `copy_rel`: COPY is a re-render, not a level change. Drift (P1-3): r8 vs e3 on untouched windows 0.23 after three mapped edits; r8 vs e6 0.62 (e6 came back unmapped).
  - H2 holds: 5 of 5 repeats give the same two EDIT spans as e1 and land both lines (sheet and transcript, CER 0 to 0.077).
  - H3 holds on the Korean song: every mapped request is (a) (8 of 8); the pronunciation requests that name a word wherever it is sung came back unmapped 7 of 8 times, 6 (b) and r8e4 (c) (0 to 20 s rel 1.44, a full re-generation); one e1-duet repeat (x-e3-3) lost its map and is (b).
  - H3 does not hold on the album as stated. Of 25 album requests that name lines or seconds, 10 came back without a map, all (b) (whole-song rel 0.21 to 0.58). Reading the requests: 10 of the 11 that add a layer (sleigh bells, celesta, glockenspiel, music box) over existing sections came back unmapped (r2-train is the exception); placed requests that add no layer over existing sections (new intros, outros and endings included) got a map 14 of 15 times (r3-clock, a by-seconds lyric fix in the outro, did not). That sharpens the promise: what loses the map is a layer across sections, not only an unplaced request. The layer reading is mine, from the request text; the counts trace to results/album.tsv.
  - Kink: the three overture edits from al0-overture have COPY rel 0.31 to 0.42, but after one gain per span only 0.06 to 0.07 (gain 0.59 to 0.70, a 3 to 4.6 dB drop). The copied bell riff came back nearly sample-close at a lower level. Explained (level change); does not touch a headline sentence. Parked, not chased.
  - E4: lyria-4 46 of 46 calls ok, 25.7 to 43.1 s (median about 34 s); the early-access model 84 of 89 ok: 2 connection resets, 2 recitation blocks, 1 "uploads with vocals are not allowed".
- **Decision:** the promise sentence "when the request names the lines or the seconds, Lyria returns a map" needs narrowing (a changed promise): asked the owner through the orchestrator.
- **Next:** experiment review round E1 (exp-review-1), with the owner's answer on the promise.

## 2026-12-16 Phase 2, step exp-review-1 (owner answer on the promise)

- **Owner:** "진행해줘": approved the narrowed promise as proposed. Placed edits come back with a map and the rest stays about as close as a no-op; unplaced requests and layers added over existing sections come back with no map and the whole song is lightly redrawn.
- **Changed:** docs/brief.md promise and the H3 reading note. Cap unchanged (USD 4.60 of 5.00 spent on Lyria 4); plan unchanged, no new runs.
- **Status:** round 1 runs are done and read. Nothing else to run this round.
- **Next:** experiment review round 2 (docs/reviews/E2), run by the orchestrator.

## Round E2: Phase 2, step exp-review-1 (review and act), 2026-12-16

- **Ran:** no new calls. Re-ran the table pipeline (`uv run python analysis/summary.py results/raw/wsl-2026-12-16`) after the scoring fixes; pipeline tests pass.
- **Compute:** 0 Lyria calls (USD 4.60 of 5.00 spent). Round 2 plans E6 (2 calls) and E7 (1 call): USD 0.30, total 4.90, USD 0.10 left for one retry.
- **Review:** 9 gaps (3 high, 2 medium, 4 low), 0 refuted; saved in docs/reviews/E2/ with decisions.md.
- **Decisions:**
  - E2-1: the layer reading is confounded with edited parents (11 of 12 layer requests). E6 breaks it with one layer-only edit on fresh xm5 and one lyrics-only edit on edited al6-bridge; rule written in plan.md before the calls. A chain-depth result would change the promise and stops for the owner. Within the cap, so no approval asked.
  - E2-2: layer labels now live in results/album_layer.tsv; AUTO:album_2x2 counts case (a), not map presence. Requoted: layer requests 2 of 12 (a), 10 lost the map; other placed requests 16 of 21 (a), 1 lost the map, 4 mapped but not (a). The round-1 journal counts (10 of 11, 14 of 15) are superseded.
  - E2-3: structure rebuilt on the album (al2-lines, al4-extend, al7-intro, al9-duet, al6-bridge, the r2-* layer twist, al3-remix); the Korean chain is the repo test bed with one sentence in the post. P1-4 and P1-8 dropped.
  - E2-4: E7 gives the album its own lyria-4 no-op level (one call, not two, for cap slack).
  - E2-5: E5 now uses the E1/E3 copy_rel rule; the overture edits are "kept, level-shifted".
  - E2-6 to E2-9: genre exploration parked and its script archived, the H3 bound documented and x-e6-1 labelled "b, 0-20 s untouched", the brief's P1 marked as a snapshot, Gemini-as-judge scripts listed as demo tooling (docs/demo/tooling.md).
  - Main claim not false: H1 holds on both songs; the promise's direction holds, only its stated cause is open.
- **Done rule:** E2-1 (high, body) is open and E6/E7 fit the cap, so round 2 is needed; exp-review-2 stays open.
- **Next:** round 2: run E6 then E7 on lyria-4 (log to takes/log.jsonl), add their pairs to bench/locality.py, rerun the pipeline, apply the E6 rule.

## 2026-12-16 Phase 2, step exp-review-2 (round 2: run and read)

- **Ran:** `bash bench/round2_e6_e7.sh` (3 lyria-4 calls, all ok, 34.6 to 38.8 s): x-layer-xm5 (E6, layer only on fresh xm5), x-lines-al6 (E6, r2-snow's two line changes on al6-bridge without its sound), x-noop-xm5 (E7). Pairs added to bench/locality.py as E6-layer, E6-lines, E7-noop (x- takes kept out of E5). Then `RUN_TAG=wsl-2026-12-16 bash scripts/run_all.sh`; new tables AUTO:round2 and AUTO:album_bound; pipeline tests pass.
- **Compute:** 3 lyria-4 calls, USD 0.30. Lyria 4 total 49 calls, USD 4.90 of the USD 5.00 cap. No Gemini transcription.
- **Read:**
  - E6: both cells kept the map and both are (a) (COPY rel 0.152 layer-only on fresh xm5, 0.115 lines-only on edited al6-bridge, under 0.197). By the rule fixed in plan.md, the branch is "both keep": the post names neither the layer nor the edited parent alone as the cause; it says layer requests on edited parents lost the map (10 of 11) and cites r2-crowns and the E6 takes as the cases that don't fit. No chain-depth result, so no changed promise and no question. The cleanest pair: r2-snow and x-lines-al6 share parent and line changes; only r2-snow added a layer, and only it lost the map. One call per cell, so the post words it as cases, not a rate.
  - Surprise (first level): x-lines-al6's map has a second EDIT span over the Bridge (1:54 to 2:12, rel 0.28) that the request did not ask for; its sheet re-describes the parent's own edit. An edit of an edit can redo the parent's edit inside the map. Not chased further; candidate one-line note for the draft.
  - E7: the lyria-4 no-op came back with no map (sheet: is_unchanged_lyrics) and whole_rel 0.234, 0-20 s 0.249, above the early-access no-op level 0.197. E5 counts are the same under either level (18 a, 3 kept level-shifted); only r2-lights (0.212) falls under the lyria-4 level among the unmapped edits. The promise's "about as close as a no-op" holds on the album's own model too: COPY windows 0.10 to 0.16 sit under both levels.
  - Main claim not false: H1 holds on lyria-4: all 7 COPY spans of the two new mapped takes sit at 0.107 to 0.160, under both no-op levels.
- **Next:** experiment review round E3 (exp-review-2), run by the orchestrator.

## Round E3: Phase 2, step exp-review-2 (review and act), 2026-12-16

- **Ran:** no new Lyria calls. Fixed `placement()` in bench/locality.py, added `copy_share` and the `outside_named` table to analysis/summary.py (ranges in results/album_named.tsv), then `RUN_TAG=wsl-2026-12-16 bash scripts/run_all.sh`; pipeline tests pass. AUTO:album_2x2 counts unchanged.
- **Compute:** 0 Lyria calls (USD 4.90 of 5.00 spent, 49 calls). USD 0.10 held only to retry a failed call. No Gemini calls.
- **Review:** 10 gaps (1 high, 3 medium, 6 low), 0 refuted; saved in docs/reviews/E3/ with decisions.md.
- **Decisions:**
  - E3-1: E6 closed under the "neither" branch; brief.md now gives the counts by cell (layer on edited parent 1 of 11 kept a map, layer on fresh 2 of 2, non-layer on edited 4 of 5) and a proposed promise and twist wording ("a new instrument layer on a song that was already an edit"). This changes the promise, so it waits for the owner's OK (ledger: needs approval).
  - E3-2: measured what the files allow. For the three unmapped edits placed by seconds, the part they asked to keep moved as far or further than the part they asked to change (r5-pizza 0.47 vs 0.24; r4-pizza 1.58, 39 s shorter than its parent; r3-clock 0.33). Section-named edits can't be split: the Gemini transcript timestamps run past the audio's end. So losing the map costs at least a change-nothing re-render; the proposed wording says exactly that.
  - E3-3, E3-6: copy_share column; xm8-lyrics (0.18), r2-train (0.37) and r2-crowns (0.41) rewrote most of the song inside an accurate map, each because the request named every Chorus. r2-crowns now cited with the clause that its Choruses came back as GENERATE.
  - E3-4: the x-lines-al6 Bridge EDIT span is parked in docs/notes.md, off the draft notes.
  - E3-5: no repeat of E6 (USD 0.40 over the cap and the post words E6 as cases either way); results.md says each cell "can keep the map" and names the flips.
  - E3-7 to E3-10: E6 closed in plan.md, placement regex fixed, E1/E3 serves moved to the repo, twist row cut to 180 words.
  - Main claim not false: H1 holds on both models; only the cause the promise names changes, and that wording goes to the owner.
- **Done rule:** no open high gap left in the repo; E3-1 (high, body) waits only for the owner's OK on wording, not for a run. Two experiment rounds are done, so Phase 2 ends here; open items go to Gate B.
- **Next:** owner's OK on the proposed promise wording (docs/brief.md), then draft-review-1 (Phase 3).

## Round E3: Phase 2, step exp-review-2 (owner answer), 2026-12-16

- **Owner answer:** "뭔가 더 임팩트있고 홍보하는 느낌으로 글을 써줬으면 좋겠어. 뭔가 비판적인 느낌보다는 저번 서울의 하루 글처럼". Applied as the "Owner direction, 2026-12-16" section of docs/brief.md, which supersedes the promise, narrative style, structure and titles, and counts as the owner's approval of that promise. The round-E3 proposed wording is marked superseded.
- **Effect on gaps:** E3-1 (high, body) closed: the post no longer names a cause for the missing map; it becomes a tip ("name the place and add a new layer to a fresh take"). Locality and map results (E5 to E7, cell counts 1 of 11, 2 of 2, 4 of 5) stay in docs/results.md behind one "how I checked" link. No other gap changes.
- **Compute:** no calls. Lyria 4 USD 4.90 of 5.00; cap and plan unchanged.
- **Main claim:** not false; H1 (COPY windows stay near the no-op level) is what backs "edit instead of regenerate".
- **Next:** Phase 3, draft-review-1, written to the new structure in docs/brief.md.

## Round D (write): Phase 3, step draft-review-1 (draft written), 2026-12-16

- **Post branch:** `post/lyria4-song-edits` in its own worktree, <home>/project/bzantium.github.io-lyria (from origin/main 8c8c84e). Draft: `_posts/2026-12-23-lyria4-christmas-album.md` (slug = repo name), date 2026-12-23 09:00 +0900, commit 5e094fe on the branch.
- **Written to:** the "Owner direction, 2026-12-16" section of docs/brief.md (showcase build story like the Seoul post). Sections: opening with the album page, Ten songs from ten prompts, Fix a line keep the take (code, request, map, figure, one "how I checked" line linking the repo), Christmas in every genre, A longer ending for "Pizza Christmas", A new intro a duet and a singalong, A bell riff and a music box, Five habits, The album page, What's still not right, What this opens up. About 2,600 words.
- **Media:** `analysis/plots.py` edit_maps (light/dark; chunk_mask of seven album edits from takes/*.md), `analysis/clips.py` (ten 14 to 24 s clips, loudness-matched, before and after), `analysis/cover.py` three candidates on docs/figures/covers.png: A the album print cropped 16:9 (picked, cover.jpg), B tape reels with one spliced piece (evergreen), C the real al2-lines waveform with its EDIT spans in gold (red). No words on any. B and C kept in img/posts/20261223/ for Gate B.
- **Album page in the blog:** demo/ copied to demos/lyria4-christmas-album/ (index.html tracks.json audio video img fonts), `#test` hook and layout-shift probe removed, grep for tailnet, /home/ and docs/ paths clean, inline script parses. Entry added to _data/demos.json (repo link points at the not yet pushed private repo).
- **Found while verifying (pass 1):** the Pizza Christmas "key change up a whole step" is in Lyria's sheet but not in the audio: `analysis/keycheck.py` (librosa chroma, no calls) finds a best shift of 0 in every 8 s window after the Bridge in r2-pizza-a, r3-pizza and r5-pizza (docs/results.md E8, results/keycheck.tsv). The post no longer claims a key change (section renamed; named in "What's still not right"), and demo/tracks.json (repo and blog copy) now says "a horn break, a new verse and a last chorus". The owner direction in docs/brief.md still lists "a key change" among the edits: for Gate B.
- **Other claim fixes in pass 1:** "every mapped edit looks like this" softened to "most" (xm8-lyrics, r2-train, r2-crowns rewrote most of the song inside a map); outro "first 1:10" (unverified) now "cut down to 1:10"; no pixel-exact claim for the print pair; Omni Flash loop contents not described beyond the video's own scene. Re-made intro "no gap" checked: lowest 0.25 s level in 2 to 22 s is -33.7 dBFS (al7-intro-remake) against digital silence at 0:12 in al7-intro.
- **Verify:** the Python snippet ran with `interactions.create` stubbed (no paid call; USD 0.10 left is for retries): same call shape as scripts/gen.py, which made all 49 lyria-4 takes. External links resolve (EBU R 128 now via Wikipedia; tech.ebu.ch returns 403). The repo link resolves only after Phase 4 pushes it.
- **For the reviewers:** the motive and authorship lines ("I learned the edit API during early access...", "I directed the album...; coding agents wrote and ran the pipeline", "I wanted every song to sound like Christmas in its own genre") follow the Seoul post and the journal but were not confirmed in the owner's words (F2). Blog-post's pass 3 (fresh readers on the rendered page) is left to the orchestrator's cover loop. Cost appears once in the close ("under five dollars of calls at USD 0.10 a song", 46 album calls, USD 4.60).
- **Compute:** no Lyria calls (USD 4.90 of 5.00); no Gemini calls.
- **Next:** draft review D (review.js, stage draft) on the draft above.

## Round D4: Phase 3, step draft-review-1 (review acted on), 2026-12-16

- **Review:** 15 gaps (0 high / 7 medium / 8 low), 0 refuted; saved in docs/reviews/D4/review.json, one decision per gap in docs/reviews/D4/decisions.md, ledger D4-1 to D4-15.
- **Post (commit 34dd4d1 on post/lyria4-song-edits):** map promise now "usually" / "on a fresh take", with the missing map said once, as habit 3; r3-clock credited to naming the outro line (wrong 3:12-3:29 dropped, no map, checked by ear and transcript); "One change per request" narrowed to "Split big changes" as advice; "or a music box" dropped; Omni Flash push-in reworded (the prompt offered it); "What's still not right" cut to one closing sentence; "What this opens up" renamed "A song you keep working on"; GENERATE defined; "short" EDIT spans fixed (about 40%); narration moved after the TL;DR; mastering moved to "The album page" (four habits); test-song sentence cut; image_alt no longer counts windows; keychange clip replaced by a 2:04-2:24 join clip from r2-pizza-a (quarter-second RMS shows no dip at 2:14, so "no gap", not "seamless").
- **Repo:** README written (figure, track and edit-chain table, Reproduce); pyproject name and uv.lock; analysis/clips.py join clip; docs/results.md E5 note that "Split big changes" rests on one pair (r2-crowns, al4-extend and E6 named); docs/plan.md E2 and E6 repo only, E5 serves updated; docs/demo/blockers.md K2 corrected.
- **For Gate B:** cover palette close to the previous post's and the nine-window crop (D4-13, candidates B and C kept); headings not reused from the Seoul post because structure.md allows only "Further reading" and "Try it yourself" (D4-12); the brief's owner direction still lists "a key change" (pass 1 note).
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **Decision on draft-review-2:** (c). No experiment gap came back, so nothing returns to Phase 2 and exp-review-2 stays ticked. All seven medium gaps are fixed in this round and none is open, so draft-review-2 is skipped; the eight lows are done or carried to Gate B. Read the draft once for its line: the point holds in one sentence (Lyria 4 edits the song it made, so an album can be finished by fixing takes), and every section moves it forward (prompts, fix a line, genre layers, a longer ending, new intro and voices, intro and outro, habits, the page, the close).
- **Next:** cover-loop (fresh readers on the rendered page).

## Round F1: Phase 3, step cover-loop (fresh reader 1), 2026-12-16

- **Reader:** reads straight through, remembered point is the promise, cover does not carry it; tone read as a field report rather than the showcase the owner asked for. Saved in docs/reviews/F1/reader.json, changes and what was left in docs/reviews/F1/notes.md.
- **Post (commit 62b9ab4 on post/lyria4-song-edits):** caveats and side checks cut or moved into the tips (kept-means-rerendered, loudness numbers, no-map notes, raw map notation), price in the opening, concrete close, one CTA. Figure retitled "Where Lyria remade each song", row "New ending" (analysis/plots.py).
- **Preview:** `<preview>` (private preview deployment)
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **Next:** a new fresh reader (F2) on the rebuilt page; cover-loop not ticked.

## Round F2: Phase 3, step cover-loop (fresh reader 2), 2026-12-16

- **Reader:** reads straight through, remembered point is the promise, cover does not carry "edit". Lost at the dense chunk_mask paragraph, the unexplained second Clocking Out edit, the unresolved track 7 line, the layers tip, the audio upload and the figure source path; skimmed the genre list and album-page side checks. Saved in docs/reviews/F2/reader.json, changes and what was left in docs/reviews/F2/notes.md.
- **Post (commit f66f08f on post/lyria4-song-edits):** first-person motive in the hook paragraph, chunk_mask split and simplified, chained-edit cause given, track 7 fix and Paper Crowns edit named, genre list folded into a sentence, key change aside and layers tip cut (Three tips), zoom and loudness sentences cut, per-call price dropped from the close. Figure note no longer points at takes/ (analysis/plots.py).
- **Preview:** `<preview>` (private preview deployment)
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **Next:** a new fresh reader (F3) on the rebuilt page; cover-loop not ticked.

## Round F3: Phase 3, step cover-loop (fresh reader 3, last of the loop), 2026-12-16

- **Reader:** reads straight through, remembered point is the promise, tone promotional and warm; cover does not carry "edit". Lost at the dropped-word sentence, the unnamed figure rows, "the other way on purpose" and the "one to three edits" count; skimmed the timestamp-heavy duet and remix paragraphs and the album-page credits. Saved in docs/reviews/F3/reader.json, changes and what was left in docs/reviews/F3/notes.md.
- **Post (commit b644069 on post/lyria4-song-edits):** dropped word and line named, bells placed in the second Clocking Out edit (count of one to three checked against the README chain table and kept), figure rows named by song (analysis/plots.py), whole-song remix said plainly, tips line de-duplicated, failed-prepend clip and "despite the prompt" cut for the owner's promotional ask, duet and singalong timestamps and the lyric-timing sentence cut.
- **Preview:** `<preview>` (private preview deployment)
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **cover-loop ticked** (F1, F2, F3; three readers, the cap). **Left for Gate B:** (1) the cover does not show editing, crops to nine of twelve windows, and its navy and cream palette is close to the Seoul cover; candidates B and C kept in img/posts/20261223/ (D4-13); (2) the brief's owner direction still lists "a key change", which the audio does not have (E8); (3) the motive and authorship lines are not in the owner's words (F2 of D, F1 and F3 readers asked for a stronger motive); (4) the Pizza "whole song GENERATE" wall and the crypto-line quote kept as wall plus fix, for the owner to cut if still too critical; (5) headings not reused from the Seoul post (D4-12).
- **Next:** repo-review (Phase 4).

## Round R5 (prep): Phase 4, step repo-review (push, README, media, secret scan), 2026-12-16

- **Push:** pushed (GitHub warned on the WAVs over 50 MB, no file over 100 MB) to private GitHub repo https://github.com/bzantium/lyria4-christmas-album (name = post slug, which the post already links); local folder stays <home>/project/lyria4-one-song. Branch master, remote `origin`.
- **README:** opening rewritten in the owner's promotional direction (album first, "no track is a first take", under five dollars of calls, listen link before the post link), figure alt text now the one analysis/plots.py prints, models named under References. Sections follow research-repo references/readme.md.
- **Media regenerated from scripts:** analysis/plots.py (edit_maps light and dark), analysis/cover.py (candidates A, B, C and covers.png), analysis/clips.py: all byte-identical to the committed files; blog copies of edit_maps, cover-b, cover-c and the nine post clips are byte-identical; cover.jpg is the JPEG of candidate A (mean pixel difference 3.1 of 255). intro-prepend.mp3 is still made by clips.py but no longer used by the post.
- **Pipeline:** `RUN_TAG=wsl-2026-12-16 bash scripts/run_all.sh` reran clean; only git_sha and time fields changed in results/raw, every number and AUTO table identical, so the rerun was discarded. `uv run pytest`: 3 passed.
- **Secret scan:** `bash scripts/check_secrets.sh`: 0 history hits, 0 working-tree hits (gitleaks not installed). Other publish findings for the repo review: home paths only in state files (docs/journal.md, docs/reviews/D4 and P1 json); the tailnet host name in docs/demo/design.md and docs/demo/reviews/B1/result.json (state and demo notes, for the trim); twelve mastered WAVs of 20 to 63 MB in final/album and about 540 MB of takes audio in history (repo about 1.4 GB), against publish.md's ~5 MB rule: a history rewrite or release-asset move waits for the owner.
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **Next:** repo review round R5 (research-repo review.js, fix mode, post = <home>/project/bzantium.github.io-lyria/_posts/2026-12-23-lyria4-christmas-album.md).

## Round R5: Phase 4, step repo-review (review round 1 of 2, fix mode), 2026-12-16

- **Review:** research-repo review.js, four lenses plus skeptics; 3 high, 3 medium, 2 low, all confirmed or cheap. Saved in docs/reviews/R5/review.json (private strings as placeholders), decisions in docs/reviews/R5/decisions.md, ledger R5-1 to R5-8.
- **Fixed (c15b067):** private paths, host name and IP out of the tree and the scan taught to find them; `gen` and `keycheck` dependency groups with working README commands; album length and Lyria cost as AUTO rows in docs/results.md (33.2 min, USD 4.90), so the README and post figures trace; tests on the real measures and rules (7 passed); known_issues filled, script provenance, master.py docstring, font license.
- **Waiting for the owner or the trim:** history rewrite for the private strings (R5-1); WAVs, loops and large PNGs to a release asset and history shrink, duplicate and stale WAVs, site/album.html, final/naeil-diet*, bench/example.py (R5-4, R5-5, R5-6).
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **Next:** repo review round R6 (second and last repo round).

## Round R6: Phase 4, step repo-review (review round 2 of 2, fix mode, last repo round), 2026-12-16

- **Review:** research-repo review.js, four lenses plus skeptics; 0 high, 6 medium (all confirmed), 9 low. Saved in docs/reviews/R6/review.json (preview host and scan patterns as placeholders), decisions in docs/reviews/R6/decisions.md, ledger R6-1 to R6-15.
- **Fixed (5efddb1):** README headline (22 of 35 edits mapped, kept spans at rel 0.10 to 0.16 under the 0.197 no-op) and the values Reproduce should give; known_issues matches E5/E6 on unmapped edits; bench call scripts run with the gen group, name failed calls and exit 1, gen.py exits 1 on failure and takes --audio; scripts/bells.py rebuilds the bell riff byte for byte; bench/album_first_takes.sh replays the first prompts; MP3 encode line (byte-identical), Layout, Development, track 1 chain; notes.md placeholder, LICENSE year, template leftovers, preview URL, scan-tripping decision line. Post (ea6d525 on post/lyria4-song-edits): Pizza Christmas bullet in edit order.
- **Checks:** `uv run pytest` 7 passed; analysis/plots.py figures byte-identical; check_secrets.sh working tree 0 hits, history 33 (for the rewrite).
- **Left for Gate B (owner):** R6-6 whether the early-access model ID may be published (else rename plus the rewrite); R5-1 and R6-13 history rewrite; R5-4 large media to a release asset; trim deletions (R5-5, R5-6, notes.md to archive/).
- **Compute:** no calls (Lyria USD 4.90 of 5.00).
- **Next:** blog-pr (repo rounds done: R5, R6).

## Round blog-pr: Phase 4, steps preview, blog-pr, announce, 2026-12-16

- **Preview (step 2):** the branch built locally with `--future` and checked with Chrome (playwright) in light and dark at 1280 px and at phone width (390 px, mobile emulation): page width 390, nothing overflows except code blocks, which scroll inside their box; cover, edit-map figure (both themes), the nine clips and the window loop load; every image, clip and video path in the post exists; the two external links return 200. Screenshots in docs/reviews/blog-pr/. The PR's Preview workflow deployed the branch to its unlisted preview URL (in the PR's run summary).
- **Blog PR (step 3):** https://github.com/bzantium/bzantium.github.io/pull/106 (branch post/lyria4-song-edits, not merged). Pre-publish checklist: no FINAL markers, no middots or em dashes, the verification-word grep is 14 across a 2,700-word post, date 2026-12-23 09:00 +0900. One /code-review run (medium): six findings, all fixed (blog 1117a9b, repo demo/index.html 949c678): demos list links the post only once it is built; album page share card with absolute og:image and og:url; GoatCounter; no error when play is tapped before tracks.json loads (and a message if it fails); Space leaves focused buttons alone and n/p ignore modifier keys; play/pause in the gap after a track starts the next one. Checked in the browser (no page errors; early tap ignored; Space in the gap moves to the next track the same way the natural transition does).
- **Announce (step 4):** LinkedIn draft in docs/announce.md, promotional and story-shaped, one number, links with ?ref=linkedin. No X draft: the owner stopped X announcements on 2026-12-14.
- **Owner's tone ask:** "뭔가 더 임팩트있고 홍보하는 느낌으로 ... 저번 서울의 하루 글처럼" is already the brief's owner direction and drove F1 to F3; this call did not rewrite the post text, so the trim stays valid.
- **Merge timing:** the album page goes live on merge; merge on the morning of 2026-12-23. Cover candidates B and C still sit in img/posts/20261223/ for the owner's pick.
- **Compute:** no calls (Lyria USD 4.90 of 5.00).

## Round trim: Phase 4, step trim (research-repo references/trim.md), 2026-12-16

- **Table:** docs/trim.md (commit 7bc7be0 on branch `trim`, before any deletion): 738 tracked files, 1640.2 MB before; 497 kept in place (618.5 MB), 46 moved to archive/research-post/ (3.4 MB), 195 deleted (1018.4 MB). The big cuts: the fourteen WAV masters (644 MB, rebuilt by scripts/master.py), 130 exploration takes from before the album (237 MB), the replaced Omni Flash loops (85 MB), the dropped advent-calendar art (29 MB), site/ and final/naeil-diet* (R5-6), the Phase 0 probes, bench/example.py, scripts/unzoom.py and page.py, the unused intro-prepend clip (and its line in analysis/clips.py).
- **Reference trace:** the post links into the repo only at `#reproduce`; which takes the pipeline reads came from an strace of run_all.sh, plots.py, clips.py, master.py, cover.py and pytest (150 take files opened); no deleted file is among them. Which raw loops fed demo/video was read from the demo/video timestamps (loop, loop2, loop3 per window).
- **Applied:** README "What's here" map (post section, script, files) and Layout; links to the archived demo blockers in README and docs/known_issues.md; three prose paths in docs/results.md to archive/research-post/; the known issue about stale album files now says which name track 1 has and that the WAVs are rebuilt.
- **Verify:** `uv run pytest -q` 7 passed; `bash scripts/check_secrets.sh` working tree none, history hits remain (for the rewrite, R5-1); `RUN_TAG=trimcheck bash scripts/run_all.sh` on the trimmed tree exit 0 with every TSV the same apart from the run tag (rerun discarded); `analysis/summary.py results/raw/wsl-2026-12-16` regenerates docs/results.md with no diff beyond the three path edits; plots.py and clips.py byte-identical; README links resolve on the branch, `#reproduce` is a heading.
- **Left for the owner:** the cover candidates B and C (kept until the pick, then delete here and in the blog); moving art/, video/ and the MP3s to a release asset and the history rewrite (R5-1, R5-4); merging this PR.
- **Trim PR:** https://github.com/bzantium/lyria4-christmas-album/pull/1 (branch `trim`, not merged; the merge is the owner's call before going public). Gate B carries the table.
- **Next:** gate-b (the Gate B report).

## Gate B report, 2026-12-16: Phase 4, step gate-b

- **Sent:** the Gate B report (Korean) to the owner through the orchestrator: blog PR https://github.com/bzantium/bzantium.github.io/pull/106 (open, Build and Preview green), private repo https://github.com/bzantium/lyria4-christmas-album with trim PR #1 (open), preview deployment (post and album page both return 200), cover candidates A (in the post), B and C (img/posts/20261223/), round history P1, E2, E3, D4, F1 to F3, R5, R6, compute against the caps, open items and the LinkedIn draft (docs/announce.md; no X draft by the owner's rule).
- **Compute:** Lyria USD 4.90 of 5.00 (49 lyria-4 calls, docs/results.md AUTO:calls); images about USD 1.64 of 2.00; Omni Flash video USD 9.74 of 10.00 (docs/demo/journal.md, docs/demo/brief.md).
- **Waiting for the owner:** cover pick (D4-13); R6-6 whether the early-access model ID may stay in the repo; history rewrite (R5-1, R6-13) and large media to a release asset (R5-4); merging trim PR #1; going public; merging the blog PR on the morning of 2026-12-23; posting the LinkedIn draft. Text questions: the "key change" in the owner direction that the audio lacks (E8), motive and authorship lines not in the owner's words, the Pizza "whole song GENERATE" passage kept as wall plus fix.
- **Next:** nothing until the owner answers; repo-public stays unticked.

## 2026-12-17 lyria-4 only (owner decision)

- **Owner:** the public repo is about `lyria-4` only, since every piece in the album and the post was made with it. The early-access work is removed from the tree, not renamed (renaming would falsify the data). History still holds it; a rewrite is the owner's call.
- **Removed:** 192 take files (every early-access take plus the riff uploaded to it), 89 rows of takes/log.jsonl, 38 raw result files (E1 to E3 pairs, the drifts, the E2 repeats and their log, the early-access calls record; floor_r8.json became floor_xm5.json), bench/repeats.py, bench/repeat_edits.sh, bench/followup_edits.sh, archive/batch_idol.sh, the locality and upload probes, final/naeil-diet*, the Korean lyric drafts and docs/brief-song.md.
- **Changed:** E5 scores against the lyria-4 no-op (E7, 0.234) only; the MP3 re-encode floor is measured on xm5 (0.052, was 0.050 on r8). Album tables unchanged: 18 case (a), 3 kept level-shifted; 12 unmapped edits over the level (13 over the old 0.197). README: "return this exact song" 0.234 (was 0.197); the fresh-take reference (1.39 to 1.42, early-access only) is replaced by the two album edits that remade the whole song (1.33 to 1.43).
- **Post:** every claim still traces to lyria-4 material (album edits, E4 lyria-4 calls, track lengths).

