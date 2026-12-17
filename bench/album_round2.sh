#!/usr/bin/env bash
# Round 2: one edit per track with its lyric fixes plus a Christmas sound that fits the genre.
set -u; cd "$(dirname "$0")/.."
FAIL=$(mktemp); trap 'rm -f "$FAIL"' EXIT   # names of calls that failed
export LYRIA_MODEL=lyria-4
idof(){ python3 -c "
import json,sys;r=[json.loads(l) for l in open('takes/log.jsonl')];print([x for x in r if x['name']==sys.argv[1] and x.get('id')][-1]['id'])" "$1"; }
g(){ uv run --group gen python scripts/gen.py "$@" >/dev/null 2>&1 || echo "$1" >>"$FAIL"; }
K="Keep this exact song: same singer, melody, arrangement, tempo, key and every lyric not listed below. Leave every section not named below untouched. Sing each new line on the melody of the line it replaces."
g r2-pizza-a "Keep this song exactly as it is up to the end of the Bridge; nothing before the end of the Bridge changes. Re-make everything after the Bridge. The song may run longer than three minutes, about 3:40 in total. After the Bridge:
1. A short horn break with sleigh bells.
2. A new sung verse, same swing groove, with exactly these words:
Now the box is empty and the candles burning low
Your daddy's on the sofa snoring through the Christmas show
Your mama found the last slice hiding underneath the lid
She said best dinner ever, and I'm pretty sure she did
3. The Chorus once more, sung, with a big key change up a whole step, full horn section and sleigh bells.
4. A short brassy big-band ending on a held chord." --prev "$(idof xm4)" &
g r2-clock "$K
Lyric changes:
1. In the first Verse, make sure the line is sung in full and clearly: \"'Cause the holiday is finally here for me\".
2. In every Chorus, replace \"Got my sleigh bells, bet I'll ride it\" with \"Grab my coat and call me a ride\".
3. In every Chorus, replace \"So go to bed before the food\" with \"Get me home in time for the food\".
4. In the Bridge, replace \"The mistletoe, before it hits midnight\" with \"And kiss under mistletoe by midnight\".
Christmas sound, only in the Intro and every Chorus: bright sleigh bells on the off-beats and a glockenspiel doubling the horn hook, mixed in as part of the funk band." --prev "$(idof al2-lines)" &
g r2-sweater "$K Keep the female duet voice exactly as it is.
Lyric changes:
1. In the first Pre-Chorus, replace \"Like a vision you were sent here to light up the place\" with \"With a knitted reindeer grinning, one eye out of place\".
2. Wherever \"Come and find somebody that could ever be more perfect than you\" is sung, sing \"Find a reason to stay at a party, and the reason was you\".
Christmas sound, only in the Intro and every Chorus: a 1960s soul Christmas record sound, sleigh bells on every beat and bright tubular chimes on the big chorus hits." --prev "$(idof al9-duet)" &
g r2-santa "$K Keep the brass in the Instrumental break exactly as it is.
Lyric changes:
1. In the second Verse, replace \"As he unwrapped the box he found a piece of paper\" with \"Taped on the lid, he found a folded piece of paper\".
2. In the Bridge, replace \"Thinking 'bout the girl, he had more than a hunch\" with \"Scanning the room, and he had more than a hunch\".
Christmas sound: open the Intro with a hard sleigh-bell shake on the first beat, and loud sleigh bells driving quarter notes in every Chorus, pop-punk loud." --prev "$(idof al5-stem)" &
g r2-train "$K Keep the train-station intro exactly as it is.
Lyric changes:
1. In every Chorus, replace \"Last train to Santa Claus\" with \"The last train home tonight\"; in the Outro, sing \"Home tonight, home tonight\" instead of \"Santa Claus, Santa Claus\".
2. In the first Verse, replace \"I didn't think I had a chance\" with \"Now I'm late, there's no second chance\".
3. In the third Verse, replace \"I wish I was ten years older\" with \"And the platform's getting colder\".
Christmas sound, only in every Chorus: a glassy 1980s digital FM bell arpeggio and sleigh bells on the off-beats." --prev "$(idof al7-intro-remake)" &
wait
g r2-snow "$K Keep the quiet piano Bridge exactly as it is.
Lyric changes, in the second Verse:
1. Replace \"Falling to rest on the sea and the ocean\" with \"Falling to rest on the palms and the ocean\".
2. Replace \"But everyone stops as if all that was fierce\" with \"But the freeways go still and the noise of the years\".
Christmas sound, in the Intro and every Chorus: a celesta doubling the vocal melody, soft wordless choir pads, and faint sleigh bells far in the background, dreamy." --prev "$(idof al6-bridge)" &
g r2-screen "$K Keep the UK garage remix style.
Lyric changes, in the Bridge:
1. Replace \"A little bit of crypto, in my socks you don't even know\" with \"Got a little something hidden in your stocking toe\".
2. Replace \"Can't tell you how to wear that, that would be innuendo\" with \"Don't you dare unwrap it 'til I'm on the call, though\".
3. Replace \"And if you think this song is about you, then it probably isn't\" with \"And if you're wondering who I wrote this for, it's you, and you know it\".
Christmas sound, in the Intro and every Chorus: chopped choir 'ah' stabs and a glockenspiel doubling the synth chords, garage style. At the very end, let the last chord ring out with its reverb instead of cutting off." --prev "$(idof al3-remix)" &
g r2-tape "Keep this exact song: same singer, melody, arrangement, tempo, key and every lyric. Change nothing but the sound of the Intro and every Chorus: add a soft music box doubling the vocal melody and very quiet sleigh bells, lo-fi bedroom feel." --prev "$(idof xm8-lyrics)" &
g r2-crowns "$K
Lyric changes:
1. In every Chorus, replace \"Even though the world rearranged\" with \"Even though the chairs got rearranged\".
2. In both Pre-Choruses, replace \"Laughing just to fight back all the tears\" with \"Reading out the cracker jokes through tears\".
Christmas sound, in every Chorus: soft tubular chimes and sleigh bells on the off-beats.
Re-make the final Chorus and everything after it so the song ends with a 20-second outro where sleigh bells and a soft piano carry the chorus melody to a gentle close; the song may run to about 3:20." --prev "$(idof xm1)" &
g r2-lights "$K Keep the crowd singalong in the last Chorus exactly as it is.
Lyric changes:
1. In the first Verse, replace \"I'm out and out the deck, the hall's right\" with \"Ladders up on both roofs, and we've barely started\".
2. In the second Verse, replace \"I don't think it's looking as good as it looks like a prison break\" with \"I meant it to look festive, but the floodlights scream prison break\".
3. In the Bridge, replace \"Our power grid was dead, we blew it and the fuse\" with \"We'd blown the whole street's fuse, there wasn't a bulb in sight\".
Christmas sound, in every Verse: a sparkling glockenspiel counter-melody, country style." --prev "$(idof al10-crowd)" &
g r2-overture "Keep the first 12 seconds exactly as they are (the bell riff). Re-make everything after 0:12 so it grows gradually out of the bells with no drop in level: strings, sleigh bells, a soft kick and warm bass building to a joyful climax, then a final chord that rings out and decays naturally. About one minute, no vocals." --prev "$(idof al0-overture)" &
wait
echo done
wait
if [ -s "$FAIL" ]; then echo "failed calls: $(tr '\n' ' ' <"$FAIL")" >&2; exit 1; fi
