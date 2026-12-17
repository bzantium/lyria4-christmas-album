# Known issues

What still does not come out right, and the workaround where there is one. Platform blockers met
while building the album page are in [archive/research-post/demo/blockers.md](../archive/research-post/demo/blockers.md).

- **A sheet can claim a change the audio lacks.** r2-pizza-a asked for a whole-step key change on
  the last Chorus; the song sheet says it modulates, the audio stays in the same key in every
  window (docs/results.md E8). Workaround: listen to (or check) every edit against its request;
  ask again in a fresh edit if a change is missing.
- **Some edits come back without a map.** An edit of a take that is itself an edit sometimes
  returns no `chunk_mask` and re-renders the whole song (docs/results.md E5, E6). Then the part
  you asked to keep can move as much as the part you asked to change, or more: in the two Pizza
  Christmas takes that could be split, the kept part moved `rel` 0.47 (r5-pizza, the album track,
  against 0.24 for the changed part) and 1.58 (r4-pizza, which came back 39 s shorter than its
  parent), both above the 0.234 a change-nothing `lyria-4` edit gives (docs/results.md,
  AUTO:outside_named and AUTO:album_bound). Workaround: make big changes on a fresh take, where
  maps come back (E5, E6), name the part by lines, seconds or sections, check the result by ear,
  and go back to the parent take if too much moved.
- **Track 1's MP3 has an older name than its master.** `scripts/master.py` writes
  `final/album/01-intro-holiday-bells.wav` (as `final/album/master.json` lists it), while the album
  page plays the same master as `final/album/01-holiday-bells.mp3`. The WAV masters are not kept in
  the repo; `scripts/master.py` rebuilds them from `takes/`.
