#!/bin/bash
# Every check, in parts of about a minute: bash fighters/tools/check.sh PYTHON PART   PART = book (the handbook and the counters; 1 s), body (bones, knees, balance), rules (game and training agree), words (sentences, web side), fights (real counts, fairness), exam (does the card show). Without PART all six, about four minutes.
# PYTHON has numpy and jax (tools/setup.sh). Run after every change, before saving. Read every line that says BAD, NO or FAILED, not only the end. "RAN OUT" is not a pass. What is known to fail is in fighters/START.md.
P=${1:?which python}; cd "$(dirname "$0")/.."; T=$(mktemp -d); trap 'rm -r "$T"' EXIT
run() { n=$1; show=$2; shift 2; timeout 170 "$@" > "$T/$n" 2>&1; r=$?; w=finished; [ $r = 0 ] || w="FAILED ($r)"; [ $r = 124 ] && w="RAN OUT"; o=$(grep -aE "$show" "$T/$n"); echo "== $n: $w"; [ -z "$o" ] || echo "$o"; }
book() { run handbook "BAD|handbook" python3 tools/handbook.py; run known "boxes|rror" python3 tools/known.py; }
rules() { for s in 3 7 11 107; do ("$P" check.py brain.npz "$T/$s.json" $s > /dev/null 2>&1; run rules-$s "same|differ|rror" node check.mjs "$T/$s.json") & done; wait; }
body() { run sides "." node measure/sides.mjs & run joints "clips|\{" "$P" measure/joints.py & run balance "BAD|rror" node measure/balance.mjs & wait; }
words() { run words "BAD|rror" node words-check.mjs & NODE_PATH=$(npm root -g) run ends "ok|BAD|rror" node tools/ends.cjs . 2 & run serve "BAD|NO|rror" node serve-check.mjs & wait; }
fights() { run real-fights "^NO|like the real|BLOCK" node fights.mjs & run table "%" node measure/table.mjs 4 & wait; }
exam() { for p in card who styles bots fair; do while [ "$(jobs -r | wc -l)" -ge 3 ]; do sleep .3; done; run exam-$p "." node exam.mjs $p & done; wait; }
if [ -n "$2" ]; then case $2 in book|body|rules|words|fights|exam) $2;; *) echo "no such part: $2"; exit 2;; esac; else book; body; rules; words; fights; exam; fi
