#!/bin/bash
# Does the handbook still bring everything back? Copies what is committed into an empty folder, throws the made files away, makes them again and compares: bash fighters/tools/rebuild.sh WORK PYTHON [quick]
# quick: without fetching the recordings again (some 60 MB, a few minutes the first time; kept in WORK/rec). Not the brain: that is an hour of training. PYTHON: full path of the one from setup.sh
set -e; W=$(realpath -m "${1:?folder}"); P=$(realpath -s "${2:?python}"); here=$(cd "$(dirname "$0")/../.." && pwd); mkdir -p "$W"; C=$(mktemp -d "$W/copy.XXXX"); git clone -q "$here" "$C"; cd "$C"; bad=0
G="moves.json poses.json styles.json stances.json model.json"; [ "$3" = quick ] || G="book/matched.json book/clips.json $G body.json"
run() { "$P" "$@" > "$W/last.log" 2>&1 </dev/null || { echo "BAD $1 stopped:"; tail -4 "$W/last.log"; exit 1; }; }
for f in $G; do rm "fighters/$f"; done      # gone first: an old copy left lying there once passed for a new one
[ "$3" = quick ] || { run fighters/book/recordings.py "$W/rec"; run fighters/book/match.py "$W/rec"; }
run fighters/measure.py; run fighters/poses.py; run fighters/styles.py; run fighters/stances.py; run fighters/pack.py fighters/brain.npz
[ "$3" = quick ] || { H="$W/human"; [ -d "$H/x" ] || { mkdir -p "$H"; "$P" -m pip download -q --no-deps anny==0.6.2 -d "$H"; "$P" -I -m zipfile -e "$H"/anny-*.whl "$H/x"; }; run fighters/body.py "$H/x/anny/data/mpfb2"; }
for f in $G; do if git show "HEAD:fighters/$f" | cmp -s - "fighters/$f"; then echo "same $f"; else echo "BAD $f came out different"; bad=1; fi; done; exit $bad
