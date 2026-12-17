# Twelve Edits of Christmas: a Christmas album made by editing Lyria 4 takes

A twelve-track Christmas album (ten original songs, an intro and an outro, about 33 minutes) made
with Google's music model Lyria 4 for under five dollars of calls, and **no track is a first take**.
Each song was finished by editing the take Lyria had already made (`previous_interaction_id`):
lyric lines rewritten, genre-fit sleigh bells, a new verse, a duet voice, a crowd on the last
chorus. Listen at
[bzantium.github.io/demos/lyria4-christmas-album](https://bzantium.github.io/demos/lyria4-christmas-album/);
the story of each edit is in [the blog post](https://bzantium.github.io/posts/lyria4-christmas-album/).

This repo holds every request, every take's song sheet, the scripts that made and mastered the
album, the album page, and the checks behind the post. It is not a library: the scripts are the
ones that made this album, kept so each step can be re-run or read.

## Results at a glance

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/edit_maps-dark.png"><img alt="Seven album edits on one time axis. Two lyric lines in Clocking Out remade four spans; Pizza Christmas kept its first 2:14 and got 1:26 of new music; Last Train Home got an 18-second new intro with the rest kept; the duet, the singalong, the piano bridge and the brass break each remade one section and kept the rest." src="docs/figures/edit_maps.png"></picture>

Each bar is one edit's map (`chunk_mask` in the returned song sheet): COPY spans kept, EDIT spans
redone on the old material, GENERATE spans brand-new music.

**The edits really are edits.** 22 of the 35 album edits came back with a map, and in the 18 that
kept their COPY spans as they were, the kept audio stayed at `rel` 0.10 to 0.16 from the parent
(the median difference per 0.5 s window, relative to the parent's level). That is closer than a
"return this exact song" edit (0.234), far from an edit that remade the whole song (1.33 to 1.43),
with an MP3 re-encode at 0.05 for scale. All 18 placed requests on a fresh take came back with a
map; 11 of the 13 without one were edits of edits ([known issues](docs/known_issues.md)).

| # | Track | Final take | Edit chain (first take on the right) |
|---:|---|---|---|
| 1 | Intro: Holiday Bells | r4-overture-b-tight | r4-overture-b-nodip, r4-overture-b, r3-overture-b, al0-overture (grown from a bell riff made in code, `scripts/bells.py`); the final take and r4-overture-b-nodip are bar-line cuts |
| 2 | Clocking Out | r3-clock | r2-clock, al2-lines, xm2 |
| 3 | Ugly Sweater | r2-sweater | al9-duet, xm9 |
| 4 | Secret Santa | r2-santa | al5-stem, xm5 |
| 5 | Last Train Home | r2-train | al7-intro-remake, xm7 |
| 6 | Falling Snow | r2-snow | al6-bridge, xm6 |
| 7 | Christmas On Screen | r2-screen | al3-remix, xm3 |
| 8 | Three AM Tape | r2-tape | xm8-lyrics, xm8 |
| 9 | Paper Crowns | r2-crowns | xm1 |
| 10 | Pizza Christmas | r5-pizza | r3-pizza, r2-pizza-a, xm4 |
| 11 | Lit For Christmas | r2-lights | al10-crowd, xm10 |
| 12 | Outro: Three AM Tape | outro-tape | al8-inst (music box version of xm8), cut to 1:10 |

Every request and interaction id is in `takes/log.jsonl`; the song sheet of every take on the album, the controls and the r8 chain is in `takes/<take>.md`.
How close the kept (COPY) spans stay, which edits came back with a map, and every other number
(the album length and the USD 4.90 of Lyria calls included), with the run it came from, are in
[docs/results.md](docs/results.md).

## Reproduce

The analysis runs on a laptop (CPU, ffmpeg, [uv](https://docs.astral.sh/uv/)) from the takes in
this repo and makes no Lyria calls:

```bash
git clone https://github.com/bzantium/lyria4-christmas-album && cd lyria4-christmas-album
uv sync
RUN_TAG=wsl-2026-12-16 bash scripts/run_all.sh   # results/raw/$RUN_TAG and the tables in docs/results.md
uv run python analysis/plots.py                  # figures in docs/figures/
uv run python analysis/clips.py                  # the post's before and after clips
```

`run_all.sh` takes about a minute. Check the headline in docs/results.md: the E5 `AUTO:album`
table's `copy_rel` column reads 0.098 to 0.164 on the rows with case `a`, and `AUTO:album_bound`
counts 12 unmapped edits over the 0.234 no-op level.

To make new takes (USD 0.10 a call at the time of writing), set `GEMINI_API_KEY` and call
`scripts/gen.py` (model `lyria-4`; its `gen` dependency group adds google-genai), which logs each
call to `takes/log.jsonl`:

```bash
uv run --group gen python scripts/gen.py my-song "Theme: ... Style: ... Write original English lyrics yourself ..."
uv run --group gen python scripts/gen.py my-song-fix "Keep this exact song ... Change only ..." --prev <interaction id from takes/log.jsonl>
uv run python scripts/bells.py   # track 1's seed riff, results/probe/upload/bells.wav (same bytes as committed)
uv run --group gen python scripts/gen.py my-overture "Arrange ... around this bell riff ..." --audio results/probe/upload/bells.wav
```

The album's calls, in the order they were made (each script prints the calls that failed and
exits 1 if any did; new takes go to `takes/`):

| script | calls | what it made |
|---|---:|---|
| `bench/album_first_takes.sh` | 10 | the ten first takes, replayed from the prompts in `takes/log.jsonl` (the original batch script was not kept) as `xmN-again` |
| `bench/album_edits.sh` | 11 | one edit per song, and track 1's first take from the bell riff |
| `bench/album_round2.sh` | 11 | round 2: lyric fixes plus a Christmas sound that fits each genre, and an overture retake |
| `bench/round2_e6_e7.sh` | 3 | the E6 and E7 control takes in docs/results.md |

The later one-off fixes (the r3, r4 and r5 takes, the al7-intro tries, xm8-lyrics) were sent one
at a time with `gen.py`; each request and its parent are in `takes/log.jsonl`.

`scripts/master.py` masters the twelve final takes into `final/album/*.wav`; the MP3s the album
page plays are a plain encode of those (byte-identical to the committed files):

```bash
uv run python scripts/master.py
for f in final/album/*.wav; do ffmpeg -v error -y -i "$f" -c:a libmp3lame -b:a 192k "${f%.wav}.mp3"; done
```

The album page's source media (the Nano Banana 3 images in `art/` and the Omni Flash loops in
`video/`, 166 MB) are in the [`album-v1` release](https://github.com/bzantium/lyria4-christmas-album/releases/tag/album-v1),
not in git. `scripts/fetch_media.sh` downloads them (with `gh` if you are logged in, else `curl`),
unpacks them into `art/` and `video/` and checks them against `media.sha256`. Nothing above needs
them; `analysis/cover.py` (candidate A), `bench/videos.sh` and edits to the artwork do.

```bash
bash scripts/fetch_media.sh   # or: gh release download album-v1 -p '*.tar' && for t in lyria4-album-*.tar; do tar -xf "$t"; done
```

## What's here

Each section of [the post](https://bzantium.github.io/posts/lyria4-christmas-album/), with the
script and the files behind it:

| post section | script | files |
|---|---|---|
| Ten songs from ten prompts | `bench/album_first_takes.sh`, `scripts/gen.py` | `takes/xm1.md` to `takes/xm10.md`, prompts in `takes/log.jsonl` |
| Fix a line, keep the take; the edit-map figure | `bench/album_edits.sh`, `analysis/plots.py` | `takes/al2-lines.md` and the six other album edits' sheets, `docs/figures/edit_maps*.png` |
| Christmas in every genre | `bench/album_round2.sh` | `takes/r2-*.md`, `takes/r5-pizza.md` |
| A longer ending for "Pizza Christmas" | `scripts/gen.py` (one-off), `analysis/keycheck.py` | `takes/r2-pizza-a.md`, docs/results.md E8 |
| A new intro, a duet and a singalong | `bench/album_edits.sh` | `takes/al7-intro-remake.md`, `takes/al9-duet.md`, `takes/al10-crowd.md` |
| A bell riff and a music box | `scripts/bells.py`, `scripts/cut.py` | `results/probe/upload/bells.wav`, `takes/al0-overture.md`, `takes/al8-inst.md` |
| Three tips (maps, fresh takes, splitting changes) | `scripts/run_all.sh`, `analysis/summary.py` | `results/raw/wsl-2026-12-16/`, docs/results.md E5, E6, AUTO:album_bound |
| The album page | `scripts/master.py`, `scripts/art2.py`, `scripts/video.py`, `scripts/retime.py` | `final/album/`, `demo/`, `art/` and `video/` (prompts in git, media in the `album-v1` release) |
| The post's audio clips | `analysis/clips.py` | `docs/figures/clips/` |
| Under five dollars of calls, 33 minutes | `bench/calls.py` | docs/results.md AUTO:calls and AUTO:album_length |

## Layout

```
takes/      every take: audio, song sheet (<take>.md) and log.jsonl with each request
bench/      the Lyria call scripts and the CPU measures (takes.py, locality.py, calls.py)
analysis/   summary.py (tables), plots.py (figure), clips.py (the post's audio clips), cover.py
scripts/    gen.py, bells.py, master.py, run_all.sh and the album page and video helpers
results/    raw JSON per run tag and the TSVs behind docs/results.md
final/      the mastered album (MP3; scripts/master.py rebuilds the WAVs); demo/ the album page; art/ and video/ its artwork and loops
            (log.jsonl prompts here; the PNGs and MP4s via scripts/fetch_media.sh)
docs/       results.md, known_issues.md, figures
archive/    research-post/: the run's brief, plan, reviews and working notes (INDEX.md)
```

## Development

```bash
uv sync && uv run pytest   # CPU only, no API calls
```

## Known issues

See [docs/known_issues.md](docs/known_issues.md) and [archive/research-post/demo/blockers.md](archive/research-post/demo/blockers.md).

## Acknowledgments

The edit API was learned during Lyria 4 early access; the album and everything in this repo were made on `lyria-4`. The album page
uses Nano Banana 3 for the artwork, Gemini Omni Flash for the scene loops and Gemini for the lyric
timing. Figures use [plotkit](https://github.com/bzantium/plotkit).

## References

- [The blog post](https://bzantium.github.io/posts/lyria4-christmas-album/) and [the album page](https://bzantium.github.io/demos/lyria4-christmas-album/)
- Models (not in this repo, their own terms): Lyria 4 (`lyria-4`) for the music and lyrics, Nano Banana 3 for the artwork, Gemini Omni Flash for the scene loops
- [Music generation with the Gemini API](https://ai.google.dev/gemini-api/docs/music-generation)
- [google-genai](https://pypi.org/project/google-genai/) (3.9.0, Interactions API on `v1beta`)
- Album page fonts: [Geist](https://github.com/vercel/geist-font) and [Literata](https://github.com/googlefonts/literata), SIL Open Font License 1.1 ([demo/fonts/OFL.txt](demo/fonts/OFL.txt))

## License

MIT for the code; the album page fonts are under the SIL OFL 1.1. The audio, artwork and video were generated with Google models and are shared
for listening alongside the post.
