#!/bin/bash
# After a training, in the one right order, about ten minutes: bash fighters/tools/refit.sh PYTHON NEW.npz
# odds of the new brain, packed into model.json, habits fitted to the counted fights, the odds evened again. Then run check.sh and compare with the old brain BEFORE keeping it.
set -e; P=$(realpath -s "${1:?which python}"); N=$(realpath "${2:?the new brain}"); cd "$(dirname "$0")/.."; cp brain.npz brain-old.npz; cp "$N" brain.npz
"$P" odds.py brain.npz; "$P" pack.py brain.npz; "$P" stances.py > /dev/null; node habits.mjs; "$P" stances.py > /dev/null; node par.mjs; "$P" stances.py > /dev/null; echo refitted
