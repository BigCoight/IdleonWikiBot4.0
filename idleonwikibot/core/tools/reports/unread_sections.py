"""Which of the game's tables nothing in this project reads.

The port tracker answers "how much of 3.0 is done". This answers a different and
larger question: **how much of the game is modelled at all.** They are not the
same, and the difference is easy to miss -- 3.0's reader could name **131** of
the game's tables, and the game ships **310**. Finishing the port therefore
finishes 3.0's coverage, not the game's.

So this sweeps the other way round: every extracted section, minus every section
some repository declares, is a table nobody has looked at. It is a starting
point for a person, not a verdict -- plenty of what it lists is interface
scaffolding that no wiki would ever show.

**The shape hint is a hint.** Where a section's rows are all the same width, the
report says which existing models read rows of that width. **A width match is a
coincidence until somebody reads the contents.** It is offered because it costs nothing and occasionally saves an hour
-- `ArmoryUpg` is ten columns wide, and so are the three levelled-upgrade tables
already ported -- and never as a reason to bind anything.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.store import generated_files
from idleonwikibot.repos._core.version import Version

#: How many of a row's values to show. Enough to tell a description table from a
#: table of coordinates, few enough to stay on one line.
SAMPLE_VALUES = 6

#: How long one sampled value may run before it is cut.
VALUE_WIDTH = 44

#: How many same-width models to name. Six columns is a common shape and nine
#: models read it; the point is to prompt a look, not to list everything.
HINT_MODELS = 3


@dataclass
class Unread:
    """One section nothing reads, and what can be said about it cheaply."""

    name: str
    rows: int
    #: Row widths and how many rows have each, where the section is a list of
    #: lists. Empty for a mapping or a list of bare values.
    widths: Counter[int] = field(default_factory=Counter)
    sample: list[str] = field(default_factory=list)
    #: Whether 3.0's reader could name this table at all.
    known_to_the_fork: bool = False
    #: Models that read rows of the same fixed width. A hint, never evidence.
    same_width_as: list[str] = field(default_factory=list)

    @property
    def width(self) -> int | None:
        """The row width, where every row has the same one."""
        return next(iter(self.widths)) if len(self.widths) == 1 else None


def sections_read(version: str | Version) -> set[str]:
    """Every section some repository declares, prefixes expanded.

    Args:
        version: The build whose section list a declared **prefix** is expanded
            against. It is the build being reported on. Expanded against
            whichever build this module named for itself, a report on any other
            build expands `ItemDetailRepo`'s prefix against a different build's
            tables and calls the difference unread. A label is read from
            the checkout's sections; a ``Version`` from wherever it was opened.
    """
    from idleonwikibot.repos._core.registry import all_repositories

    found: set[str] = set()
    prefixes: list[str] = []
    for repo in all_repositories():
        found.update(repo.sections)
        prefix = getattr(repo, "section_prefix", None)
        if prefix:
            prefixes.append(str(prefix))
    if prefixes:
        for name in extracted_sections(version):
            if any(name.startswith(prefix) for prefix in prefixes):
                found.add(name)
    return found


def extracted_sections(version: str | Version) -> set[str]:
    """Every section the extractor wrote, leaving out its own bookkeeping files.

    Raises:
        FileNotFoundError: If that build has not been extracted here, naming the
            command that writes it. **An empty set is never the answer.** It
            reads as "the extractor wrote nothing", which is a different claim
            and a false one, and it makes every proportion computed from it --
            *read of total* -- come out as nought over nought rather than as a
            question nobody can answer yet.
    """
    directory = (version if isinstance(version, Version) else Version(version)).directory
    return {
        path.stem for path in generated_files.json_files(directory) if not path.stem.startswith("_")
    }


def widths_by_model() -> dict[int, list[str]]:
    """Fixed row widths to the models that read them."""
    from idleonwikibot.repos._core.registry import all_repositories

    found: dict[int, list[str]] = {}
    for repo in all_repositories():
        model = repo.model_class()
        width = model.meta_options.width
        if width is not None:
            found.setdefault(width, []).append(model.__name__)
    return {width: sorted(set(names)) for width, names in found.items()}


def gather(version: str, fork: Path | None) -> list[Unread]:
    """Every unread section, widest first."""
    from idleonwikibot.core.tools.port import port as porter

    nameable: set[str] = set()
    if fork is not None:
        porter.FORK = fork
        nameable = set(porter.section_map().values())

    by_width = widths_by_model()
    read = sections_read(version)
    found = []
    for name in sorted(extracted_sections(version) - read):
        data = json.loads(generated_files.read_bytes(paths.SECTIONS_ROOT / version / f"{name}.json"))
        entry = Unread(
            name=name,
            rows=len(data) if isinstance(data, (list, dict)) else 1,
            known_to_the_fork=name in nameable,
        )
        # A handful of sections are a bare value rather than a table -- `test`
        # is the string "Test v2". Treated as one row so the report says so
        # rather than raising on the shape it did not expect.
        if isinstance(data, dict):
            rows: list[Any] = list(data.values())
        elif isinstance(data, list):
            rows = data
        else:
            rows = [data]
        for row in rows:
            if isinstance(row, list):
                entry.widths[len(row)] += 1
        entry.sample = _sample(rows[0] if rows else None)
        if entry.width is not None:
            entry.same_width_as = by_width.get(entry.width, [])
        found.append(entry)
    return sorted(found, key=lambda one: (-one.rows, one.name))


def _sample(row: Any) -> list[str]:
    """A row's first few values, cut short, as text."""
    values = row if isinstance(row, list) else [row]
    out = []
    for value in values[:SAMPLE_VALUES]:
        text = json.dumps(value) if not isinstance(value, str) else value
        out.append(text if len(text) <= VALUE_WIDTH else text[: VALUE_WIDTH - 1] + "…")
    return out


def render(found: list[Unread], version: str) -> str:
    """The document."""
    read = len(sections_read(version) & extracted_sections(version))
    total = len(extracted_sections(version))
    fresh = [one for one in found if not one.known_to_the_fork]
    lines = [
        f"# Tables nothing reads, {version}",
        "",
        "The port tracker answers how much of 3.0 is done. This answers a larger",
        "question: how much of the *game* is modelled at all.",
        "",
        f"- **{read} of {total} tables are read** by a repository.",
        f"- **{len(found)} are not.**",
        f"- **{len(fresh)} of those were never within 3.0's reach either** -- its",
        "  reader could name 131 tables, so finishing the port finishes 3.0's",
        "  coverage, not the game's.",
        "",
        "Plenty below is interface scaffolding no wiki would show. The list is a",
        "starting point for a person, not a verdict.",
        "",
        "**A width match is a hint and nothing more.** Where every row of a table",
        "is the same width, the models that read rows of that width are named --",
        "it costs nothing and occasionally saves an hour. It is not a reason to",
        "bind anything: 127 asset families match some",
        "table's row count exactly, and nearly all of it meant nothing.",
        "",
        "| Table | Rows | Shape | First row |",
        "| --- | ---: | --- | --- |",
    ]
    for one in found:
        if one.width is not None:
            shape = f"{one.width} wide"
            if one.same_width_as:
                # Named at most a few: a common width matches nine models and
                # listing them all turns a hint into a wall.
                shown = one.same_width_as[:HINT_MODELS]
                shape += f", as `{'`, `'.join(shown)}`"
                if len(one.same_width_as) > HINT_MODELS:
                    shape += f" and {len(one.same_width_as) - HINT_MODELS} more"
        elif one.widths:
            shape = f"ragged, {min(one.widths)}-{max(one.widths)}"
        else:
            shape = "values, not rows"
        sample = ", ".join(f"`{value}`" for value in one.sample) or "--"
        lines.append(f"| `{one.name}` | {one.rows} | {shape} | {sample} |")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20a")
    parser.add_argument(
        "--source",
        type=Path,
        default=None,
        help="The 3.0 tree, to say which tables it could name. Optional.",
    )
    args = parser.parse_args()

    found = gather(args.version, args.source)
    out = paths.REPORTS_ROOT / "unread-sections.md"
    out.write_text(render(found, args.version), encoding="utf-8")

    read = len(sections_read(args.version) & extracted_sections(args.version))
    fresh = sum(1 for one in found if not one.known_to_the_fork)
    print(f"tables read by a repository : {read}")
    print(f"tables nothing reads        : {len(found)}")
    if args.source is not None:
        print(f"  never within 3.0's reach  : {fresh}")
    print(f"-> {out}")


if __name__ == "__main__":
    main()
