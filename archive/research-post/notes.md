# Notes

Working notes and plans. Not for readers; move to archive/ before the repo goes public if they
are noise.

## Parked threads

Interesting questions that don't serve this post's promise. One entry each:

### Multilingual and "cousin" versions
- **Seen so far:** r8-jp (ramen enka), r8-mx (tacos mariachi) from the same song; the owner found both dull.
- **Next experiment:** none planned.
- **Why parked:** AI singing in other languages is no longer surprising; off the edit promise.
- **Own post?** No.

### Writing Korean lyrics with an LLM
- **Seen so far:** four rounds of my lyrics rejected; Lyria-written lyrics read better (notes removed on 2026-12-17 with the early-access work).
- **Next experiment:** lyrics seeded from the owner's own sentences.
- **Why parked:** a craft question, not an API one.
- **Own post?** Maybe, as a short essay.

### Overture COPY spans come back as a level change only
- **Seen so far:** r2-overture, r3-overture-a/b against al0-overture: COPY rel 0.31 to 0.42, fit after one gain 0.06 to 0.07 (gain 0.59 to 0.70); other album COPY spans are re-renders (rel = fit, 0.10 to 0.16). results/album.tsv, case "kept, level-shifted" since round E2 (not counted as (a)).
- **Next experiment:** a no-op edit on al0-overture and on a song with no uploaded audio, compared the same way.
- **Why parked:** the post says COPY is close, which holds either way; why one song copies almost exactly is a third level.
- **Own post?** No.

### Genre exploration on the free model

- **Seen so far:** about 50 free early-access takes before launch in side genres: a boy-group round (b1-b11), an idol round (k1-k11) and the s, c, m, o, y, p and u rounds (takes/log.jsonl). Removed from the tree on 2026-12-17 with the rest of the early-access work.
- **Next experiment:** none planned.
- **Why parked:** genre range is not the edit promise; none of these takes is edited or on the album.
- **Own post?** No.


### An edit of an edit redoes the parent's edit inside the map

- **Seen so far:** x-lines-al6 (E6-lines, one call) asked al6-bridge for two second-Verse line changes only. Its map has a second EDIT span over the Bridge (1:54 to 2:12, `rel` 0.28) that the request did not ask for, and its sheet repeats the parent's own edit ("strip the bridge down"). docs/results.md E6, results/round2.tsv.
- **Next experiment:** repeat a lines-only edit on two other edited parents and check whether the parent's EDIT span shows up again in the child's map.
- **Why parked:** one call, and it does not change whether the rest stays close (x-lines-al6's COPY windows are 0.115, case a); it is a side question below E6 with no section in the post. Dropped from the draft notes in round E3.
- **Own post?** No.
