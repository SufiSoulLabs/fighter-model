#!/bin/bash
# The three pages the owner uses, ready to go out: bash fighters/tools/pages.sh OUT   -> OUT/tell, OUT/count, OUT/book, each with exactly the files its page needs; plays whole bouts to the end, opens every page on a phone and a wide screen and takes pictures (look at them). About a minute. Only when nothing says BAD: update the page from its folder
set -e; O=${1:?where to put them}; mkdir -p "$O"/{tell,count,book}; O=$(realpath "$O"); cd "$(dirname "$0")/.."; export NODE_PATH=${NODE_PATH:-$(npm root -g)}
cp index.html words.js "$O/tell"; cp ../count/index.html "$O/count"; for d in tell count; do cp fighter.js shadow.js model.json poses.json flesh.js body.json "$O/$d"; done; cp book/index.html book/book.json book/clips.json "$O/book"
node tools/ends.cjs "$O/tell" 2; node tools/pages.cjs "$O" "$O"
