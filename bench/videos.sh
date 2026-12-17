#!/usr/bin/env bash
# Per-track 8 s loop videos from the still2 scenes (Gemini Omni Flash, about USD 0.57 each).
set -u; cd "$(dirname "$0")/.."
FAIL=$(mktemp); trap 'rm -f "$FAIL"' EXIT   # names of calls that failed
v(){ uv run --group gen python scripts/video.py "loop-$1" "art/still2-$1.png" "$2" 8 >/dev/null 2>&1 && echo "loop-$1 ok" || { echo "loop-$1 FAIL"; echo "loop-$1" >>"$FAIL"; }; }
v 01 "The bell sways gently and rings, the red ribbon flutters, snow drifts past the window, the cat blinks slowly." &
v 02 "Snow falls past the big windows, the desk lamp glows, the worker breathes and smiles at the door, the tiny tree's lights twinkle." &
v 03 "The couple sways slowly in place, the string lights twinkle, friends in the background chat and laugh, snow drifts outside." &
v 04 "Everyone laughs, shoulders shaking, the young man shakes his head laughing at the gift box, paper chains sway, the tree lights twinkle." &
wait
v 05 "The person at the open train doors catches their breath, scarf fluttering in the wind, snow swirls through the train's gold light, the lamppost flickers." &
v 06 "Snow falls softly on the palm fronds, the people look up and hold out their hands, streetlights glow, the palms sway a little." &
v 07 "On the laptop screen the family waves and laughs, the person smiles and waves back, steam rises from a mug, snow falls outside." &
v 08 "The person slowly folds wrapping paper, the fairy lights twinkle, the cat breathes in its sleep, snow falls outside the window." &
wait
v 09 "The candle flames flicker, the family laughs softly, the empty chair stays still with its paper crown, snow falls outside." &
v 10 "Steam curls from the pizza boxes and smoke from the burnt roast, the children bounce with joy, snow falls on the porch, the driver smiles." &
v 11 "The Christmas lights on both houses chase and twinkle, snow falls, the neighbors raise their mugs, a string of lights flickers." &
v 12 "The tiny dancer turns slowly in the music box, the cat breathes in its sleep, the lights twinkle softly, snow falls outside." &
wait
if [ -s "$FAIL" ]; then echo "failed calls: $(tr '\n' ' ' <"$FAIL")" >&2; exit 1; fi
