"""``new-subject`` -- start a wiki subject from its repositories, or from a section.

A subject is the wiki page a set of repositories makes (``core/wiki/subject.py``).
This writes the first draft of one: the subject's module, with one table per
repository and **one column per model field, row 0's value written beside it**;
a test; the notes page's first text; its ``wiki/_pages.json`` entry; and the
data page's row in ``docs/publishing-to-the-wiki.md``. The files pass
``pytest``, ``ruff`` and ``mypy`` as generated.

``--section`` writes the model and the repository first, as ``new-repo`` does,
and declares the subject over the repository it wrote.

Each column's kind is a first guess from its field's type, and a record is
opened into its sub-fields (``core/wiki/draft_guess.py``): which kind a value
really is, is read off the value beside it, the part only a person can do.

``--draft <file>`` writes a draft's choices instead (``core/wiki/subject_draft.py``,
which the app's subject builder saves): the same writer, so the command and
the app cannot write different files for the same choices.

**Nothing is overwritten.** A file that exists stops the run, naming it.
"""

from __future__ import annotations

import argparse
import json
import re
from collections.abc import Sequence
from pathlib import Path

from idleonwikibot.core.cli import new_repo
from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki.draft_guess import draft_table, snake, spaced
from idleonwikibot.core.wiki.draft_source import module_source, views_module, views_source
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_draft import (
    ColumnDraft,
    SubjectDraft,
    TableDraft,
    published_as,
)
from idleonwikibot.paths import REPO_ROOT
from idleonwikibot.repos._core import registry
from idleonwikibot.repos._core.version import Version

#: Where a subject's module goes, in a checkout.
SUBJECTS = Path("idleonwikibot") / "subjects"
#: The table of data pages a patch day republishes, which a new page joins.
PUBLISHING = Path("docs") / "publishing-to-the-wiki.md"
#: The local copies of wiki pages, and the map from title to file.
PAGES = Path("wiki")


class AlreadyThere(Exception):
    """A file this would write already exists."""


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
    new.add_argument(
        "--draft", type=Path,
        help="Write a saved draft's choices instead (the app's subject builder writes one).",
    )
    new.add_argument("--model", help="With --section: the model's class name; the subject's by default.")
    new.add_argument("--place", default="", help="With --section: the repository's system, as places.toml lists it.")
    new.add_argument("--area", default=new_repo.DEFAULT_AREA, help="With --section: the models/ and repos/ folder.")
    add_version(new)
    add_common(new)
    add_archive_root(new)
    new.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if not args.name.isidentifier() or not args.name[0].isupper():
        return fail(f"{args.name!r} is not a class name; give it in CamelCase, as the wiki's module is named")
    if sum(map(bool, (args.repo, args.section, args.draft))) != 1:
        return fail("give one of --repo (existing repositories), --section (a new one) or --draft (a saved draft)")
    try:
        draft = SubjectDraft.read(args.draft) if args.draft else _drafted(args)
        if draft.name != args.name:
            raise ValueError(f"the draft is for {draft.name}, not {args.name}")
        written = write(draft)
    except (KeyError, AlreadyThere, ValueError, NotExtracted, MissingArtefact, FileNotFoundError) as error:
        return fail(error)
    for path in written:
        print(f"wrote {_shown(path)}")
    print(f"added {_title(args.name)} to {PUBLISHING.as_posix()} and its notes page to wiki/_pages.json")
    print()
    print("Each column's kind is a first guess from its field's type: read the value beside it.")
    print("Then run the gate, and look at it on the wiki:")
    print(f"    .venv/Scripts/python.exe -m pytest {_shown(test_path(args.name)).as_posix()}")
    print(f"    .venv/Scripts/python.exe -m idleonwikibot wiki-preview {args.name}")
    return 0


def _drafted(args: argparse.Namespace) -> SubjectDraft:
    """The first draft over ``--repo``'s repositories, or over the one ``--section`` writes first."""
    _directory, resolved = sections_for(Archive(args.archive_root), args.version, args.sections_root)
    if args.section:
        if new_repo.run(argparse.Namespace(**{**vars(args), "name": args.model or args.name})):
            raise ValueError(f"new-repo could not write {args.model or args.name}'s repository")
        registry.all_repositories.cache_clear()
        names = [f"{args.model or args.name}Repo"]
    else:
        names = [one.strip() for one in args.repo.split(",") if one.strip()]
    source = Source.for_version(Version(resolved.label, args.sections_root))
    return SubjectDraft(args.name, resolved.label,
                        [draft_table(args.name, registry.by_name(one), source) for one in names])


def write(draft: SubjectDraft, root: Path = REPO_ROOT) -> list[Path]:
    """Write a draft's subject, test and notes page into the checkout ``root``,
    and add its entries; the paths written.

    Raises:
        AlreadyThere: Naming every file that exists; nothing is written then.
        ValueError: For a draft that does not make a subject, or a checkout
            whose publishing table cannot take its row.
    """
    files = _files(draft, root)
    _check_free([path for path, _text in files], root)
    for path, text in files:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _add_entries(draft.name, root)
    return [path for path, _text in files]


def test_path(name: str, root: Path = REPO_ROOT) -> Path:
    """Where a subject's test is written."""
    return root / "tests" / f"test_subject_{snake(name)}.py"


def _title(name: str) -> str:
    return f"Module:{name}/data.json"


def _subject_module(draft: SubjectDraft) -> str:
    repos = ", ".join(f"`{t.repo}`" for t in draft.tables)
    docstring = (f"``{_title(draft.name)}``: TODO say what its tables show.\n\n"
                 f"Drafted by ``new-subject`` from {repos} on build\n"
                 f"{draft.build}: one column per model field, row 0's value beside each. Choose each\n"
                 "column's kind, heading and order by reading it, and drop what the page does\nnot show.")
    return module_source(draft, docstring, f"TODO: what the wiki shows of {spaced(draft.name)}.")


def _test_module(name: str, label: str) -> str:
    module = snake(name)
    return f'''"""{spaced(name)}'s declared tables on build {label}.

A column with nothing in any row draws an empty column on the wiki: it names
the wrong field, or one the build never fills.
"""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.{module} import {name}


def test_every_column_has_a_value(extracted: Callable[[str], Version]) -> None:
    assert {name}(Source.for_version(extracted("{label}")), "{label}").empty_columns() == []


def test_every_table_has_rows(extracted: Callable[[str], Version]) -> None:
    page = {name}(Source.for_version(extracted("{label}")), "{label}").page()
    tables = json.loads(page.text)["_tables"]
    assert all(table["rows"] for table in tables.values())
'''


def _notes_page(name: str, tables: Sequence[TableDraft]) -> str:
    """The notes page's first text: what it is for, how to add a note, the tables an editor can note."""
    listed = "\n".join(
        f"* <code>{t.name}</code>: row = the row's {t.key.replace('_', ' ')}; columns "
        + ", ".join(f"<code>{_column_id(c)}</code>" for c in t.columns)
        for t in tables
    )
    return f'''{{{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained. IdleonWikiBot never writes this page.
| content = Anything the {spaced(name)} tables need that the game does not state. [[Module:GameTable]] reads this page's text for the tables [[Module:{name}/data.json]] declares: saving it updates every table that draws the row.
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


def _notes_file(name: str, root: Path = REPO_ROOT) -> Path:
    return root / PAGES / f"Data_{spaced(name).replace(' ', '_')}_Notes.wiki"


def _column_id(column: ColumnDraft) -> str:
    """The id a note names a column by: its ``id``, else its field as published."""
    given = column.options.get("id")
    if isinstance(given, str):
        return given
    if column.kind == "note":
        return "note"
    return published_as(column.field) if column.field else column.kind


def _files(draft: SubjectDraft, root: Path = REPO_ROOT) -> list[tuple[Path, str]]:
    return [
        (root / SUBJECTS / f"{snake(draft.name)}.py", _subject_module(draft)),
        ((root / Path(*views_module(draft.name).split("."))).with_suffix(".py"), views_source(draft)),
        (test_path(draft.name, root), _test_module(draft.name, draft.build)),
        (_notes_file(draft.name, root), _notes_page(draft.name, draft.tables)),
    ]


def _check_free(paths: Sequence[Path], root: Path = REPO_ROOT) -> None:
    taken = [one for one in paths if one.exists()]
    if taken:
        listed = "\n".join(f"    {_shown(one, root)}" for one in taken)
        raise AlreadyThere(f"These already exist and nothing is overwritten:\n{listed}")


def _shown(path: Path, root: Path = REPO_ROOT) -> Path:
    """A path as a message names it: from the checkout's root where it is inside it."""
    return path.relative_to(root) if path.is_relative_to(root) else path


def _add_entries(name: str, root: Path = REPO_ROOT) -> None:
    """The notes page in ``wiki/_pages.json``, the data page in the publishing table."""
    manifest = root / PAGES / "_pages.json"
    entries = json.loads(manifest.read_text(encoding="utf-8"))
    notes = f"Data:{spaced(name)} Notes"
    if not any(one["title"] == notes for one in entries):
        entries.append({"file": _notes_file(name).name, "title": notes})
        manifest.write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    publishing = root / PUBLISHING
    text = publishing.read_text(encoding="utf-8")
    row = f"| `{_title(name)}` | none: drawn from the JSON |"
    if row in text:
        return
    lines = text.split("\n")
    rows = [at for at, line in enumerate(lines) if re.match(r"^\| `Module:[^`]+/data\.json` \|", line)]
    if not rows:
        raise ValueError(f"{PUBLISHING.name} has no table of data pages to add {_title(name)} to")
    lines.insert(rows[-1] + 1, row)
    publishing.write_text("\n".join(lines), encoding="utf-8")


__all__ = ["AlreadyThere", "add_parser", "draft_table", "run", "test_path", "write"]
