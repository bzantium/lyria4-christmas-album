#!/usr/bin/env bash
# One Lyria 4 edit per album track (lyria-4, USD 0.10 each), plus an overture from a code-made riff.
set -u; cd "$(dirname "$0")/.."
FAIL=$(mktemp); trap 'rm -f "$FAIL"' EXIT   # names of calls that failed
export LYRIA_MODEL=lyria-4
idof(){ python3 -c "
import json,sys
r=[json.loads(l) for l in open('takes/log.jsonl')]
print([x for x in r if x['name']==sys.argv[1] and x.get('id')][-1]['id'])" "$1"; }
g(){ uv run --group gen python scripts/gen.py "$@" || echo "$1" >>"$FAIL"; }
KEEP="Keep this exact song: same melody, arrangement, vocals, key and every other lyric."
g al2-lines "$KEEP Change only two lyric lines and sing each new line on the melody of the line it replaces:
1. In the first Verse, replace \"'Cause time for the holiday is finally\" with \"'Cause the holiday is finally here for me\".
2. In every Chorus, replace \"Deck the halls, but before\" with \"Shut it down and out the door\"." --prev "$(idof xm2)" &
g al4-extend "Keep everything up to the end of the last Chorus exactly as it is. Replace the Outro with a new short Verse where the pizza box is empty and everyone is asleep on the couch, then one more Chorus with a big key change up a whole step and the full horn section, then a brassy ending." --prev "$(idof xm4)" &
g al9-duet "$KEEP Add one new voice only: a warm female soul vocalist who answers the lead in short call-and-response lines in the Bridge and the last Chorus, and joins him in harmony on the final line. Everything else stays untouched." --prev "$(idof xm9)" &
g al7-intro "Keep the whole song exactly as it is and add a new 12-second intro before 0:00: a train pulling into a station, a soft station chime, then the synth arpeggio of the song fading in so the intro flows straight into the original opening." --prev "$(idof xm7)" &
g al5-stem "$KEEP Swap one instrument only: replace the electric guitar in the Instrumental break with a punchy brass section playing the same part. Leave the vocals, drums, bass and every other section untouched." --prev "$(idof xm5)" &
wait
g al6-bridge "$KEEP Re-make only the Bridge: the band drops out and the bridge becomes a quiet, almost a cappella moment with just a soft piano and the vocal, then the last Chorus comes back in full. Leave every other section untouched." --prev "$(idof xm6)" &
g al8-inst "Make the instrumental version of this exact song: same arrangement, tempo, key and structure, no vocals at all; the music box carries the vocal melody." --prev "$(idof xm8)" &
g al3-remix "Re-arrange this same song as an upbeat UK garage remix at 130 BPM: shuffled 2-step drums, warm sub bass, chopped vocal hooks; keep the original vocal melody and lyrics." --prev "$(idof xm3)" &
g al10-crowd "$KEEP Re-make only the last Chorus as a huge singalong: a whole crowd of neighbors joins in, stomping and clapping, with whoops, then the song ends. Leave everything before the last Chorus untouched." --prev "$(idof xm10)" &
g al1-outro "Keep the whole song exactly as it is and extend it past the end: add a 20-second outro where the band fades and sleigh bells and a soft piano carry the chorus melody to a gentle close." --prev "$(idof xm1)" &
wait
# bells.wav comes from scripts/bells.py (committed; rerunning it gives the same bytes)
g al0-overture "Arrange a one-minute instrumental Christmas pop overture around this bell riff: keep the riff, its chords and tempo, add strings, sleigh bells, a soft kick and a warm bass, building to a joyful ending. No vocals." --audio results/probe/upload/bells.wav
echo done
wait
if [ -s "$FAIL" ]; then echo "failed calls: $(tr '\n' ' ' <"$FAIL")" >&2; exit 1; fi
