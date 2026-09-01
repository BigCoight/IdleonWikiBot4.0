"""The hand-written accounting of how our export differs from the 3.0 fork's.

A rename is mechanical and a consumer codemods it once, so renames are found by
value and never written down. **A field that keeps its name and changes what it
holds is the dangerous case**: no compiler and no test on either side catches
one, and the only defence is that somebody had to state a reason for it. This
module is that statement, and :func:`complaints` is what makes leaving one out
fail rather than pass quietly.

Two failures, and both matter equally:

- a measured difference nobody declared -- somebody changed a value and did not
  say why, which is exactly the case `BuildingRepo.bonus` sat in;
- a declaration nothing measures -- the difference was fixed or the field was
  renamed, and the entry now describes a state of affairs that no longer
  exists. A stale reason reads as a live one.

The file is `overrides/names/export_differences.toml` and is written for a
person editing it by hand. Nothing in this project writes it.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.tools.port.ts_values import Verdict

#: Where the accounting lives.
DECLARED = paths.OVERRIDES_DIR / "names" / "export_differences.toml"

#: The two things a difference can be, and the table each is declared under.
#: ``changed`` is a field both sides emit under one name and disagree about;
#: ``gone`` is a field of theirs our rows do not carry under any name.
TABLES = ("changed", "gone")

#: The table declaring repositories this project builds and no longer writes
#: out. Kept apart from :data:`TABLES` because it is keyed by repository rather
#: than by field, and because what checks it is not the fork comparison: a file
#: we stop emitting that the fork never had is invisible to that comparison, and
#: would have gone unremarked in the one place a consumer would look.
RETIRED = "retired"


@dataclass(frozen=True)
class Difference:
    """One declared difference, and why it is allowed to stand."""

    repository: str
    field: str
    #: ``changed`` or ``gone``.
    kind: str
    #: Prose, written by a person. What differs and why ours is the answer we
    #: mean -- or, where it is not, what it is waiting on.
    reason: str

    @property
    def where(self) -> str:
        return f"{self.repository}.{self.field}"


def load(path: Path | None = None) -> dict[tuple[str, str, str], Difference]:
    """Every declared difference, keyed by kind, repository and field.

    Raises:
        FileNotFoundError: If the file is missing. An absent accounting is not
            an empty one -- it would report every difference in the export as
            undeclared, which reads as a catastrophe rather than as a missing
            file.
        ValueError: If an entry states no reason. The reason is the whole
            point of the entry.
    """
    source = path or DECLARED
    if not source.is_file():
        raise FileNotFoundError(f"No declared differences at {source}.")
    with source.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    found: dict[tuple[str, str, str], Difference] = {}
    for kind in TABLES:
        for repository, fields in (data.get(kind) or {}).items():
            for name, entry in fields.items():
                reason = str((entry or {}).get("reason", "")).strip()
                if not reason:
                    raise ValueError(f"{kind}.{repository}.{name} states no reason.")
                found[kind, repository, name] = Difference(
                    repository=repository, field=name, kind=kind, reason=reason
                )
    return found


@dataclass(frozen=True)
class Retired:
    """One repository that is built and no longer written out."""

    repository: str
    #: Where its rows are published now, precisely enough to follow.
    replaced_by: str
    #: Prose, written by a person: why the file went and what a reader who was
    #: opening it should open instead.
    reason: str


def retired(path: Path | None = None) -> dict[str, Retired]:
    """Every repository declared as no longer exported, by name.

    Raises:
        FileNotFoundError: If the file is missing, as :func:`load`.
        ValueError: If an entry states no replacement or no reason. An exported
            file that disappears with nothing put in its place is the failure
            this table exists to prevent, and an entry that does not say where
            the rows went has not prevented it.
    """
    source = path or DECLARED
    if not source.is_file():
        raise FileNotFoundError(f"No declared differences at {source}.")
    with source.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    found: dict[str, Retired] = {}
    for repository, entry in (data.get(RETIRED) or {}).items():
        replaced_by = str((entry or {}).get("replaced_by", "")).strip()
        reason = str((entry or {}).get("reason", "")).strip()
        if not replaced_by or not reason:
            raise ValueError(
                f"{RETIRED}.{repository} states no replacement or no reason."
            )
        found[repository] = Retired(repository, replaced_by, reason)
    return found


def measured(verdicts: dict[str, Verdict]) -> set[tuple[str, str, str]]:
    """Every difference the comparison actually found, in the same key shape."""
    found: set[tuple[str, str, str]] = set()
    for repository, verdict in verdicts.items():
        found.update(("changed", repository, one) for one in verdict.changed)
        found.update(("gone", repository, one) for one in verdict.gone)
    return found


def complaints(
    verdicts: dict[str, Verdict], declared: dict[tuple[str, str, str], Difference]
) -> list[str]:
    """What is wrong with the accounting, one sentence each.

    Returns:
        An empty list when every measured difference is declared and every
        declaration is measured. Otherwise one line per problem, naming the
        repository and the field, in a fixed order so two runs of the same
        trees produce the same list.
    """
    found = measured(verdicts)
    lines = [
        f"{kind} `{repository}.{name}` differs from the fork and is not declared "
        f"in {DECLARED.name}."
        for kind, repository, name in sorted(found - set(declared))
    ]
    lines += [
        f"{kind} `{repository}.{name}` is declared in {DECLARED.name} and no "
        "longer differs; delete the entry."
        for kind, repository, name in sorted(set(declared) - found)
    ]
    return lines
