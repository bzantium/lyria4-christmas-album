# Experiment plan

> 2026-12-17: the work done on the early-access model before launch (the Korean test song r8 and
> its takes, E1 to E3, the probes and the genre rounds) was removed from the tree; the repo keeps
> only `lyria-4` work. Mentions below are history and point at files no longer in the tree.

| id | question (hypothesis) | serves | where | thread | setup | metric | repeats | calls | status |
|---|---|---|---|---|---|---|---:|---:|---|
| E1 | H1: does audio outside the map stay? | repo: the Korean test bed (round E3; the "What stays the same" figure is drawn from E5 album pairs) | repo | T1 | chain r8 -> e1 -> e2 -> e3 -> e6; floor: MP3 re-encode (0.05); reference: no-op edit x2 (0.19, 0.20); r8 vs final on spans no map touched | per 0.5 s relative RMS, normalized by both windows (GENERATE spans shaded, no value); log-mel once as a check | chain 1x, no-op 2 | 2 | done (round 1, wsl-2026-12-16) |
| E2 | H2: is a placed edit repeatable? | repo only (round D4: the test-song sentence left the post) | repo | T1 | e1 two-line edit on r8 x5 | map stable = each EDIT span within 1 s of e1's; landed = the new line appears in both the Lyria sheet and a Gemini transcript (CER under 0.2) | 5 | 5 | done (round 1, wsl-2026-12-16) |
| E3 | H3: three cases by how the request is placed | repo only: H3 cases on the Korean test bed (round E3: the twist clause dropped; the album has its own unplaced case, al3-remix, and its own no-op, E7) | repo | T2 | on e3: e4 wording x3 (+e4), e6 wording x3 (+e6), lines-by-time x2, final-chorus-by-time x1; duet x3 on e2 | case (a)/(b)/(c) from audio on 0-20 s per H3; map present; 불터 in sheet; owner by ear on the final | see setup | 9 | done (round 1, wsl-2026-12-16) |
| E4 | call cost and failures | "Limits" one sentence | repo | T3 | takes/log.jsonl | latency, failures, recitation blocks | all | 0 | done (round 1, wsl-2026-12-16) |
| E5 | Gate A: do H1 and H3 hold on the album (lyria-4)? | "Fix a line, keep the take" (map, kept-is-close line), habit 3 "Add new layers to a fresh take" | body | T1, T2 | every lyria-4 edit in takes/log.jsonl against its parent (35 pairs, no new calls) | E1 measures; mapped: (a) if COPY rel at or under no-op (E1/E3 rule since round E2; fit-only passes reported as "kept, level-shifted"); unmapped: whole-song rel; layer and parent_is_edit in AUTO:album_2x2 | 1 | 0 | done (round 1, wsl-2026-12-16) |
| E6 | Round E2 (E2-1): is the map lost because of the layer or because the parent is an edit? | repo only: closed (round D4; the twist section left the post) | body | T2 | lyria-4, 2 calls: (1) layer only on fresh xm5: "keep everything, add sleigh bells on the off-beats in every Chorus", no lyric change; (2) lyrics only by lines on edited al6-bridge: two line changes, no sound change | map present; case per E5 | 1 per cell | 2 | done (round 2, wsl-2026-12-16): both mapped, both (a); docs/results.md E6 |
| E7 | Round E2 (E2-4): the album's own no-op level on lyria-4 | repo: E5's untouched bound; "about as close as change nothing" | repo | T1 | lyria-4, 1 call: "return this exact song" on xm5 | map present, whole_rel, first20_rel, COPY rel | 1 | 1 | done (round 2, wsl-2026-12-16): no map, whole_rel 0.234; docs/results.md E7 |

Decision rules are fixed above before analysis. The pronunciation check by ear (P1-4) was dropped in round E2: the
Korean sections left the post. Early-access calls: 21 for E2/E3 (all free,
before 2026-12-16 03:00 KST); the full count was in docs/results.md E4 until the early-access rows were removed on 2026-12-17.
Lyria-4: USD 4.60 of the USD 5.00 cap spent before round 2; E6 and E7 added USD 0.30 (4.90 spent, 49 calls).

E6 decision rule (fixed before the calls): if (1) keeps its map and (2) loses it, the promise
names chain depth (edit of an edit), not layers: a changed promise, so ask the owner. If (1)
loses its map and (2) keeps it, keep the layer wording. Otherwise (both keep or both lose) the
post names neither as the cause: it says layer requests on edited parents lost the map and
cites r2-crowns and the E6 takes as the cases that don't fit.

E6 closed (round E3, 2026-12-16) under the "neither" branch: both cells kept the map. The post
names no cause; it says the map was lost when a layer was asked of a song that was already an
edit (1 of 11 kept a map there, against 2 of 2 layer requests on fresh parents and 4 of 5
non-layer requests on edited parents), with the takes as cases, not a rate. No more Lyria calls
are planned for this thread or this post. The USD 0.10 left under the cap is held only to retry
a failed call.
