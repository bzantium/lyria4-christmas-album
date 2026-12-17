# Trim

Phase 4, step trim (research-repo references/trim.md), 2026-12-16, on the final post text of
bzantium/bzantium.github.io PR #106. Nothing here applies to master until the owner merges this PR.
Large files stay in history until the history rewrite the publish check asks for (R5-1, R5-4).

| path | decision | reason | files | size |
|---|---|---|---:|---:|
| takes/ exploration takes before the album (b*, k*, s*, c*, m*, o*, y*, r1-r10 but r8, r8-jp, r8-mx, r8e5, u-riff-*, r4-overture-b-short), audio and sheets | delete | earlier songs, genre and upload tries; no post number, figure, clip or README row uses them (strace of run_all, plots, clips, master, cover, pytest) | 130 | 237.1 MB |
| takes/notes.json | delete | Korean genre notes for the exploration takes | 1 | 9 kB |
| takes/ album, control and r8 chain takes: audio, song sheets, log.jsonl, transcripts, reviews, retime | keep | every README chain row, docs/results.md E1 to E8, the figure, the post clips and master.py read these; sheets and reviews are the record behind each edit | 243 | 330.0 MB |
| final/album/*.wav (14 files) | delete | 24-bit masters rebuilt by scripts/master.py from takes/; the album page and the post use the MP3s; includes the stale 01-holiday-bells.wav duplicate (R5-5) | 14 | 644.0 MB |
| final/album/12-three-am-tape-instrumental.mp3 | delete | earlier tracklist, not on the album (known_issues) | 1 | 4.2 MB |
| final/album/*.mp3 (12) and master.json | keep | the album as the page plays it; master.json lists the twelve masters | 13 | 47.8 MB |
| final/naeil-diet* | delete | the earlier Korean test song, not on the album (R5-6) | 3 | 5.2 MB |
| site/ (old listening page) and scripts/page.py | delete | superseded by demo/; R5-6 | 8 | 11.2 MB |
| archive/batch_idol.sh | delete | an unrelated batch script from another project | 1 | 4 kB |
| art/cover-1..3, door-01..12, facade-a, bg-town-b | delete | the dropped advent-calendar art round and unchosen candidates; the page uses none of them | 17 | 29.3 MB |
| art/hub-open, hub-closed, facade-b, still-05, still2-01..12, bg-town-a, log.jsonl | keep | Nano Banana 3 sources of demo/img (the print, the scenes, the town strip) and their prompts; release-asset candidates (R5-4) | 18 | 84.8 MB |
| video/loop-02..06, loop-10, loop2-03, loop2-05, test-05 | delete | Omni Flash loops replaced by a later take of the same window (loop2 or loop3), matched by the demo/video timestamps | 9 | 84.7 MB |
| video/ the twelve loops the page cut from, log.jsonl, loop_points*.txt | keep | sources of demo/video and their prompts; release-asset candidates (R5-4) | 15 | 81.4 MB |
| scripts/unzoom.py | delete | superseded by unzoom2.py | 1 | 2 kB |
| bench/example.py | delete | template leftover (R5-6) | 1 | 1 kB |
| results/probe/ locality probes and the upload probe (all but upload/bells.wav) | delete | Phase 0 probes; their numbers were superseded by E1 to E5 in docs/results.md and the post links none of them | 8 | 2.3 MB |
| results/probe/upload/bells.wav | keep | track 1's seed riff; README Reproduce and scripts/bells.py | 1 | 1.9 MB |
| docs/figures/clips/intro-prepend.mp3 | delete | no longer in the post (cut in F3); line dropped from analysis/clips.py | 1 | 0.3 MB |
| docs/figures/cover_candidate_b.png, cover_candidate_c.png, covers.png | keep (for now) | unchosen covers, but the blog PR still carries B and C for the owner's pick; delete both copies once the owner chooses | 3 | 1.2 MB |
| docs/figures/ edit maps, cover A, the post's nine clips | keep | the post's figure, cover and audio clips | 12 | 5.3 MB |
| docs/results.md, docs/known_issues.md | keep | every post and README number; never archived | 2 | 26 kB |
| docs/ state files: brief, plan, ledger, journal, notes, phase, announce, reviews/ | archive | research-post state, restored from here for an update | 28 | 3.1 MB |
| docs/demo/ (album page build state, blockers) | archive | research-demo state; README and known_issues now link the archived blockers.md | 10 | 0.2 MB |
| docs/ lyric and song notes (album-review, brief-song, lyric-craft, lyrics-*) | archive | working notes from the song and lyric rounds | 8 | 11 kB |
| results/ raw JSON, TSVs, call logs, README | keep | every AUTO table in docs/results.md traces here | 99 | 1.3 MB |
| bench/, analysis/, scripts/ (rest), tests/ | keep | the measures, call scripts, pipeline, album page and video helpers, tests | 39 | 0.1 MB |
| demo/ | keep | the album page as published on the blog | 47 | 64.1 MB |
| README.md, LICENSE, pyproject.toml, uv.lock, .gitignore | keep |  | 5 | 0.6 MB |

## Counts

| | files | size |
|---|---:|---:|
| before | 738 | 1640.2 MB |
| kept in place | 497 | 618.5 MB |
| moved to archive/research-post/ | 46 | 3.4 MB |
| deleted | 195 | 1018.4 MB |
| after (kept plus archive) | 543 | 621.9 MB |

