"""The hand-written accounting of how this export differs from the 3.0 fork's.

A rename is mechanical and a consumer codemods it once, so renames are found by
value and never written down. **A field that keeps its name and changes what it
holds is the dangerous case**: no compiler and no test on either side catches
one, and the only defence is that somebody had to state a reason for it. This
module is that statement, and :func:`complaints` is what makes leaving one out
fail rather than pass quietly.

Three failures, and all matter equally:

- a measured difference nobody declared -- somebody changed a value and did not
  say why, which is exactly the case `ConstructionBuildingRepo.bonus` sat in;
- a declaration nothing measures -- the difference was fixed or the field was
  renamed, and the entry now describes a state of affairs that no longer
  exists. A stale reason reads as a live one;
- **a repository whose rows do not pair at all.** Its fields never reach either
  of the first two, because there is nothing to compare them across, so it
  contributes no differences and passes in silence. `AlchemyBubbleRepo` is 244 rows
  against the fork's 6 and said nothing for as long as nobody counted.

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
#: ``gone`` is a field of theirs this project's rows do not carry under any
#: name.
TABLES = ("changed", "gone")

#: The table a whole repository is declared under, keyed by repository alone
#: because there is no field to name: the rows never paired, so no field of it
#: was compared.
UNPAIRED = "unpaired"

#: What stands in for the field name of an ``unpaired`` entry, so one key shape
#: carries all three kinds.
WHOLE = ""


@dataclass(frozen=True)
class Difference:
    """One declared difference, and why it is allowed to stand."""

    repository: str
    field: str
    #: ``changed`` or ``gone``.
    kind: str
    #: Prose, written by a person. What differs and why this project's is the
    #: intended answer -- or, where it is not, what it is waiting on.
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
    for repository, entry in (data.get(UNPAIRED) or {}).items():
        reason = str((entry or {}).get("reason", "")).strip()
        if not reason:
            raise ValueError(f"{UNPAIRED}.{repository} states no reason.")
        found[UNPAIRED, repository, WHOLE] = Difference(
            repository=repository, field=WHOLE, kind=UNPAIRED, reason=reason
        )
    return found


def measured(verdicts: dict[str, Verdict]) -> set[tuple[str, str, str]]:
    """Every difference the comparison actually found, in the same key shape."""
    found: set[tuple[str, str, str]] = set()
    for repository, verdict in verdicts.items():
        if not verdict.rows:
            found.add((UNPAIRED, repository, WHOLE))
            continue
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
        _undeclared(kind, repository, name, verdicts.get(repository))
        for kind, repository, name in sorted(found - set(declared))
    ]
    lines += [
        f"{kind} `{repository}{'.' + name if name else ''}` is declared in "
        f"{DECLARED.name} and no longer differs; delete the entry."
        for kind, repository, name in sorted(set(declared) - found)
    ]
    return lines


def _undeclared(kind: str, repository: str, name: str, verdict: Verdict | None) -> str:
    """One undeclared difference, said the way its kind reads.

    An unpaired repository names both row counts rather than a field, because
    the counts are the finding: there is no field to point at, and "the rows do
    not pair" without them says nothing a reader can act on.
    """
    if kind != UNPAIRED:
        return (
            f"{kind} `{repository}.{name}` differs from the fork and is not "
            f"declared in {DECLARED.name}."
        )
    counts = ""
    if verdict is not None:
        counts = f" -- ours has {verdict.ours_rows} rows, theirs {verdict.theirs_rows}"
    return (
        f"unpaired `{repository}` has no row the fork's rows pair with{counts}, "
        f"so none of its fields was compared. Declare it in {DECLARED.name} or "
        f"give the two sides a key in common."
    )
