"""Every subject takes the shape `.claude/rules/subjects.md` states; the subjects not yet rebuilt only shrink."""

from __future__ import annotations

import tomllib
from collections import Counter
from pathlib import Path

from idleonwikibot.core.tools.checks.subject_shape import departures, scan

#: The subject modules not yet in the shape, per departure kind (`subject_shape_cases.toml`).
#: Each kind's count only falls: a file cannot lose one kind of departure by gaining another.
EXCEPTIONS: dict[str, dict[str, int]] = tomllib.loads((Path(__file__).parent / "subject_shape_cases.toml").read_text(encoding="utf-8"))


def test_no_subject_departs_further_from_the_shape() -> None:
    over = [f"{path}: {kind} {count} (listed {EXCEPTIONS.get(path, {}).get(kind, 0)})"
            for path, kinds in scan().items() for kind, count in kinds.items()
            if count > EXCEPTIONS.get(path, {}).get(kind, 0)]
    assert not over, "write it in the subject shape (.claude/context/decisions/subject-pipeline.md):\n" + "\n".join(over)


def test_a_listed_count_is_not_loose() -> None:
    found = scan()
    loose = [f"{path}: {kind} listed {count}, found {found.get(path, Counter()).get(kind, 0)}"
             for path, kinds in EXCEPTIONS.items() for kind, count in kinds.items()
             if found.get(path, Counter()).get(kind, 0) < count]
    assert not loose, "lower or remove these rows:\n" + "\n".join(loose)

def test_each_departure_is_told_apart() -> None:
    source = '''
import re
class R(Row):
    x: Any
class S(Subject):
    t = Table("_rows", key="k")
    u = Table(View, row=R, key="k")
    def f(self):
        int(needs(load("x"), "y"))
        re.match("a", "b")
        raise FactMissing("z")
'''
    assert departures(source) == {"string rows": 1, "Any": 1, "validation": 4,
                                  "cast": 1, "regex": 1, "hand code": 3}
    assert departures("class R(Row):\n    x: int\n") == {"row model elsewhere": 1}
