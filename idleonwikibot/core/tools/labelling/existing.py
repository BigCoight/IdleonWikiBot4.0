"""Open an existing repository as labels, and write changes back into its files.

**Only what the screen generates is edited.** A model's column fields are read
with :mod:`ast` -- name, type, column, ``asked``, ``refers`` and the ``#:``
comment above -- and an edit rewrites the source span of the field it changed,
leaving every other byte of the file as it was: validators, methods, fields
bound by ``held()`` and plain defaults included.

**A hand-written ``build()`` is kept as written.** Only a repository whose
``build()`` is one the writer generates for some shape (:func:`.builds.recover`),
or has the flat generated form -- one loop over one section, ``from_row``,
``add`` -- offers its key; any other is shown as source and not touched. The
shape itself is changed by hand: its levels are fields of the model. ``never_shown`` is a class attribute the base class applies, so it is
offered on every repository.

**A rename reaches what is certain and lists the rest.** It renames the field,
every ``.old`` attribute in the model's and the repository's own files, and the
``match_on``/``title`` naming it; readers elsewhere are found by text and listed,
for ``mypy`` to check after the save, because a text rewrite of ``.desc`` in a
module that also reads another model's ``desc`` would be wrong.
"""

from __future__ import annotations

import ast
import inspect
import re
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.tools.labelling import builds
from idleonwikibot.core.tools.labelling.labels import (
    ColumnLabel,
    NeverShownLabel,
    TableLabels,
)
from idleonwikibot.core.tools.labelling.render import (
    comment,
    field_line,
    never_shown_block,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.paths import PACKAGE_ROOT
from idleonwikibot.repos._core.base import AnyRepository


@dataclass(slots=True)
class FieldSpan:
    """Where one column field sits in its model's source, 1-based and inclusive."""

    name: str
    first: int
    last: int
    #: Keywords of the ``column()`` call this screen does not edit (``late``),
    #: carried through a rewrite as written.
    kept: list[str] = field(default_factory=list)


@dataclass(slots=True)
class Opened:
    """An existing repository, as labels plus where each label came from."""

    labels: TableLabels
    model_path: Path
    repo_path: Path
    spans: dict[str, FieldSpan]
    #: Whether ``build()`` has the generated shape, so the key may be changed.
    generated_build: bool
    #: Whether it is exactly what :mod:`.builds` writes, so a key change
    #: rewrites the whole method rather than its ``add`` line.
    written_build: bool
    #: ``build()`` as written, shown read-only where it is not generated.
    build_source: str
    #: Fields the model holds that are not columns, kept as written.
    other_fields: list[str]


@dataclass(slots=True)
class Edit:
    """One change to one file: replace lines ``first..last`` (1-based) with ``text``."""

    first: int
    last: int
    text: str


def open_repository(repo_class: type[AnyRepository]) -> Opened:
    """Read a repository and its model into labels.

    Raises:
        ValueError: If the repository reads more than one section or its model
            binds no column: there is no one table for the screen to show.
    """
    model = repo_class.model_class()
    tables = [one for one in repo_class.sections if one != FACTS_SECTION]
    if len(tables) != 1 or not model.columns:
        raise ValueError(
            f"{repo_class.__name__} reads {len(tables)} table(s) and its "
            f"model binds {len(model.columns)} column(s); the screen opens a repository "
            f"of one table"
        )
    model_path = Path(inspect.getfile(model))
    repo_path = Path(inspect.getfile(repo_class))
    model_tree = _class(ast.parse(model_path.read_text(encoding="utf-8")), model.__name__)
    lines = model_path.read_text(encoding="utf-8").splitlines()
    columns, spans, others = _columns(model_tree, lines)
    repo_text = repo_path.read_text(encoding="utf-8")
    tree = ast.parse(repo_text)
    repo_tree = _class(tree, repo_class.__name__)
    build = next(
        (one for one in repo_tree.body if isinstance(one, ast.FunctionDef) and one.name == "build"),
        None,
    )
    area = model_path.parent.relative_to(PACKAGE_ROOT / "models").as_posix().replace("/", ".")
    labels = TableLabels(
        name=model.__name__,
        section=tables[0],
        about=inspect.getdoc(model) or "",
        area=area,
        system=repo_class.place.system if repo_class.place else "",
        width=model.expected_width(),
        columns=columns,
        never_shown=[
            NeverShownLabel(one.field, one.value, one.reason) for one in repo_class.never_shown
        ],
    )
    written = builds.recover(tree, build, labels) if build is not None else None
    key = _generated_key(build, model.__name__) if build is not None and written is None else None
    if written is not None:
        labels = written
    elif key is not None:
        labels.key = key
    return Opened(
        labels=labels,
        model_path=model_path,
        repo_path=repo_path,
        spans=spans,
        generated_build=written is not None or key is not None,
        written_build=written is not None,
        build_source=_source_of(repo_text, build) if build else "",
        other_fields=others,
    )


def _source_of(text: str, node: ast.FunctionDef) -> str:
    """A method's source as written, dedented to the left margin."""
    segment = ast.get_source_segment(text, node) or ""
    return textwrap.dedent(" " * node.col_offset + segment)


def _class(tree: ast.Module, name: str) -> ast.ClassDef:
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == name:
            return node
    raise ValueError(f"No class {name} at the top level of its module")


def _columns(
    model: ast.ClassDef, lines: list[str]
) -> tuple[list[ColumnLabel], dict[str, FieldSpan], list[str]]:
    """Every ``column()`` field as a label and a span; other fields by name."""
    columns: list[ColumnLabel] = []
    spans: dict[str, FieldSpan] = {}
    others: list[str] = []
    for node in model.body:
        if not isinstance(node, ast.AnnAssign) or not isinstance(node.target, ast.Name):
            continue
        name = node.target.id
        call = node.value
        if not (isinstance(call, ast.Call) and getattr(call.func, "id", "") == "column"):
            others.append(name)
            continue
        keywords = {one.arg: one.value for one in call.keywords if one.arg}
        first, notes = _comment_above(lines, node.lineno)
        columns.append(
            ColumnLabel(
                index=int(ast.literal_eval(call.args[0])),
                name=name,
                type=ast.unparse(node.annotation),
                comment=" ".join(notes),
                asked=_literal(keywords.get("asked")) is True,
                refers=str(_literal(keywords.get("refers")) or ""),
            )
        )
        kept = [
            f"{key}={ast.unparse(value)}"
            for key, value in keywords.items()
            if key not in ("asked", "refers")
        ]
        spans[name] = FieldSpan(name, first, node.end_lineno or node.lineno, kept)
    return columns, spans, others


def _literal(node: ast.expr | None) -> Any:
    return ast.literal_eval(node) if node is not None else None


def _comment_above(lines: list[str], lineno: int) -> tuple[int, list[str]]:
    """The first line of the ``#:`` comment directly above a field, and its text."""
    first = lineno
    while first > 1 and lines[first - 2].strip().startswith("#:"):
        first -= 1
    notes = [line.strip().removeprefix("#:").strip() for line in lines[first - 1 : lineno - 1]]
    return first, notes


def _generated_key(build: ast.FunctionDef, model: str) -> str | None:
    """The field the generated ``build()`` keys on; ``""`` for the index; None if hand-written."""
    if len(build.body) == 1 and isinstance(build.body[0], ast.Expr):
        return builds.rows_key(build.body[0])
    if len(build.body) != 1 or not isinstance(build.body[0], ast.For):
        return None
    loop = build.body[0]
    text = ast.unparse(loop)
    if f"{model}.from_row(" not in text or len(loop.body) != 2:
        return None
    if not isinstance(loop.body[0], ast.Try) or len(loop.body[0].body) != 1:
        return None
    add = loop.body[1]
    if not (isinstance(add, ast.Expr) and isinstance(add.value, ast.Call)):
        return None
    if ast.unparse(add.value.func) != "self.add" or len(add.value.args) != 2:
        return None
    key = ast.unparse(add.value.args[0])
    found = re.fullmatch(r"(?:str\()?row\.(\w+)\)?", key)
    if found:
        return found.group(1)
    return "" if key == "str(index)" else None


def field_edits(opened: Opened, wanted: TableLabels) -> list[Edit]:
    """The model's field-line edits that turn its labels into ``wanted``.

    A field whose label is unchanged keeps its lines byte for byte. A new
    column -- one the model did not declare -- is inserted after the last
    column field.

    Raises:
        ValueError: If ``wanted`` stops exporting a column the model declares.
            Removing an exported field is done by hand, where its readers are.
    """
    before = {one.index: one for one in opened.labels.exported()}
    after = {one.index: one for one in wanted.exported()}
    dropped = sorted(set(before) - set(after))
    if dropped:
        raise ValueError(
            f"Columns {dropped} are exported today; the screen does not remove a field"
        )
    edits = []
    last = max(span.last for span in opened.spans.values())
    for index, one in sorted(after.items()):
        lines = [*comment(one.comment), field_line(one)]
        old = before.get(index)
        if old is None:
            edits.append(Edit(last + 1, last, "\n".join(lines)))
            continue
        if old == one:
            continue
        span = opened.spans[old.name]
        if span.kept:
            lines[-1] = lines[-1].removesuffix(")") + ", " + ", ".join(span.kept) + ")"
        edits.append(Edit(span.first, span.last, "\n".join(lines)))
    return edits


def apply(text: str, edits: list[Edit]) -> str:
    """Apply line edits to a file's text, last first, so earlier spans stay valid."""
    lines = text.splitlines()
    for one in sorted(edits, key=lambda edit: (edit.first, edit.last), reverse=True):
        lines[one.first - 1 : one.last] = one.text.splitlines()
    return "\n".join(lines) + "\n"


def renames(opened: Opened, wanted: TableLabels) -> dict[str, str]:
    """Each column field ``wanted`` renames, old name to new."""
    after = {one.index: one.name for one in wanted.exported()}
    return {
        one.name: after[one.index]
        for one in opened.labels.exported()
        if one.index in after and after[one.index] != one.name
    }


def rename_attributes(text: str, old: str, new: str) -> str:
    """Every ``.old`` attribute and every ``"old"`` string naming the field, renamed.

    Applied to the model's and the repository's own files only, where ``old``
    can mean nothing but this field: an attribute of that name on another
    object in the same file would be renamed too, which the preview shows.
    """
    tree = ast.parse(text)
    lines = text.splitlines(keepends=True)
    spots: list[tuple[int, int, int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr == old and node.end_col_offset:
            end = node.end_col_offset
            spots.append((node.end_lineno or node.lineno, end - len(old), end, new))
        elif isinstance(node, ast.Constant) and node.value == old and node.end_col_offset:
            spots.append((node.lineno, node.col_offset, node.end_col_offset, f'"{new}"'))
        elif isinstance(node, ast.keyword) and node.arg == old:
            spots.append((node.lineno, node.col_offset, node.col_offset + len(old), new))
    for lineno, start, end, replacement in sorted(spots, reverse=True):
        raw = lines[lineno - 1].encode("utf-8")
        lines[lineno - 1] = (raw[:start] + replacement.encode("utf-8") + raw[end:]).decode("utf-8")
    return "".join(lines)


def other_readers(model: type[Model], repo: type[AnyRepository], old: str) -> list[str]:
    """Lines elsewhere in the package that may read the field, as ``path:line: text``.

    A module counts when it names the model or the repository and has an
    ``.old`` attribute; the model's and the repository's own files are left out,
    because :func:`rename_attributes` renames them.
    """
    own = {Path(inspect.getfile(model)), Path(inspect.getfile(repo))}
    names = re.compile(rf"\b({model.__name__}|{repo.__name__})\b")
    attribute = re.compile(rf"\.{re.escape(old)}\b")
    found = []
    for path in sorted(PACKAGE_ROOT.rglob("*.py")):
        if path in own:
            continue
        text = path.read_text(encoding="utf-8")
        if not names.search(text):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if attribute.search(line):
                where = path.relative_to(PACKAGE_ROOT.parent).as_posix()
                found.append(f"{where}:{number}: {line.strip()}")
    return found

#: The import a ``never_shown`` declaration needs.
NEVER_SHOWN_IMPORT = "from idleonwikibot.repos._core.never_shown import NeverShown"


def repository_text(opened: Opened, wanted: TableLabels, text: str) -> str:
    """The repository file with the key and ``never_shown`` of ``wanted``.

    The key is changed only in a generated ``build()``; ``never_shown`` is
    written, replaced or removed on any repository. Everything else is kept.

    Raises:
        ValueError: If ``wanted`` changes the key of a hand-written ``build()``.
    """
    tree = _class(ast.parse(text), wanted.repository)
    lines = text.splitlines()
    edits: list[Edit] = []
    if wanted.shape != opened.labels.shape:
        raise ValueError(
            f"{wanted.repository} reads its section as {opened.labels.shape.preset}; "
            f"a shape is changed by hand, with the model's level fields"
        )
    if wanted.key != opened.labels.key:
        if not opened.generated_build:
            raise ValueError(
                f"{wanted.repository}.build() is hand-written; its key is changed by hand"
            )
        edits.append(_build_edit(tree, wanted) if opened.written_build else _key_edit(tree, lines, wanted.key))
    if wanted.never_shown != opened.labels.never_shown:
        edits.append(_never_shown_edit(tree, wanted))
    changed = apply(text, edits) if edits else text
    if wanted.never_shown and NEVER_SHOWN_IMPORT not in changed:
        anchor = "from idleonwikibot.repos._core.base import Repository"
        if anchor not in changed:
            raise ValueError(f"{wanted.repository}'s module does not import Repository plainly")
        changed = changed.replace(anchor, f"{anchor}\n{NEVER_SHOWN_IMPORT}", 1)
    return changed


def _key_edit(tree: ast.ClassDef, lines: list[str], key: str) -> Edit:
    """The generated ``self.add(...)`` line, keyed on ``key`` (the index where empty)."""
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and ast.unparse(node.func) == "self.add"
            and len(node.args) == 2
        ):
            line = lines[node.lineno - 1]
            indent = line[: len(line) - len(line.lstrip())]
            argument = f"str(row.{key})" if key else "str(index)"
            replacement = f"{indent}self.add({argument}, row)"
            return Edit(node.lineno, node.end_lineno or node.lineno, replacement)
    raise ValueError("The generated build() has no self.add call")


def _build_edit(tree: ast.ClassDef, wanted: TableLabels) -> Edit:
    """The whole generated ``build()``, written again for ``wanted``'s key."""
    method = next(
        one for one in tree.body if isinstance(one, ast.FunctionDef) and one.name == "build"
    )
    text = "\n".join(builds.build(wanted).method)
    return Edit(method.lineno, method.end_lineno or method.lineno, text)


def _never_shown_edit(tree: ast.ClassDef, wanted: TableLabels) -> Edit:
    """Replace, remove or insert the class's ``never_shown`` declaration."""
    block = "\n".join(never_shown_block(wanted))
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else []
        if any(isinstance(one, ast.Name) and one.id == "never_shown" for one in targets):
            return Edit(node.lineno, node.end_lineno or node.lineno, block)
    settings = [
        node
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(one, ast.Name) and one.id in ("sections", "place") for one in node.targets)
    ]
    after = max((node.end_lineno or node.lineno for node in settings), default=tree.lineno)
    return Edit(after + 1, after, block)


__all__ = [
    "Edit",
    "FieldSpan",
    "Opened",
    "apply",
    "field_edits",
    "open_repository",
    "other_readers",
    "rename_attributes",
    "renames",
    "repository_text",
]
