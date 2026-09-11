"""What each export declares: its interfaces, its enums and its row counts.

Both bots emit the same three folders -- ``model/`` of interfaces, ``enum/`` of
string enums, ``data/`` of one repository per file -- so the two can be read
against each other directly. This reads the *declarations*; `ts_values` reads
the rows underneath them, and the two answer different questions. A renamed
field is invisible to a count of repositories and breaks every caller.

**What a caller can reach is the fair comparison, not what a file states.** The
fork builds its item models as a hierarchy -- 50 of its interfaces inherit --
and every one of this project's is flat, so comparing the fields each file
writes down
reports every inherited field as missing from their side. :func:`inherited`
walks the parents.

Parsed with regular expressions, deliberately: the rule against them is about
the game's JavaScript, which is minified and must be read with a parser. These
files are generated here and by a bot this project controls, from templates, one
declaration per line -- the shape a regular expression is for.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

#: The three folders both bots emit, and what one file of each holds.
FOLDERS = ("model", "enum", "data")

#: ``export interface CardModel {``, ``export enum AFKTypeEnum {``, and the
#: fork's ``export interface ACItemModel extends DescItemModel {``. Missing the
#: ``extends`` clause is not a parse that loses a field: it loses the whole
#: declaration, and 50 interfaces read as absent from their side.
DECLARED = re.compile(
    r"export\s+(?:interface|enum)\s+(\w+)(?:\s+extends\s+([\w,\s]+?))?\s*\{(.*?)\n\}",
    re.DOTALL,
)

#: ``    displayName?: string,`` and ``    Catching = "Catching",``.
FIELD = re.compile(r"^\s*(\w+)\??\s*:\s*([^,;\n]+)", re.MULTILINE)
MEMBER = re.compile(r"^\s*(\w+)\s*=\s*(.+?),?\s*$", re.MULTILINE)

#: ``new AchievementBase(0, <AchievementModel>{`` -- one per row of a repository.
ROW = re.compile(r"new\s+\w+Base\s*\(")


@dataclass
class Declaration:
    """One interface or enum, and what it holds."""

    name: str
    #: Field name to type, or member name to value. What this declaration says
    #: itself -- see :func:`inherited` for what a consumer actually receives.
    parts: dict[str, str] = field(default_factory=dict)
    #: What it extends, where it does. This project's never do.
    parents: tuple[str, ...] = ()


@dataclass
class Side:
    """One bot's TypeScript output."""

    label: str
    models: dict[str, Declaration] = field(default_factory=dict)
    enums: dict[str, Declaration] = field(default_factory=dict)
    #: Repository name to how many rows it holds.
    repos: dict[str, int] = field(default_factory=dict)


def read(root: Path, label: str) -> Side:
    """One export tree, as the declarations it holds.

    Raises:
        FileNotFoundError: If the tree has none of the three folders. A path
            that is not an export is said plainly rather than reported as an
            export of nothing, which would read as a bot that emits nothing.
    """
    if not any((root / one).is_dir() for one in FOLDERS):
        raise FileNotFoundError(
            f"{root} holds none of {', '.join(FOLDERS)}, so it is not a "
            "TypeScript export."
        )
    side = Side(label=label)
    side.models = _declarations(root / "model", FIELD)
    side.enums = _declarations(root / "enum", MEMBER)
    for path in sorted((root / "data").glob("*.ts")) if (root / "data").is_dir() else []:
        side.repos[path.stem] = len(ROW.findall(path.read_text(encoding="utf-8")))
    return side


def _declarations(folder: Path, part: re.Pattern[str]) -> dict[str, Declaration]:
    """Every interface or enum in a folder, by name."""
    found: dict[str, Declaration] = {}
    if not folder.is_dir():
        return found
    for path in sorted(folder.glob("*.ts")):
        text = path.read_text(encoding="utf-8")
        for name, extends, body in DECLARED.findall(text):
            found[name] = Declaration(
                name=name,
                parts={key: value.strip().rstrip(",") for key, value in part.findall(body)},
                parents=tuple(one.strip() for one in extends.split(",") if one.strip()),
            )
    return found


def inherited(name: str, among: dict[str, Declaration]) -> dict[str, str]:
    """Every field a consumer of this interface receives, parents included.

    The fork builds its item models as a hierarchy and this project's are flat,
    so
    comparing what each file states would report every inherited field as
    missing from their side. What a caller can reach is the fair comparison.
    """
    seen: dict[str, str] = {}
    stack = [name]
    while stack:
        one = among.get(stack.pop())
        if one is None:
            continue
        stack.extend(one.parents)
        for key, value in one.parts.items():
            seen.setdefault(key, value)
    return seen


def sections(ours: Side, theirs: Side) -> list[str]:
    """This half of the page: what each side declares, and where they differ."""
    lines = _renamed(ours, theirs)
    lines += _section("Repositories", set(ours.repos), set(theirs.repos))
    lines += _section("Interfaces", set(ours.models), set(theirs.models))
    lines += _section("Enums", set(ours.enums), set(theirs.enums))
    lines += _changed("Interfaces whose fields moved", ours.models, theirs.models)
    lines += _changed("Enums whose members moved", ours.enums, theirs.enums)
    return lines


def _section(what: str, ours: set[str], theirs: set[str]) -> list[str]:
    """What one side has and the other does not."""
    added, gone = sorted(ours - theirs), sorted(theirs - ours)
    lines = [f"## {what}", "", f"{len(ours & theirs)} in both."]
    for label, names in (("Only ours", added), ("Only theirs", gone)):
        lines += ["", f"**{label} ({len(names)})**", ""]
        lines.append(", ".join(f"`{one}`" for one in names) if names else "None.")
    lines.append("")
    return lines


def _changed(
    what: str, ours: dict[str, Declaration], theirs: dict[str, Declaration]
) -> list[str]:
    """Shared declarations whose contents differ, field by field."""
    rows = []
    for name in sorted(set(ours) & set(theirs)):
        mine, yours = inherited(name, ours), inherited(name, theirs)
        added = [one for one in mine if one not in yours]
        gone = [one for one in yours if one not in mine]
        retyped = [
            (one, yours[one], mine[one])
            for one in mine
            if one in yours and mine[one] != yours[one]
        ]
        if added or gone or retyped:
            rows.append((name, added, gone, retyped))
    lines = [f"## {what}", "", f"{len(rows)} of them.", ""]
    if not rows:
        return [*lines[:3], "None.", ""]
    for name, added, gone, retyped in rows:
        lines.append(f"### `{name}`")
        lines.append("")
        if added:
            lines.append(f"- only ours: {', '.join(f'`{one}`' for one in added)}")
        if gone:
            lines.append(f"- only theirs: {', '.join(f'`{one}`' for one in gone)}")
        for one, was, now in retyped:
            lines.append(f"- `{one}`: `{was}` -> `{now}`")
        lines.append("")
    return lines


def _renamed(ours: Side, theirs: Side) -> list[str]:
    """Fields that look renamed rather than added and removed.

    A field gone from one side and one arrived on the other, in the same
    interface, with the same type. Not proof -- two unrelated changes in one
    interface look identical -- so it is offered as something to look at, and
    the value comparison above is what settles it.
    """
    found = []
    for name in sorted(set(ours.models) & set(theirs.models)):
        mine, yours = inherited(name, ours.models), inherited(name, theirs.models)
        added = [one for one in mine if one not in yours]
        gone = [one for one in yours if one not in mine]
        if len(added) == len(gone) == 1 and mine[added[0]] == yours[gone[0]]:
            found.append((name, gone[0], added[0], mine[added[0]]))
    lines = [
        "## Interfaces where one field left and one arrived",
        "",
        "The same type, in the same interface. Two unrelated changes look "
        "identical, so this is a place to look rather than a finding; the "
        "value comparison above settles which of them are renames.",
        "",
    ]
    if not found:
        return [*lines[:2], "None.", ""]
    lines += ["| Interface | Theirs | Ours | Type |", "| --- | --- | --- | --- |"]
    for name, was, now, kind in found:
        lines.append(f"| `{name}` | `{was}` | `{now}` | `{kind}` |")
    lines.append("")
    return lines
