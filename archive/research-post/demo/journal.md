# Journal

## 2026-12-16 Phase 0-1 (intake, design): recorded after the fact
Design was settled with the owner in conversation (facade B, loop videos, budgets). Wrote brief, design, blockers so reviewers can work. design-review skipped: the page already exists; the first review is a build review.
Next: build review B1 on the v4 page.

## 2026-12-16 Phase 2 build-1 (review B1 and fixes)
Review B1: 14 gaps kept, 2 refuted (docs/demo/reviews/B1/result.json). Fixed 13, dropped 1 (ledger).
Spend: Gemini Flash re-timing and spot checks, about 100 short calls (cents); no image, video or music spend.
Criteria:
- S1 pass: 1440x900, 1280x720, 768 and 500 wide screenshots; no horizontal overflow (scrollWidth <= innerWidth).
- S2 pass (headless): track loads its video, title, lyrics, edits; lit state persists outside test mode.
- S3 pass by spot check: 30 random lines, 8 s clips, 29 within 0.5 s (one at -4.0 on track 3, clip edge). Old timings: 22 of 28 checkable within 0.5 s, 3 lines unplayable or past the end.
- S4 pass: seams 0.84 to 1.31 (limit 8), `loop_point.py --seam`.
- S5 not checkable headless (no audio clock); code path reviewed; owner check on phone.
- S6 pass: phone sticky card (video, title, current lyric) about 370 px of 900.
- S7 pass: no middots or em dashes in index.html or tracks.json; reduced motion skips the fly and the snow motion.
Next: build-2 review only if the owner's phone check finds problems; otherwise polish review P3 and Gate B.

## 2026-12-16 Phase 2 build-2 (owner feedback: more Christmas, no jumping when a song starts)
Owner: background should feel more like Christmas; the screen moves around when the video turns on.
Cause of the jump: starting a track toggled display on the header, lede, CTA and scene card (and on phones inserted the card above the building), so everything reflowed.
Fix: one constant layout. The scene card exists from the first paint (poster of window 1 with the play button on it), header and panel keep fixed heights (title one line, about 2 lines, lyrics and edits fixed boxes); on phones the card only switches to sticky, which keeps its space.
Check: layout-shift entries after 1.2 s and the top of the print and the card before and after starting track 5: CLS 0, moved 0 px at 1440x900, 1280x720, 500x900.
Christmas: a string of red, gold and cream bulbs swagging across the top (twinkle, off with reduced motion), page-wide light snow, and a print-style snowy town strip (Nano Banana 3, 2 images at 2K, about USD 0.10; art/bg-town-a.png used) fixed along the bottom, dimmed, page colors moved toward the print's indigo sky. Images now about USD 1.64 of 2.
Short screens: compact panel under 940 px and 760 px viewport height; the panel fits above the player bar down to 713 px viewport (1366x768 is 12 px under the bar).
Next: owner phone check; then polish review and Gate B.
