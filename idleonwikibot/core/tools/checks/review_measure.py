"""Functions written twice: the merge review's "nothing repeated" check, measured.

Every function in the package is reduced to its syntax tree without its name, its
docstring or its line numbers. Two functions with the same tree do the same job
whatever they are called, and one of them belongs in the library. Read-only.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.tools.checks import scan
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

#: The fewest lines a function spans before a copy of it is worth reporting: a
#: one-line accessor repeated is not a helper waiting to be shared.
SHORTEST = 3


@dataclass(frozen=True)
class Copy:
    """One function of a repeated group: where it is."""

    path: str
    line: int
    name: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line} {self.name}"


def repeated(root: Path = PACKAGE_ROOT, shortest: int = SHORTEST) -> list[list[Copy]]:
    """Each group of two or more functions under ``root`` with one tree, the largest groups first."""
    groups: dict[str, list[Copy]] = defaultdict(list)
    for one in scan.scan(root):
        where = one.path.relative_to(REPO_ROOT).as_posix() if one.path.is_relative_to(REPO_ROOT) else str(one.path)
        for function in one.facts.functions:
            if function.span >= shortest:
                groups[function.shape].append(Copy(where, function.line, function.name))
    found = [copies for copies in groups.values() if len(copies) > 1]
    return sorted(found, key=lambda copies: (-len(copies), str(copies[0])))
