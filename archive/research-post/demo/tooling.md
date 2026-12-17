# Demo tooling (not measurements)

These scripts helped pick and fix takes for the album page. They ask Gemini to listen and judge,
so their output is opinion, not a measurement: none of their scores go into docs/results.md, and
the post quotes none of them (at most one sentence that Gemini listening reviews guided the fix
round). Music quality scores are out of scope in docs/brief.md.

- `scripts/xmas_feel.py`: rates how Christmassy a take sounds, 1 to 10.
- `scripts/ab_xmas.py`: asks which instruments take B added over take A.
- `scripts/review_track.py`, `bench/review_album.sh`, `bench/review_album_retry.sh`: producer-style reviews of each track.
- `scripts/spotcheck_lyrics.py`: spot checks of lyric timing.

## Which script made the shipped assets

Some scripts come in pairs from two rounds; the album page ships the second round.

- `scripts/art.py` made the first round (`art/cover-*`, `art/door-*`; the `art/log.jsonl` entries
  that have a `seconds` field), not used on the page. `scripts/art2.py` made the later entries
  (facades, `still-05`, `still2-*`, `bg-town-*`) in the risograph and woodblock style the page
  ships. The two `hub-*` entries have no `refs` field: they came from a one-off edit call on the
  chosen facade that was not kept as a script.
- `scripts/unzoom2.py` (measured zoom curve) fixed the loops that drifted into a push-in;
  `scripts/unzoom.py` (linear zoom) was the first try, not used (docs/demo/design.md, K2 in
  docs/demo/blockers.md).
