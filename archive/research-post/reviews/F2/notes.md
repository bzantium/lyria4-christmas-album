# F2: fresh reader 2 on the rendered page

Verdict: reads straight through, remembered point is the promise (edit the take, keep the rest,
with a map). Cover does not carry "edit" (rides on the title). Lost at six spots, skimmed at the
genre list and the album-page side checks; small hedges worked against the promotional tone.

## Changed (post commit f66f08f on post/lyria4-song-edits; repo analysis/plots.py)

- Motive: the "no track is a first take" paragraph is now in the author's situation ("My first
  takes were good songs, each with a line or a sound I wanted changed..."), taken from the facts
  already in the post; the later "first takes were good songs" sentence cut so it is not said twice.
- chunk_mask: split into a definition (COPY kept, EDIT redone on the old material, GENERATE new
  music) and a short reading of the Clocking Out map. Raw map notation, the 40% figure and the
  per-section sheet quote cut (in the repo).
- "Edits chain": the cause is given (the first edit dropped the word *here*, takes/al2-lines.review.json;
  r2-clock asked for the line in full and swapped three more lines, takes/log.jsonl).
- Track 7 named ("Christmas On Screen"); its crypto line's fix shown in the remix paragraph
  (r2-screen request: "Got a little something hidden in your stocking toe").
- Paper Crowns: one clause on its edit (two lines, chimes, a gentler ending; r2-crowns request).
- Genre bullet list folded into one sentence before the one clip.
- Pizza: the "(key change stayed on paper)" aside cut; the quoted request now elides the key
  change clause with "..." (full request in takes/log.jsonl), so the post neither claims nor
  dwells on it.
- Tips: "Add new layers early" cut (the no-map caveat was unsupported in the body and clashed with
  the body's order); heading now "Three tips"; tip 1 says the map "usually" lines up.
- Bell riff: "sent as an audio part next to the text of the request" (results/probe/upload/upload_probe.py).
- Album page: zoom-drift script and ffmpeg loudness sentences cut.
- Close: "USD 0.10 a call" dropped (the cost stays as "under five dollars").
- Figure note: "Source: the song sheet Lyria returned with each edit" instead of takes/<take>.md;
  re-rendered light and dark, copied to img/posts/20261223/.

## Left, and why

- Cover does not show editing: candidates B and C are kept for Gate B (D4-13); the owner picks.
- The lyric-timing sentence (Gemini transcripts) kept: it describes a feature of the page, one clause.
- The key change: elided rather than retold. The brief's owner direction still lists "a key change";
  already flagged for Gate B (D4 pass 1 note).
