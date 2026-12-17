#!/usr/bin/env bash
# Round 2 (E6, E7): three lyria-4 calls, logged to takes/log.jsonl. Rules fixed in docs/plan.md
# before the calls. E6-1: layer only, fresh parent. E6-2: lyrics only by lines, edited parent
# (the same two line changes as r2-snow, without its Christmas sound). E7: no-op on xm5.
set -u; cd "$(dirname "$0")/.."
FAIL=$(mktemp); trap 'rm -f "$FAIL"' EXIT   # names of calls that failed
export LYRIA_MODEL=lyria-4
idof(){ python3 -c "
import json,sys;r=[json.loads(l) for l in open('takes/log.jsonl')];print([x for x in r if x['name']==sys.argv[1] and x.get('id')][-1]['id'])" "$1"; }
g(){ uv run --group gen python scripts/gen.py "$@" || echo "$1" >>"$FAIL"; }
g x-layer-xm5 "Keep this exact song: same singer, melody, arrangement, tempo, key and every lyric. Change no lyrics. Add sleigh bells on the off-beats in every Chorus, mixed in as part of the band. Leave everything else untouched." --prev "$(idof xm5)" &
g x-lines-al6 "Keep this exact song: same singer, melody, arrangement, tempo, key and every lyric not listed below. Leave every section not named below untouched. Sing each new line on the melody of the line it replaces. Change nothing in the sound.
Lyric changes, in the second Verse:
1. Replace \"Falling to rest on the sea and the ocean\" with \"Falling to rest on the palms and the ocean\".
2. Replace \"But everyone stops as if all that was fierce\" with \"But the freeways go still and the noise of the years\"." --prev "$(idof al6-bridge)" &
g x-noop-xm5 "Return this exact song with no changes at all: same audio, lyrics, melody, arrangement and vocals." --prev "$(idof xm5)" &
wait
if [ -s "$FAIL" ]; then echo "failed calls: $(tr '\n' ' ' <"$FAIL")" >&2; exit 1; fi
