"""``new-repo`` -- start a data type from the section it reads.

`docs/adding-a-data-type.md` says the whole workflow is *write a model, write a
repository, done*. This writes the first draft of both, plus the test, from the
game's own data.

**The boilerplate was never the slow part.** Reading row 0 and working out what
column 3 means is. So this does not emit a blank skeleton: it reads the real
section, takes row 0, and writes one `column(n)` per cell **with that cell's
actual value beside it as a comment**. Naming a column then becomes reading
rather than guessing, which is the only part a person can do and this cannot.

**Types are left as a marked decision, never inferred.** A column of `"500"`
looks like a `Count` and a column of `"0"` looks like a `Flag`, and both
readings are wrong often enough to matter -- `lvReqToCraft` is an integer for
craftable items and the string `DUNGEON` for 82 others, and forcing the whole
field through an integer type that returns `-1` records a crafting level of -1
on all 82, silently. **A plausible answer in the wrong place is worse than a
blank**, because it looks like somebody decided.

So every generated field carries `DisplayText` and a `TODO` naming what the game
actually had there. The file does not pretend to be finished.

**Nothing is overwritten.** A file that exists stops the command, naming it. The
alternative is a generator that can eat an afternoon's work, and this one is
reachable from a button in the app.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.cli import new_declared
from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.text import snake
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

#: How many of row 0's cells to show in the comment beside each column. The
#: game's longer strings are whole sentences and one of those makes the line
#: unreadable, which is the same limit the question generator settled on.
CELL_LIMIT = 40

#: The default place a new model and repository go when nothing says otherwise.
#: Named because a person who has not chosen yet should still get a file that
#: imports, and `misc` is where the tree already puts the unsorted ones.
DEFAULT_AREA = "misc"


class AlreadyThere(Exception):
    """A file this would write already exists. Nothing is overwritten, ever."""


@dataclass(frozen=True, slots=True)
class Plan:
    """The three files a new data type is, and what goes in them."""

    model_path: Path
    repo_path: Path
    test_path: Path
    model: str
    repo: str
    test: str

    def paths(self) -> tuple[Path, ...]:
        return (self.model_path, self.repo_path, self.test_path)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    new = subcommands.add_parser(
        "new-repo",
        help="Write a model, a repository and a test for one section.",
    )
    new.add_argument(
        "name",
        help="The model's class name, e.g. JadeEmporiumUpgrade: the game system, then the thing.",
    )
    new.add_argument(
        "--rule",
        help="Write a declared repository instead: the rules fact's branch it runs, "
        "<module>:<FACT>.<Branch> (idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules:CAVERNS_SHOP_COSTS.Cost_FountainUPG).",
    )
    new.add_argument("--over", help="With --rule: the repository whose rows it runs on, <module>:<Class>.")
    new.add_argument("--stepped", action="store_true",
                     help="With --rule: a rule at each step of a save slot (Stepped), not a price (Priced).")
    new.add_argument(
        "--section",
        help="Which extracted section it reads, e.g. JadeUpg. Its row 0 is read "
        "so the generated columns carry the game's real values beside them.",
    )
    new.add_argument(
        "--place",
        default="",
        help="Its system as `overrides/layout/places.toml` lists it, e.g. `Sneaking`. "
        "The places test fails until one is set.",
    )
    new.add_argument(
        "--area",
        default=DEFAULT_AREA,
        help=f"Which subdirectory of models/ and repos/ to write into. "
        f"Defaults to {DEFAULT_AREA}.",
    )
    add_version(new)
    add_common(new)
    add_archive_root(new)
    new.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.rule:
        return _declared(args)
    if not args.section:
        return fail("give --section (a section's rows) or --rule with --over (a rule on another repository's rows)")
    try:
        directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        resolved.report()
    except (NotExtracted, MissingArtefact) as error:
        return fail(error)

    path = directory / f"{args.section}.json"
    if not path.is_file():
        return fail(
            f"{resolved.label} has no section called {args.section!r}.\n"
            f"Find it with:\n"
            f"    python -m idleonwikibot sections --version {resolved.label} "
            f"--match {args.section.lower()}"
        )
    data = json.loads(path.read_text(encoding="utf-8"))
    row = _first_row(data)
    if row is None:
        return fail(
            f"{args.section} is not rows of values -- it is "
            f"{type(data).__name__} -- so there are no columns to bind. Keyed "
            f"sections are written by hand; see docs/adding-a-data-type.md."
        )
    print(f"reading {path}  ({_size(data)})")
    print(f"  row 0 is {len(row)} wide")

    try:
        plan = _plan(args, row)
        _check_free(plan)
    except (AlreadyThere, ValueError) as error:
        return fail(error)

    for target, text in (
        (plan.model_path, plan.model),
        (plan.repo_path, plan.repo),
        (plan.test_path, plan.test),
    ):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        print(f"wrote {target.relative_to(REPO_ROOT)}")

    print()
    print("Every field is `DisplayText` with a TODO: name the columns and pick "
          "their types by reading the values beside them.")
    print("Then run the gate:")
    print("    .venv/Scripts/python.exe -m pytest && "
          ".venv/Scripts/python.exe -m ruff check . && "
          ".venv/Scripts/python.exe -m mypy")
    return 0


def _declared(args: argparse.Namespace) -> int:
    """Write a declared repository and its test (:mod:`core.cli.new_declared`)."""
    if not args.over:
        return fail("--rule needs --over: the repository whose rows the rule runs on")
    try:
        written = new_declared.write(new_declared.resolved(args))
    except (new_declared.Unresolved, FileExistsError) as error:
        return fail(error)
    for path in written:
        print(f"wrote {path.relative_to(REPO_ROOT)}")
    return 0


def _size(data: Any) -> str:
    return f"{len(data)} entries" if isinstance(data, list) else type(data).__name__


def _first_row(data: Any) -> list[Any] | None:
    """Row 0, when the section is rows of values.

    Keyed sections -- items, monsters, dialogue -- are maps of named attributes
    and take aliases rather than columns, which is a different enough shape that
    generating a wrong draft would cost more than generating none.
    """
    if not isinstance(data, list) or not data:
        return None
    row = data[0]
    return row if isinstance(row, list) else None


def _cell(value: Any) -> str:
    """One of row 0's values, short enough to sit in a comment."""
    text = str(value).replace("\n", " ")
    return text if len(text) <= CELL_LIMIT else text[: CELL_LIMIT - 1] + "…"


def _plan(args: argparse.Namespace, row: list[Any]) -> Plan:
    """What to write where, with nothing written yet.

    Built whole before anything touches the disk, so a name that collides on the
    third file does not leave the first two behind.
    """
    if not args.name.isidentifier() or not args.name[0].isupper():
        raise ValueError(
            f"{args.name!r} is not a class name. Give it in CamelCase, as the "
            f"model will be declared: JadeUpgrade, not jade_upgrade."
        )
    module = snake(args.name)
    place = args.place
    return Plan(
        model_path=PACKAGE_ROOT / "models" / args.area / f"{module}.py",
        repo_path=PACKAGE_ROOT / "repos" / args.area / f"{module}_repo.py",
        test_path=REPO_ROOT / "tests" / f"test_{module}.py",
        model=_model(args, row),
        repo=_repo(args, place),
        test=_test(args, row),
    )


def _check_free(plan: Plan) -> None:
    """Refuse if any of the three is already there.

    Raises:
        AlreadyThere: Naming every file that exists, not just the first -- a
            person who has to rerun this wants to know the whole collision.
    """
    taken = [p for p in plan.paths() if p.exists()]
    if not taken:
        return
    listed = "\n".join(f"    {p.relative_to(REPO_ROOT)}" for p in taken)
    raise AlreadyThere(
        f"These already exist and nothing is overwritten:\n{listed}\n"
        f"Pick another name, or delete them yourself if that is what you mean."
    )


def _model(args: argparse.Namespace, row: list[Any]) -> str:
    fields = []
    for index, value in enumerate(row):
        fields.append(
            f"    #: TODO name me. Row 0 has: {_cell(value)!r}\n"
            f"    column_{index}: DisplayText = column({index})"
        )
    body = "\n".join(fields)
    return f'''"""One row of `{args.section}`.

TODO: say what this is, and why it is worth a model of its own.
"""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Flag, Numeric  # noqa: F401


class {args.name}(Model):
    """One entry of `{args.section}`."""

{body}

    class Meta:
        #: A row of a different width is an error rather than a silent misread.
        width = {len(row)}
        # TODO: `match_on = "<field>"` if this model appears inside a list, so an
        # insertion at the front does not report every later slot as changed.
'''


def _repo(args: argparse.Namespace, place: str) -> str:
    module = snake(args.name)
    return f'''"""Every row of `{args.section}`."""

from __future__ import annotations

from idleonwikibot.models.{args.area}.{module} import {args.name}
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class {args.name}Repo(Repository[{args.name}]):
    sections = ("{args.section}",)
    place = Place("{place}")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                entry = {args.name}.from_row(row)
            except ValueError as error:
                # One bad row does not lose the other N. Under --strict this
                # raises; by default it is recorded and the run carries on.
                self.version.problem(f"{args.section} row {{index}}: {{error}}")
                continue
            # TODO: key it on the field that names the row, not on the index.
            self.add(str(index), entry)
'''


def _test(args: argparse.Namespace, row: list[Any]) -> str:
    module = snake(args.name)
    fixture = json.dumps([[str(cell) for cell in row]])
    return f'''"""What `{args.section}` rows mean.

TODO: replace the generated assertion with one that says something. A test that
only checks the row parsed is a test that passes when every field is misnamed.
"""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.models.{args.area}.{module} import {args.name}  # noqa: F401
from idleonwikibot.repos.{args.area}.{module}_repo import {args.name}Repo
from idleonwikibot.repos._core.version import Version

#: Row 0 of the real section, verbatim. A literal rather than the 36 MB bundle,
#: which is how every fixture in this suite works.
ROW = {fixture}


def test_reads_a_row(tmp_path: Path) -> None:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "{args.section}.json").write_text(json.dumps(ROW), encoding="utf-8")

    entries = {args.name}Repo.load(Version("1.00", tmp_path))

    assert len(entries.as_list) == 1
'''


__all__ = ["AlreadyThere", "Plan", "add_parser", "run"]
