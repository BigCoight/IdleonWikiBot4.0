#!/bin/sh
# gtest.sh <regex>: ruff, mypy, then the tests naming the regex with the size and README tests.
P=/c/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.venv/Scripts/python.exe
S=/c/Users/AJZul/AppData/Local/Temp/claude/C--Users-AJZul-Desktop-IdleonWork-IdleonWikiBot4-0/348652f1-225d-46a7-8da3-f2a03f89d782/scratchpad
cd /c/Users/AJZul/Desktop/IdleonWork/wt-W101
$P $S/sizes.py | grep -v '^rows'
$P -m idleonwikibot.core.tools.reports.override_readmes > /dev/null
CH=$( (git diff --name-only HEAD; git ls-files --others --exclude-standard) | grep '\.py$' | sort -u | while read f; do [ -f "$f" ] && echo "$f"; done)
$P -m ruff check --fix $CH | tail -1
$P -m mypy idleonwikibot | grep -v 'table_rules" does not explicitly export' | grep -v '^Found 3 errors' | tail -6
T=$(git grep -l -E "$1" -- 'tests/*.py' | tr '\n' ' ')
echo "tests: $(echo $T | wc -w)"
$P -m pytest -q -p no:cacheprovider $T tests/test_file_sizes.py tests/test_override_readmes.py 2>&1 | grep -E "FAILED|ERROR|passed|failed" | sed 's/ - .*//' | tail -12
