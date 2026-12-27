#!/bin/bash
# After a change of the fight rules: fits the named styles to the counts again and makes the odds fair again, in the right order. bash fighters/tools/refit-some.sh PYTHON boxing kickboxing ...   About 15 s a style. Then tools/check.sh
P=${1:?which python}; shift; cd "$(dirname "$0")/.." && node habits.mjs "$@" && "$P" stances.py > /dev/null && node par.mjs --only "$@" && "$P" stances.py > /dev/null
