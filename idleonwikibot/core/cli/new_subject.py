"""``new-subject`` -- start a wiki subject from its repositories, or from a section.

A subject is the wiki page a set of repositories makes (``core/wiki/subject.py``).
This writes the first draft of one: the subject's module, with one table per
repository and **one column per model field, row 0's value written beside it**;
a test; the notes page's first text; its ``wiki/_pages.json`` entry; and the
data page's row in ``docs/publishing-to-the-wiki.md``. The files pass
``pytest``, ``ruff`` and ``mypy`` as generated.

``--section`` writes the model and the repository first, as ``new-repo`` does,
and declares the subject over the repository it wrote.

**A column's kind is a first guess, from the field's type**, and marked as one:
a count or a number is an amount, a text the game writes is game text, a list a
list. Whether an amount is a chance, a price written in full or a level is
read off the value beside it, which is the part only a person can do.

**Nothing is overwritten.** A file that exists stops the run, naming it.
"""

from __future__ import annotations

import argparse
import json
import re
import types
import typing
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.cli import new_repo
from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.paths import DOCS_ROOT, PACKAGE_ROOT, REPO_ROOT
from idleonwikibot.repos import registry
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.version import Version

#: Where a subject's module goes.
SUBJECTS = PACKAGE_ROOT / "core" / "wiki" / "subjects"
#: The table of data pages a patch day republishes, which a new page joins.
PUBLISHING = DOCS_ROOT / "publishing-to-the-wiki.md"
#: The local copies of wiki pages, and the map from title to file.
PAGES = REPO_ROOT / "wiki"
#: How many characters of row 0's value the comment beside a column shows.
CELL_LIMIT = new_repo.CELL_LIMIT
#: Field names whose text is a description: drawn as game text, not a plain word.
PROSE = ("desc", "description", "text", "bonus", "effect", "info", "hint")


class AlreadyThere(Exception):
    """A file this would write already exists."""


@dataclass(frozen=True)
class Column:
    """One drafted column: its kind's name, heading, field and row 0's value."""

    kind: str
    head: str
    field: str
    sample: str


@dataclass(frozen=True)
class Drafted:
    """One drafted table: its name, repository, key and columns."""

    name: str
    repo: type[Repository[Any]]
    key: str
    columns: list[Column]


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    new = subcommands.add_parser(
        "new-subject",
        help="Write a wiki subject, its test, its notes page and its docs row "
        "from repositories, or from a section (writing the repository first).",
    )
    new.add_argument("name", help="The subject's class name, the wiki module's: JadeEmporium.")
    new.add_argument(
        "--repo",
        help="The repositories its tables draw, comma-separated: JadeEmporiumUpgradeRepo.",
    )
    new.add_argument(
        "--section",
        help="Start from this section instead: writes its model and repository first, as new-repo does.",
    )
    new.add_argument("--model", help="With --section: the model's class name; the subject's by default.")
    new.add_argument("--category", help="With --section: the export category.")
    new.add_argument("--area", default=new_repo.DEFAULT_AREA, help="With --section: the models/ and repos/ folder.")
    add_version(new)
    add_common(new)
    add_archive_root(new)
    new.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if not args.name.isidentifier() or not args.name[0].isupper():
        return fail(f"{args.name!r} is not a class name; give it in CamelCase, as the wiki's module is named")
    if bool(args.repo) == bool(args.section):
        return fail("give --repo (existing repositories) or --section (a new one), not both and not neither")
    try:
        _directory, resolved = sections_for(Archive(args.archive_root), args.version, args.sections_root)
    except (NotExtracted, MissingArtefact) as error:
        return fail(error)
    if args.section:
        written = new_repo.run(argparse.Namespace(**{**vars(args), "name": args.model or args.name}))
        if written:
            return written
        registry.all_repositories.cache_clear()
        names = [f"{args.model or args.name}Repo"]
    else:
        names = [one.strip() for one in args.repo.split(",") if one.strip()]
    try:
        repos = [registry.by_name(one) for one in names]
        source = Source.for_version(Version(resolved.label, args.sections_root))
        tables = [_draft(args.name, repo, source) for repo in repos]
        files = _files(args.name, tables, resolved.label)
        _check_free([path for path, _text in files])
    except (KeyError, AlreadyThere, ValueError) as error:
        return fail(error)
    for path, text in files:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {_shown(path)}")
    _add_entries(args.name)
    print(f"added {_title(args.name)} to {PUBLISHING.relative_to(REPO_ROOT)} and its notes page to wiki/_pages.json")
    print()
    print("Each column's kind is a first guess from its field's type: read the value beside it.")
    print("Then run the gate, and look at it on the wiki:")
    print(f"    .venv/Scripts/python.exe -m pytest tests/test_subject_{_snake(args.name)}.py")
    print(f"    .venv/Scripts/python.exe -m idleonwikibot wiki-preview {args.name}")
    return 0


def _snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _spaced(name: str) -> str:
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)


def _title(name: str) -> str:
    return f"Module:{name}/data.json"


def _kind(annotation: Any, field: str) -> str:
    """The first guess at a field's column kind, from its type."""
    names = {getattr(one, "__name__", str(one)) for one in _flat(annotation)}
    if names & {"list", "tuple", "Sequence"}:
        return "list_of"
    if "LevelCurve" in names:
        return "per_level"
    if names & {"int", "float"}:
        return "amount"
    if names & {"bool"}:
        return "plain"
    return "text" if field in PROSE or field.endswith(PROSE) else "plain"


def _flat(annotation: Any) -> list[Any]:
    """An annotation's types, unions and ``Annotated`` unwrapped."""
    origin = typing.get_origin(annotation)
    if origin is typing.Annotated:
        return _flat(typing.get_args(annotation)[0])
    if origin in (typing.Union, types.UnionType):
        return [one for arg in typing.get_args(annotation) for one in _flat(arg)]
    if origin is not None:
        return [origin]
    return [annotation]


def _sample(value: Any) -> str:
    text = str(getattr(value, "raw", value)).replace("\n", " ")
    return text if len(text) <= CELL_LIMIT else text[: CELL_LIMIT - 1] + "…"


def _draft(subject: str, repo: type[Repository[Any]], source: Source) -> Drafted:
    """One table over one repository: a column per model field, row 0 beside each."""
    model = repo.model_class()
    rows = [one for _key, one in source.repo(repo).items()]
    if not rows:
        raise ValueError(f"{repo.__name__} has no rows on this build; declare it by hand")
    first = rows[0]
    fields = {name: info for name, info in model.model_fields.items() if not name.startswith("_")}
    key = "name" if "name" in fields else next(iter(fields))
    # The key first: it names the row, and a card leads with its name.
    ordered = [key, *(name for name in fields if name != key)]
    columns = [
        Column(_kind(fields[name].annotation, name), name.replace("_", " ").title(), name,
               _sample(getattr(first, name)))
        for name in ordered
        if not name.startswith(("filler", "unread_"))
    ]
    thing = model.__name__.removeprefix(subject) or model.__name__
    table = _snake(thing)
    return Drafted(table if table.isidentifier() else "rows", repo, key, columns)


def _column_line(column: Column) -> str:
    if column.kind == "list_of":
        call = f'col.list_of("{column.head}", "{column.field}", col.plain())'
    else:
        call = f'col.{column.kind}("{column.head}", "{column.field}")'
    return f"            # Row 0: {column.sample!r}\n            {call},"


def _subject_module(name: str, tables: Sequence[Drafted], label: str) -> str:
    imports = sorted({f"from {t.repo.__module__} import {t.repo.__name__}" for t in tables})
    blocks = []
    for table in tables:
        columns = "\n".join(_column_line(one) for one in table.columns)
        blocks.append(
            f'    {table.name} = Table(\n'
            f'        {table.repo.__name__}, key="{table.key}", caption="{_spaced(table.name.title().replace("_", ""))}",\n'
            f'        columns=[\n{columns}\n        ],\n    )'
        )
    body = "\n\n".join(blocks)
    return f'''"""``{_title(name)}``: TODO say what its tables show.

Drafted by ``new-subject`` from {", ".join(f"`{t.repo.__name__}`" for t in tables)} on build
{label}: one column per model field, row 0's value beside each. Choose each
column's kind, heading and order by reading it, and drop what the page does
not show.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
{chr(10).join(imports)}


class {name}(Subject):
    """TODO: what the wiki shows of {_spaced(name)}."""

{body}
'''


def _test_module(name: str, label: str) -> str:
    module = _snake(name)
    return f'''"""{_spaced(name)}'s declared tables on build {label}.

A column with nothing in any row draws an empty column on the wiki: it names
the wrong field, or one the build never fills.
"""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.{module} import {name}
from idleonwikibot.repos.version import Version


def test_every_column_has_a_value(extracted: Callable[[str], Version]) -> None:
    assert {name}(Source.for_version(extracted("{label}")), "{label}").empty_columns() == []


def test_every_table_has_rows(extracted: Callable[[str], Version]) -> None:
    page = {name}(Source.for_version(extracted("{label}")), "{label}").page()
    tables = json.loads(page.text)["_tables"]
    assert all(table["rows"] for table in tables.values())
'''


def _notes_page(name: str, tables: Sequence[Drafted]) -> str:
    """The notes page's first text: what it is for, how to add a note, the tables an editor can note."""
    listed = "\n".join(
        f"* <code>{t.name}</code>: row = the row's {t.key.replace('_', ' ')}; columns "
        + ", ".join(f"<code>{c.field}</code>" for c in t.columns)
        for t in tables
    )
    return f'''{{{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained. IdleonWikiBot never writes this page.
| content = Anything the {_spaced(name)} tables need that the game does not state. [[Module:GameTable]] reads this page's text for the tables [[Module:{name}/data.json]] declares: saving it updates every table that draws the row.
}}}}

One <code>{{{{tl|TableNote}}}}</code> per line: the table, the row, and each column to show your own text in. See [[Template:TableNote]] for the parameters. A note holds only what the game does not say: a link, a remark, a name the game lacks.

== How to add a note ==
# Edit this page.
# Add one line inside the table below, before <code><nowiki>|}}</nowiki></code>: <code><nowiki>{{{{TableNote|table|row|column=text}}}}</nowiki></code>.
# Save. Every table that draws that row shows it.

The tables and their columns:
{listed}

A line that matches no row, or a call missing its closing
<code><nowiki>}}}}</nowiki></code>, is shown in red under the tables that read this page.

{{| class="wikitable sortable"
! Table !! Row !! Note
|}}
'''


def _notes_file(name: str) -> Path:
    return PAGES / f"Data_{_spaced(name).replace(' ', '_')}_Notes.wiki"


def _files(name: str, tables: Sequence[Drafted], label: str) -> list[tuple[Path, str]]:
    return [
        (SUBJECTS / f"{_snake(name)}.py", _subject_module(name, tables, label)),
        (REPO_ROOT / "tests" / f"test_subject_{_snake(name)}.py", _test_module(name, label)),
        (_notes_file(name), _notes_page(name, tables)),
    ]


def _check_free(paths: Sequence[Path]) -> None:
    taken = [one for one in paths if one.exists()]
    if taken:
        listed = "\n".join(f"    {_shown(one)}" for one in taken)
        raise AlreadyThere(f"These already exist and nothing is overwritten:\n{listed}")


def _shown(path: Path) -> Path:
    """A path as a message names it: from the checkout's root where it is inside it."""
    return path.relative_to(REPO_ROOT) if path.is_relative_to(REPO_ROOT) else path


def _add_entries(name: str) -> None:
    """The notes page in ``wiki/_pages.json``, the data page in the publishing table."""
    manifest = PAGES / "_pages.json"
    entries = json.loads(manifest.read_text(encoding="utf-8"))
    notes = f"Data:{_spaced(name)} Notes"
    if not any(one["title"] == notes for one in entries):
        entries.append({"file": _notes_file(name).name, "title": notes})
        manifest.write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    text = PUBLISHING.read_text(encoding="utf-8")
    row = f"| `{_title(name)}` | none: drawn from the JSON |"
    if row in text:
        return
    lines = text.split("\n")
    rows = [at for at, line in enumerate(lines) if re.match(r"^\| `Module:[^`]+/data\.json` \|", line)]
    if not rows:
        raise ValueError(f"{PUBLISHING.name} has no table of data pages to add {_title(name)} to")
    lines.insert(rows[-1] + 1, row)
    PUBLISHING.write_text("\n".join(lines), encoding="utf-8")


__all__ = ["AlreadyThere", "add_parser", "run"]
