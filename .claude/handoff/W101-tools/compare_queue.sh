#!/bin/sh
# Compare every commit on task-W101 after the baseline against it, once each; results to compares.txt.
# A commit touching what reads code facts is compared with --facts (facts reread by each side's code).
P=/c/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.venv/Scripts/python.exe
S=/c/Users/AJZul/AppData/Local/Temp/claude/C--Users-AJZul-Desktop-IdleonWork-IdleonWikiBot4-0/348652f1-225d-46a7-8da3-f2a03f89d782/scratchpad
W=/c/Users/AJZul/Desktop/IdleonWork/wt-W101
touch $S/compares.txt
while :; do
  next=$(git -C $W rev-list --reverse b37e7547..task-W101 | while read c; do grep -q "^$c" $S/compares.txt || { echo $c; break; }; done)
  [ -z "$next" ] && exit 0
  F=""
  git -C $W diff --name-only $next^ $next | grep -q '^idleonwikibot/\(core/extract\|core/logic\|facts\|models\)/' && F="--facts"
  out=$(cd /c/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0 && $P -m idleonwikibot output-compare $next --before b37e7547 --version 1.24 $F 2>&1 | tail -12 | tr '\n' ' ')
  echo "$next $F $(git -C $W log -1 --format=%s $next | cut -c1-70) :: $out" >> $S/compares.txt
done
