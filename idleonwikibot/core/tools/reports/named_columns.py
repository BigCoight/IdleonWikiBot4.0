"""Which of this project's names for a column say what they rest on.

:mod:`unnamed_columns` asks the opposite question and asks it of the game: a
column read through a field called ``x7`` is one nobody has worked out, and it
goes on the developer's list. This module asks it of this project. **A field
bound to a
column by position has no name from the game at all** -- the game gave it a
number -- so every name on one of them was chosen here, and a reader cannot
tell a name that was measured from a name that sounded right.

That is not a theoretical gap. ``StampData`` carries ``material_cost_exponent``
on a column the game uses as the *base* of a power, in the same file whose
docstring says four of these are unworked, and the two read identically.

**The evidence line is the whole mechanism.** A named positional field carries a
``#:`` comment saying what reads the column and what it does with it; a field
without one is inherited until somebody checks it. Nothing here refuses a field
for lacking one -- a census that fails the build would be answered by writing a
sentence rather than by taking a measurement, which is the failure it exists to
catch. What it does is count them and print them.

**A comment is not evidence because it is long.** The line has to name what
reads the column: the game's own function, the wiki template publishing it, or
the property that holds across every row. A restatement of the field's own name
passes this census and answers nobody, and the census cannot tell the two apart
-- a reader can, which is why the report prints the line rather than a tick.
"""

from __future__ import annotations

import argparse
import ast
import inspect
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.tools.reports.unnamed_columns import PLACEHOLDER, row_models
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models.items.stamp_item import StampData
from idleonwikibot.models.world_2.post_office.post_office_order import PostOfficeExtra
from idleonwikibot.models.world_7.spelunking.spelunking_lore.chapter import (
    SpelunkingChapterBonus,
)
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.registry import all_repositories

REPORT = paths.REPORTS_ROOT / "named-columns.md"

#: Models whose every field is a position in a packed value rather than a column
#: of a row. They cannot declare ``column(n)`` -- there is no row to count along
#: -- so nothing derives them, and without this list the census would miss the
#: model that made it necessary. ``StampData`` unpacks a comma-separated
#: description line, ``PostOfficeExtra`` and ``SpelunkingChapterBonus`` are groups that
#: repeat along one row, and ``Scaling`` holds the two arguments a curve is
#: called with. **A model belongs here only where the game wrote its values in an
#: order and nothing else**; a model assembled from several sources is not
#: positional and its names are not this census's business.
PACKED: tuple[type[Model], ...] = (StampData, PostOfficeExtra, SpelunkingChapterBonus, Scaling)

#: What an attribute comment opens with. Sphinx's spelling, and the one the
#: models already use everywhere they document a field.
EVIDENCE = "#:"

#: How a field says its name came from the game's author rather than from a
#: reading here. Written as prose so it reads in the source, and matched as a
#: constant so the census can count it: **a name with an author behind it and a
#: name somebody worked out are not worth the same**, and until this existed a
#: reader could not tell them apart on the field.
AUTHORED = "The developer's notes"


@dataclass(frozen=True, slots=True)
class NamedColumn:
    """One field this project named, and the evidence beside it."""

    section: str
    model: str
    field: str
    #: Which position of the row it reads, or None for a packed model, whose
    #: fields do not stand one to a value -- a `Scaling` is one field over three
    #: of them, and numbering them off would print a column the game has not got.
    column: int | None
    #: The ``#:`` block above the field, joined into one line. Empty where the
    #: field has none, which is what makes it inherited rather than measured.
    evidence: str

    @property
    def backed(self) -> bool:
        return bool(self.evidence)

    @property
    def authored(self) -> bool:
        """Whether the evidence is the game's author rather than a reading here."""
        return AUTHORED in self.evidence


def _comments(model: type[Model]) -> dict[str, str]:
    """The ``#:`` block above each field of one model, by field name.

    Read from the source rather than from the model, because pydantic keeps no
    record of a comment: ``Field(description=...)`` would survive to runtime and
    is not what any of these models use.

    Returns:
        Field name to the comment above it, joined into one line. Fields with no
        comment are absent rather than empty, so a caller cannot confuse "no
        comment" with "a comment that says nothing".
    """
    try:
        source = inspect.getsource(model)
    except (OSError, TypeError):
        return {}
    lines = source.splitlines()
    tree = ast.parse(inspect.cleandoc(source) if source[0].isspace() else source)
    body = next((n for n in tree.body if isinstance(n, ast.ClassDef)), None)
    if body is None:
        return {}
    found: dict[str, str] = {}
    for node in body.body:
        if not isinstance(node, ast.AnnAssign) or not isinstance(node.target, ast.Name):
            continue
        said: list[str] = []
        at = node.lineno - 2
        while at >= 0 and lines[at].strip().startswith(EVIDENCE):
            said.insert(0, lines[at].strip().removeprefix(EVIDENCE).strip())
            at -= 1
        if said:
            found[node.target.id] = " ".join(said)
    return found


def _table(repo: type[AnyRepository]) -> str:
    """Which table a repository's columns sit in, for a reader's context.

    Named loosely on purpose, and this is the one place it may be.
    :func:`unnamed_columns.section_of` refuses a repository that reads two
    sections without saying which its columns are in, because that document
    hands the developer an address and a wrong one is worse than a gap. Nothing
    here is addressed to anybody outside this project, so a repository reading
    two sections is listed against both rather than stopping the census.
    """
    if repo.columns_from is not None:
        return repo.columns_from
    return " / ".join(repo.sections) if repo.sections else repo.__name__


def gather() -> list[NamedColumn]:
    """Every positional field carrying a name this project chose.

    A placeholder -- ``x1``, ``i9`` -- is left out: it makes no claim, and the
    question about it is the developer's rather than this project's.
    """
    found: list[NamedColumn] = []
    seen: set[tuple[str, str]] = set()

    def add(section: str, model: type[Model], field: str, column: int | None) -> None:
        if PLACEHOLDER.fullmatch(field) or (model.__name__, field) in seen:
            return
        seen.add((model.__name__, field))
        found.append(
            NamedColumn(
                section=section,
                model=model.__name__,
                field=field,
                column=column,
                evidence=_comments(model).get(field, ""),
            )
        )

    for repo in all_repositories():
        section = _table(repo)
        for model in row_models(repo.model_class()):
            for field, column in model.columns.items():
                add(section, model, field, column)
    for model in PACKED:
        # Only the fields the model declares: one it inherits (`BonusCurved.bonus_curve`) is built from the
        # packed values, not packed among them.
        inherited = {field for base in model.__bases__ if issubclass(base, Model) for field in base.model_fields}
        for field in model.model_fields:
            if field not in inherited:
                add(f"packed into `{model.__name__}`", model, field, None)
    return sorted(found, key=lambda one: (one.section, one.model, one.column or -1))


def _at(column: int | None) -> str:
    """A column number, or a dash where the field does not stand at one."""
    return "--" if column is None else str(column)


def render(census: list[NamedColumn]) -> str:
    """The census as a markdown document, the unbacked names first."""
    backed = [one for one in census if one.backed]
    inherited = [one for one in census if not one.backed]
    authored = [one for one in backed if one.authored]
    lines = [
        "# The names this project gave to the game's columns",
        "",
        "Generated by `python -m idleonwikibot.core.tools.reports.named_columns`.",
        "Do not hand-edit: write the evidence on the field and regenerate.",
        "",
        f"**{len(census)} fields read a column by position**, so the game named "
        f"none of them. **{len(backed)}** say what the name rests on and "
        f"**{len(inherited)}** do not.",
        "",
        f"Of the {len(backed)}, **{len(authored)}** carry the game author's own "
        f"words from `docs/developer-notes.md` and "
        f"**{len(backed) - len(authored)}** carry this project's reading of the "
        f"game's code or the wiki's tables. Both are evidence and they are not "
        f"the same evidence, which is why the line is printed rather than "
        f"ticked.",
        "",
        "An inherited name is not a wrong one. It is one nobody has checked, and",
        "it reads exactly like a measured one -- which is the whole reason this",
        "is counted. What settles a name is the game's own code reading the",
        "column, the wiki publishing it, or a property that holds across every",
        "row that carries it.",
        "",
        "## Named, with nothing yet saying why",
        "",
        "| Section | Field | Column |",
        "| --- | --- | ---: |",
    ]
    lines += [
        f"| `{one.section}` | `{one.model}.{one.field}` | {_at(one.column)} |"
        for one in inherited
    ]
    lines += [
        "",
        "## Named, with the evidence beside the field",
        "",
        "| Section | Field | Column | What backs it |",
        "| --- | --- | ---: | --- |",
    ]
    lines += [
        f"| `{one.section}` | `{one.model}.{one.field}` | {_at(one.column)} | "
        f"{one.evidence} |"
        for one in backed
    ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    census = gather()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(census), encoding="utf-8")

    backed = sum(1 for one in census if one.backed)
    authored = sum(1 for one in census if one.authored)
    print(
        f"{len(census)} names on positional columns, {backed} with evidence, "
        f"{authored} of them the author's own"
    )
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
