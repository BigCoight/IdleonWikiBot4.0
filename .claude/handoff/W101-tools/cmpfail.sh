#!/bin/sh
# cmpfail.sh <tests...>: failures with the working changes against failures at HEAD.
P=/c/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.venv/Scripts/python.exe
S=/c/Users/AJZul/AppData/Local/Temp/claude/C--Users-AJZul-Desktop-IdleonWork-IdleonWikiBot4-0/348652f1-225d-46a7-8da3-f2a03f89d782/scratchpad
cd /c/Users/AJZul/Desktop/IdleonWork/wt-W101
$P -m pytest -q -p no:cacheprovider -n0 "$@" > $S/after.log 2>&1
grep FAILED $S/after.log | sed 's/ - .*//' | sort > $S/after.txt
git stash -q -u
$P -m pytest -q -p no:cacheprovider -n0 "$@" > $S/before.log 2>&1
git stash pop -q
grep FAILED $S/before.log | sed 's/ - .*//' | sort > $S/before.txt
echo "after: $(tail -1 $S/after.log)"
echo "before: $(tail -1 $S/before.log)"
diff $S/before.txt $S/after.txt && echo "SAME FAILURES"
