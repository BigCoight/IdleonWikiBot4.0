"""What the shipped-name resolver reached, and what it could not.

The other tools in this package are the cyclical half of the project: they
propose, a human confirms, and the confirmed answer makes the next proposal
better. **This one proposes nothing.** Naming an internal id from the game's own
definition tables is a lookup, applied directly, so there is nothing here for
anybody to confirm.

It exists for the other half of that: *report what it cannot name*. A
resolver that quietly returns nothing for 260 rows turns a gap you could see into
one you cannot, and those rows are the interesting ones -- the nine storage bags
the game ships but has not released, the four companions with no monster behind
them, the twelve monsters that appear in a drop table and in no definition.

Read it as a census, not a to-do list. Several of the unnamed groups are unnamed
for a good reason, and the report says which:

* a key that is not an id at all -- ``DetDropsRepo`` is keyed by whatever drops
  an item, and 44 of those are drop tables rather than items;
* padding the game ships on purpose -- ``Filler``, ``Nothing``, ``frogFiller1b``;
* content shipped but not released, which has a row and no definition yet.

Run it with ``python -m idleonwikibot.core.tools.reports.shipped_names --version 1.20a``.
"""

from __future__ import annotations

import argparse
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

#: Where the census goes. Prose for a human, like the other tools' output.
REPORT = paths.REPORTS_ROOT / "shipped-names.md"

#: Fields a model may carry its own id under, most specific first. The resolver
#: works from the repository's key, which the ordered view does not keep, so the
#: report reads the id back off the row to say *which* rows went unnamed.
ID_FIELDS = (
    "internal_name",
    "item",
    "monster",
    "enemy",
    "pet_id",
    "bag",
    "id",
    "name",
)


@dataclass
class Census:
    """One repository's tally."""

    repository: str
    source: NameSource
    rows: int = 0
    named: int = 0
    unnamed: list[str] = field(default_factory=list)

    @property
    def coverage(self) -> float:
        return 100.0 * self.named / self.rows if self.rows else 0.0


def row_id(row: Model) -> str:
    """The row's own internal id, for reporting.

    Falls back to the model's repr rather than to an empty string: a row this
    cannot identify is a row the report would otherwise list as a blank line,
    which reads as though nothing is wrong with it.
    """
    for name in ID_FIELDS:
        value = getattr(row, name, None)
        if isinstance(value, str) and value:
            return value
    return repr(row)[:60]


def gather(version: Version) -> list[Census]:
    """Build every opted-in repository and tally what got a name."""
    loader = Loader.for_version(version)
    census: list[Census] = []
    for repo_cls in all_repositories():
        if repo_cls.names_from is None:
            continue
        if not repo_cls(version).sections_present():
            continue
        repo = loader.get(repo_cls)
        tally = Census(repo_cls.__name__, repo_cls.names_from)
        for row in repo.as_list:
            tally.rows += 1
            if getattr(row, "display_name", None):
                tally.named += 1
            else:
                tally.unnamed.append(row_id(row))
        census.append(tally)
    return sorted(census, key=lambda entry: -entry.named)


def render(version: Version, census: Iterable[Census]) -> str:
    """The report, as markdown."""
    entries = list(census)
    names = Loader.for_version(version).get(DisplayNameRepo)
    rows = sum(entry.rows for entry in entries)
    named = sum(entry.named for entry in entries)

    lines = [
        f"# Shipped names, {version.version}",
        "",
        "The game ships a display name for most internal ids, in seven tables it",
        "already extracts. This is what reading them reached.",
        "",
        "**Nothing here is a proposal.** The join is the game's own, so it is",
        "applied directly rather than confirmed by hand. The",
        "list of unnamed rows is the point of the document: a gap you can see is",
        "worth more than one hidden behind a plausible-looking id.",
        "",
        f"- **{named} of {rows} rows named** across {len(entries)} repositories",
        f"- {names.count(NameSource.ITEM)} ids nameable as items, "
        f"{names.count(NameSource.MONSTER)} as monsters",
        "",
        "## By repository",
        "",
        "| Repository | Namespace | Rows | Named | Unnamed | Coverage |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for entry in entries:
        lines.append(
            f"| `{entry.repository}` | {entry.source.value} | {entry.rows} | "
            f"{entry.named} | {len(entry.unnamed)} | {entry.coverage:.1f}% |"
        )
    lines += [
        f"| **Total** | | **{rows}** | **{named}** | **{rows - named}** | "
        f"**{100.0 * named / rows if rows else 0:.1f}%** |",
        "",
        "Rows, not keys: the ordered export holds the game's padding and its",
        "repeats, and both of those are rows the resolver had to decide about.",
        "",
        "## What has no shipped name",
        "",
    ]
    if not any(entry.unnamed for entry in entries):
        lines.append("Nothing. Every row in every opted-in repository got a name.")
    for entry in entries:
        if not entry.unnamed:
            continue
        unique = sorted(set(entry.unnamed))
        lines += [
            f"### `{entry.repository}` -- {len(entry.unnamed)} row(s), "
            f"{len(unique)} distinct id(s)",
            "",
            ", ".join(f"`{name}`" for name in unique),
            "",
        ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20a")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    version = Version(args.version, args.sections_root)
    census = gather(version)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(version, census), encoding="utf-8")

    rows = sum(entry.rows for entry in census)
    named = sum(entry.named for entry in census)
    print(f"{named} of {rows} rows named across {len(census)} repositories")
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
