#!/usr/bin/env bash
# The ten first lyria-4 takes of the album (xm1 to xm10, USD 0.10 each). The batch script that made
# them was not kept; this replays the exact prompts from takes/log.jsonl. xm1's prompt went out
# with an empty theme (a slip in that batch), so Lyria chose the story; it became Paper Crowns.
# New takes are written under NAME-again so the album's takes are not overwritten.
set -u; cd "$(dirname "$0")/.."
FAIL=$(mktemp); trap 'rm -f "$FAIL"' EXIT   # names of calls that failed
export LYRIA_MODEL=lyria-4
pr(){ python3 -c "
import json,sys
r=[json.loads(l) for l in open('takes/log.jsonl')]
print([x for x in r if x['name']==sys.argv[1] and x.get('id')][0]['prompt'])" "$1"; }
g(){ uv run --group gen python scripts/gen.py "$@" || echo "$1" >>"$FAIL"; }
for i in 1 2 3 4 5; do g "xm$i-again" "$(pr xm$i)" & done; wait
for i in 6 7 8 9 10; do g "xm$i-again" "$(pr xm$i)" & done; wait
if [ -s "$FAIL" ]; then echo "failed calls: $(tr '\n' ' ' <"$FAIL")" >&2; exit 1; fi
