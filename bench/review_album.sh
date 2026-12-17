#!/usr/bin/env bash
set -u; cd "$(dirname "$0")/.."
FAIL=$(mktemp); trap 'rm -f "$FAIL"' EXIT   # names of calls that failed
R(){ uv run --group gen python scripts/review_track.py "$@" || echo "$1" >>"$FAIL"; }
R al0-overture "Holiday Bells" "one-minute instrumental bell overture, album opener" "grown from an uploaded code-made bell riff (first 16 s kept)" &
R al1-outro "Paper Crowns" "warm Christmas pop, Lyria chose the story" "a 20-second outro added past the original end" &
R al2-lines "Clocking Out" "funk pop, alone in the office on Christmas Eve, deciding to go home" "two lyric lines replaced in place" &
R al3-remix "Christmas On Screen" "R&B ballad turned UK garage remix, opening presents on a video call nine time zones apart" "re-arranged as a 130 BPM garage remix" &
R al4-extend "Pizza Christmas" "big-band swing, burned dinner, ordered pizza, best Christmas yet" "new final verse and a key-change chorus replacing the outro" &
R al5-stem "Secret Santa" "pop punk, office Secret Santa gift gone wrong" "guitar in the instrumental break swapped for brass" &
wait
R al6-bridge "Falling Snow" "dreamy indie pop, first snow in years in a city where it never snows" "bridge re-made as a quiet piano moment" &
R al7-intro "Last Train Home" "80s synth pop, running for the last train on Christmas Eve" "12-second train-station intro added before 0:00" &
R al8-inst "Three AM Tape" "bedroom pop, wrapping presents at 3 a.m., out of tape" "instrumental version, music box carries the melody" &
R al9-duet "Ugly Sweater" "Motown soul, met you at the ugly sweater party" "female duet voice added in the bridge and last chorus" &
R al10-crowd "Lit For Christmas" "country pop, Christmas lights war with the neighbors" "last chorus re-made as a crowd singalong" &
wait
if [ -s "$FAIL" ]; then echo "failed calls: $(tr '\n' ' ' <"$FAIL")" >&2; exit 1; fi
