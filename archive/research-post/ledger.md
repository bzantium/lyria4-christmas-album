# Review ledger

> 2026-12-17: the work done on the early-access model before launch (the Korean test song r8 and
> its takes, E1 to E3, the probes and the genre rounds) was removed from the tree; the repo keeps
> only `lyria-4` work. Mentions below are history and point at files no longer in the tree.

| id | stage | kind | sev | where | claim | verified | action | status |
|---|---|---|---|---|---|---|---|---|
| P1-1 | plan | experiment | high | body | H3/promise scored by map presence; e6 (the final) came back unmapped but only partly changed | yes | three-case H3 scored from audio on 0-20 s; e6 x3, lines-by-time x2 run | done (brief, plan, bench/followup_edits.sh) |
| P1-2 | plan | experiment | medium | repo | regen ceiling is sqrt(2) by construction; no control for re-render vs leak | yes | no-op x2 run (0.19, 0.20); drop regen ceiling; edge-distance plot in repo | done (no-op), edge plot open |
| P1-3 | plan | experiment | medium | repo | drift accumulates along the chain | yes | r8 vs final on untouched spans, one sentence | done (results.md E1-drift: 0.23 after three mapped edits, 0.62 after unmapped e6) |
| P1-4 | plan | experiment | medium | repo | nothing checks the pronunciation fix | yes | 불터 count in sheets + owner's ear on final | dropped (E2-3: the pronunciation section left the post) |
| P1-5 | plan | text | medium | repo | H2 rule not operational | yes | rules written into plan.md | done |
| P1-6 | plan | scope | medium | repo | multilingual and lyric work in repo, nothing parked | yes | notes.md parked; archive before public | done (notes) |
| P1-7 | plan | figure | low | repo | rel.diff explodes on near-silent parent windows | unverified | normalize by both windows; shade GENERATE | sym measure in bench/takes.py; figure open |
| P1-8 | plan | scope | low | repo | duet repeats serve no sentence | unverified | keep only if "Add a second voice" uses k of 3 | dropped (E2-3: the Korean duet section left the post; repeats stay in results.md E3) |
| P1-9 | plan | scope | low | repo | E5 transcribes everything | unverified | folded into E2 | done |
| P1-10 | plan | scope | low | repo | two metrics | unverified | RMS primary, log-mel check | done |
| E2-1 | experiments | experiment | high | body | "lays an instrument over existing sections" is confounded with an edited parent (11 of 12 layer requests); r2-crowns (layer, fresh parent) kept its map | yes | E6: layer-only on fresh xm5, lyrics-only on edited al6-bridge, rule in plan.md | done (E6 run, round 2: both cells kept the map; rule branch "neither"; docs/results.md E6) |
| E2-2 | experiments | text | high | body | promise counts (10 of 11, 14 of 15) trace to no file, misclass r2-crowns, mix denominators, score map presence (al4-extend2) | yes | layer label file, parent_is_edit, AUTO:album_2x2 with case (a) as success; brief requoted | done (results/album_layer.tsv, analysis/summary.py, docs/results.md E5, docs/brief.md); post quotes at draft |
| E2-3 | experiments | scope | high | body | structure and serves still follow the Korean chain, not the album | yes | structure rebuilt on album takes; E2/E3 to repo; P1-4, P1-8 dropped | done (docs/brief.md, docs/plan.md, ledger) |
| E2-4 | experiments | experiment | medium | repo | no-op level borrowed from the early-access model; no lyria-4 no-op | yes | E7: one lyria-4 no-op on xm5, re-score E5 (b) | done (E7 run, round 2: lyria-4 no-op 0.234, E5 counts unchanged; docs/results.md E7) |
| E2-5 | experiments | text | medium | repo | E5 copy_fit clause, set after the runs, is the only reason the overture edits count as (a) | yes | E5 on the E1/E3 copy_rel rule; overture as "kept, level-shifted" | done (analysis/summary.py album_case, docs/results.md E5) |
| E2-6 | experiments | scope | low | repo | ~50 free genre-exploration takes unplanned, unparked; batch_idol.sh in scripts | unverified | parked entry, script to archive/, E4 note | done (docs/notes.md, archive/batch_idol.sh, docs/results.md E4) |
| E2-7 | experiments | code | low | repo | H3 bound is the whole-song no-op level compared with first20; unmapped-untouched not labelled | unverified | state the whole-song level is on purpose; label "b, 0-20 s untouched" | done (analysis/summary.py, docs/results.md E3; x-e6-1) |
| E2-8 | experiments | text | low | repo | brief P1 call counts stale against E4 | unverified | P1 marked earlier snapshot; Limits quotes E4 only | done (docs/brief.md, docs/plan.md) |
| E2-9 | experiments | scope | low | repo | Gemini-as-judge scripts have no serves entry | unverified | list as demo tooling, quote no scores | done (docs/demo/tooling.md) |
| E3-1 | experiments | text | high | body | promise and twist row still name the layer as the cause and call E6 open; E6 closed "neither" (layer on edited parent 1 of 11 mapped, layer on fresh 2 of 2, non-layer on edited 4 of 5) | yes | rewrite promise and twist under the "neither" branch; drop "Open (E6)"; owner OK on the wording | done (owner 2026-12-16: new promise in docs/brief.md "Owner direction"; the layer cause is gone from the post, the missing map becomes a tip, counts by cell stay in docs/results.md) |
| E3-2 | experiments | text | medium | repo | unmapped takes scored by whole_rel incl. the asked-for windows; "lightly redrawn" vs no-op not like for like | yes | rel outside the named part; reword the cost of losing the map | done (AUTO:outside_named, results/album_named.tsv, docs/results.md E6/E7: seconds-placed 3 measured, kept part 0.33 to 1.58; section-named not split, no section times on file) |
| E3-3 | experiments | code | medium | repo | case (a) says nothing about how much the map kept; r2-crowns 0.41 COPY, xm8-lyrics 0.18 | yes | copy_share column; E5 note | done (analysis/summary.py copy_share; AUTO:album, AUTO:round2; docs/results.md E5) |
| E3-4 | experiments | scope | medium | repo | x-lines-al6's unrequested Bridge EDIT span carried as a draft note | yes | park it; drop from draft notes | done (docs/notes.md parked entry) |
| E3-5 | experiments | experiment | low | repo | E6 n=1 per cell while the same request can flip its map | yes | state n=1 and the flips; no calls | done (docs/results.md E6 "can keep the map", x-e3-3 and x-e6-3 named) |
| E3-6 | experiments | experiment | low | repo | case (a) never checks map size against the request; r2-crowns Choruses regenerated | yes | copy_share; clause wherever r2-crowns is cited | done (with E3-3; docs/results.md E5 r2-crowns clause) |
| E3-7 | experiments | scope | low | repo | close experiments; no more spend on the cause | yes | E6 closed note in plan.md; USD 0.10 for retries only | done (docs/plan.md; exp-review-2 ticked) |
| E3-8 | experiments | code | low | repo | placement() reads a target length as seconds (r2-crowns, al4-extend2) | unverified | match ranges and points only; rerun; 2x2 unchanged | done (bench/locality.py; rerun wsl-2026-12-16, album_2x2 unchanged) |
| E3-9 | experiments | scope | low | repo | E1 and E3 serves still point at body sections that left the post | unverified | E1 repo (figure from E5), E3 repo only | done (docs/plan.md) |
| E3-10 | experiments | scope | low | repo | twist sized at 250 words for a cause it can't name | unverified | cut to 150 to 180 words | done (docs/brief.md structure, 180) |
| D4-1 | draft | text | medium | body | r3-clock cited as placed by the clock; its 3:12-3:29 is past the 2:59 end; no map | yes | credit the named outro line, drop the seconds, add no map + checked by ear and transcript | done (post: Fix a line) |
| D4-2 | draft | text | medium | body | hook, TL;DR, habit 1 promise a map; 9 of 12 final tracks came from unmapped edits | yes | 'usually', 'on a fresh take', point to habit 3; widen limit; say Pizza bells had no map | done (post: hook, TL;DR, habits 1 and 3, genre section) |
| D4-3 | draft | text | medium | body | 'one change per request' rests on one pair; 'or a music box' has no take | yes | narrow to the pair as advice; drop music box; note in results.md | done (post: 'Split big changes'; docs/results.md E5 note) |
| D4-4 | draft | text | medium | body | Omni Flash blamed for a push-in the prompt offered | yes | 'some clips drifted into a slow push-in' | done (post: The album page; docs/demo/blockers.md K2) |
| D4-5 | draft | text | medium | body | 'What's still not right' repeats caveats and ends the post on faults | yes | cut, one sentence in the close | done (post: section cut) |
| D4-6 | draft | scope | medium | body | missing map said three times; kept-is-close and key change twice | yes | map only as habit 3; cut limits | done (post: genre pointer, limits gone) |
| D4-7 | draft | code | medium | repo | README is the unfilled template | yes | write README with Reproduce; link #reproduce | done (README.md, pyproject.toml, post closing link) |
| D4-8 | draft | text | low | body | 'four short EDIT spans' are 40% of the song | unverified | drop 'short', say about 40% | done (post, figure alt) |
| D4-9 | draft | text | low | body | GENERATE never defined | unverified | one clause at the map | done (post) |
| D4-10 | draft | figure | low | body | longer-ending clip labeled '3:00' after the missed key change; join has no clip | unverified | clip the 2:14 join | done (analysis/clips.py join; keychange clip removed) |
| D4-11 | draft | text | low | body | narration before TL;DR; mastering is not an edit habit | unverified | move narration after TL;DR; mastering to album page | done (post; four habits) |
| D4-12 | draft | text | low | body | two headings copied from the Seoul post | unverified | rename from content; tell the owner | done (one cut, one renamed); owner note at Gate B |
| D4-13 | draft | figure | low | repo | image_alt says twelve windows, crop shows nine; palette close to last cover | unverified | fix alt; palette and crop to Gate B | done (alt); palette open for Gate B |
| D4-14 | draft | scope | low | repo | 'how I checked' brings back the Korean test bed | unverified | cut test-song sentence; E2 repo only | done (post, docs/plan.md) |
| D4-15 | draft | scope | low | repo | plan.md E5/E6 serve the removed twist | unverified | E6 repo only closed; E5 to Fix a line and habit 3 | done (docs/plan.md) |
| R5-1 | repo | publish | high | repo | home path, tailnet host name and IP in tree and history; secret scan blind to them | yes | placeholders, localhost binds, scan patterns; history rewrite for the owner | done in tree (c15b067); history rewrite waits for the owner |
| R5-2 | repo | reproduce | high | repo | README gen.py commands fail: google-genai not in pyproject, plain python, docstring says the early-access model | yes | gen group, uv run --group gen, lyria-4 default | done (c15b067) |
| R5-3 | repo | provenance | high | repo | 'about 33 minutes' and 'under five dollars' trace to no row in docs/results.md | yes | AUTO:album_length from master.json, usd column on AUTO:calls | done (c15b067) |
| R5-4 | repo | publish | medium | repo | ~43 files over 5 MB, .git 1.5 GB; WAVs, loops, hub PNGs; duplicate and stale WAVs | yes | release asset, delete duplicates, history rewrite | tree done: trim PR #1 deleted the WAVs, stale files and replaced loops (1018 MB); art/*.png and video/*.mp4 (29 files, 166 MB) moved to the album-v1 release, fetched by scripts/fetch_media.sh; WAVs gitignored. Open: the history rewrite (owner) |
| R5-5 | repo | code | medium | repo | tests run the template example, not takes/locality/case rule | yes | real tests; drop summary.example; example.py to trim | done (c15b067); bench/example.py in the trim |
| R5-6 | repo | code | medium | repo | stale masters, Korean pages and script pairs tracked; empty known_issues; master.py says -1 dBTP | yes | known_issues, script provenance note, docstring; deletions to trim | done where no file moves (c15b067); deletions in trim PR #1 |
| R5-7 | repo | provenance | low | repo | E8 keycheck outside the run, librosa not installable | unverified | keycheck group, command in E8, marked outside run tag | done (c15b067) |
| R5-8 | repo | publish | low | repo | Geist and Literata fonts shipped without license | unverified | demo/fonts/OFL.txt, References line | done (c15b067) |
| R6-1 | repo | readme | medium | repo | README gives no measured value; Reproduce names no number to check | yes | headline under the figure; table and values in Reproduce | done (5efddb1) |
| R6-2 | repo | readme | medium | repo | known_issues says an unmapped edit's kept part stays close; E5/E6 measured 0.47 and 1.58 | yes | reword to the outside_named numbers | done (5efddb1) |
| R6-3 | repo | code | medium | repo | notes.md keeps the template QUESTION entry and a duplicate heading | yes | delete; archive notes.md in the trim | done (5efddb1); file to archive/ in the trim |
| R6-4 | repo | reproduce | medium | repo | bench call scripts use .venv python without the gen group and exit 0 on failure | yes | uv run --group gen; name failed calls, exit 1; gen.py exit code | done (5efddb1) |
| R6-5 | repo | provenance | medium | repo | no code makes bells.wav; the audio upload lives in a probe defaulting to the EAP model | yes | scripts/bells.py (same bytes), gen.py --audio, README lines | done (5efddb1) |
| R6-6 | repo | publish | medium | repo | early-access model ID named across tree and history; no record it may be published | yes | owner confirms; else rename and add to the R5-1 rewrite | needs approval (Gate B) |
| R6-7 | repo | code | low | repo | no step makes the album MP3s | unverified | README encode line (byte-identical) | done (5efddb1) |
| R6-8 | repo | readme | low | repo | README has no tests or layout | unverified | Layout and Development sections | done (5efddb1) |
| R6-9 | repo | code | low | repo | the batch that made the ten first takes is not in the tree | unverified | bench/album_first_takes.sh replays the logged prompts | done (5efddb1) |
| R6-10 | repo | provenance | low | body | post's Pizza bullet lists the bells before the new ending | unverified | reorder to edit order | done (post ea6d525) |
| R6-11 | repo | readme | low | repo | track 1's chain skips al0-overture and r4-overture-b-nodip | unverified | full chain | done (5efddb1) |
| R6-12 | repo | code | low | repo | template leftovers in pyproject.toml and plots.py | unverified | drop comment, docstring, unused tsv() | done (5efddb1) |
| R6-13 | repo | publish | low | repo | private preview URL in docs/journal.md and three commits | unverified | `<preview>` in the tree; history with R5-1 if the owner wants | done in tree (5efddb1); history waits for the owner |
| R6-14 | repo | publish | low | repo | LICENSE says YEAR | unverified | 2026 | done (5efddb1) |
| R6-15 | repo | code | low | repo | R5 decision line trips the secret scan (1 working-tree hit) and misstates history count | unverified | reword, rerun scan: tree 0 | done (5efddb1) |
