#!/bin/sh
# logic_out.sh <commit|WORKTREE> <out-dir>: the 1.24 logic export written by that code.
P=/c/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.venv/Scripts/python.exe
S=/c/Users/AJZul/AppData/Local/Temp/claude/C--Users-AJZul-Desktop-IdleonWork-IdleonWikiBot4-0/348652f1-225d-46a7-8da3-f2a03f89d782/scratchpad
W=/c/Users/AJZul/Desktop/IdleonWork/wt-W101
T=$S/tree-$(basename $2)
rm -rf $T $2 && mkdir -p $T/generated/sections $2
if [ "$1" = WORKTREE ]; then cp -r $W/idleonwikibot $T/; else git -C $W archive $1 idleonwikibot | tar -x -C $T; fi
cp -r /c/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections/1.24 $T/generated/sections/
OUT=$(cygpath -m $2)
cd $T && PYTHONPATH=$T $P -m idleonwikibot logic --version 1.24 --markdown "$OUT" --archive-root "$(cygpath -m $W/archive)" 2>&1 | tail -2
echo "$(ls $2 | wc -l) files in $2"
