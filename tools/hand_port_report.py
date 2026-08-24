"""List the repositories that still need porting by hand, and why.

Auto-generation only accepts a mapping it can prove: either ``Model.fromList``,
or explicit keywords where every field reads a plain column of the same row.
Everything else lands here with the reason, so the remaining work is a checklist
rather than a hunt.

Run with a 3.0 tree to compare against::

    python -m tools.hand_port_report --source <path to 3.0> --version 1.19
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')

#: Ordered by how much work each kind is, easiest first.
GROUPS = [
    ("Ready to port", "The mapping is provable; re-run the generator."),
    (
        "Indexed into a ragged section",
        "The section holds rows of differing width and the repository picks "
        "particular ones. Needs the row indices stating explicitly.",
    ),
    (
        "Custom parsing",
        "Reads a section but reshapes it in ways the generator cannot infer.",
    ),
    (
        "Types the generator does not handle",
        "Nested models, enums or optionals. Port the inner model first.",
    ),
    (
        "Field mapping cannot be trusted",
        "A field is computed rather than read straight from a column, so "
        "auto-mapping would silently produce wrong data.",
    ),
    (
        "Not a parser at all",
        "Hand-authored constants dressed as a repository. These belong in "
        "overrides/ rather than being ported.",
    ),
    ("Other", "Did not fit any other bucket."),
]


@dataclass
class Item:
    repo: str
    area: str
    section: str
    group: str
    detail: str


def section_map(source: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    reader = source / "helpers/CodeReader.py"
    if not reader.is_file():
        return out
    for line in reader.read_text(encoding="utf-8").splitlines():
        m = re.search(r"addSection\((.*)\)\s*$", line.strip())
        if not m:
            continue
        strs = STRING.findall(m.group(1))
        if len(strs) >= 2:
            fm = re.match(r"^(\w+)\s*=\s*(?:function|new)", strs[0].replace('\\"', '"'))
            if fm:
                out[strs[1]] = fm.group(1)
    return out


#: Map the generator's own reason strings onto the groups above, so the report
#: and the generator can never disagree about what is portable.
REASON_GROUPS = [
    ("ragged widths", "Indexed into a ragged section"),
    ("a field is computed", "Field mapping cannot be trusted"),
    ("is not built from the row", "Not a parser at all"),
    ("types ", "Types the generator does not handle"),
    ("column ", "Field mapping cannot be trusted"),
    ("model ", "Types the generator does not handle"),
    ("key expression", "Custom parsing"),
]


def group_for(reason: str) -> str:
    for fragment, group in REASON_GROUPS:
        if fragment in reason:
            return group
    return "Custom parsing"


def classify(source: Path, version: str) -> list[Item]:
    """Ask the generator what it can do, and group what it cannot."""
    from tools.port import survey

    sections = section_map(source)
    made, skipped = survey(source, version)
    areas, section_of = {}, {}
    for path in (source / "repositories").rglob("*Repo.py"):
        areas[path.stem] = path.parent.relative_to(source / "repositories").as_posix()
        text = path.read_text(encoding="utf-8")
        gm = re.search(r"def getSections\(cls\)[^:]*:\s*return \[(.*?)\]", text, re.S)
        aliases = re.findall(r'"([^"]+)"', gm.group(1)) if gm else []
        first = aliases[0] if aliases else None
        section_of[path.stem] = sections.get(first, first) if first else "-"

    items = [
        Item(spec["repo"], spec["area"], spec["section"], "Ready to port",
             f"rows of {spec['width']}, {spec['entries']} entries")
        for spec in made
    ]
    for name, reason in skipped:
        group = group_for(reason)
        detail = reason
        if group == "Indexed into a ragged section":
            detail = _index_hint(source, name, section_of.get(name, "-"), version) or reason
        items.append(Item(name, areas.get(name, "?"), section_of.get(name, "-"), group, detail))
    return items


def _index_hint(source: Path, repo: str, section: str, version: str) -> str | None:
    """What the game's own logic calls the entry this repository indexes into.

    The fork picks entries out of ragged arrays with bare numbers. The deciphered
    logic reads the same entries from named rules, so the rule name says what the
    index is -- which is how the number gets checked instead of copied.
    """
    from tools.where_used import usages

    logic = ROOT / "exported" / version / "logic"
    if not logic.is_dir():
        return None
    paths = list(source.rglob(f"{repo}.py"))
    if not paths:
        return None
    body = paths[0].read_text(encoding="utf-8").split("def generateRepo", 1)[-1]
    indexes = sorted({int(i) for i in re.findall(r"\w+\[(\d+)\]", body)})
    if not indexes:
        return None

    found = usages(logic, section)
    parts = []
    for index in indexes:
        rules = found.get(str(index))
        if rules:
            names = sorted({r.split(".", 1)[-1] for r, _ in rules})[:2]
            parts.append(f"`[{index}]` = {', '.join(names)}")
        else:
            parts.append(f"`[{index}]` **unverified**")
    return "; ".join(parts)


def _snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower().replace("__", "_")


def render(items: list[Item], version: str, source: Path) -> str:
    lines = [
        "# Repositories still to port",
        "",
        f"Measured against game **{version}**, comparing with `{source.name}`.",
        "",
        "Auto-generation only accepts a mapping it can prove — `Model.fromList`, or",
        "explicit keywords where every field reads a plain column of the same row.",
        "Anything else is listed here rather than guessed at, because a wrong column",
        "mapping produces data that looks right and is not.",
        "",
        f"**{len(items)} remaining.**",
        "",
        "| Group | Count |",
        "| --- | ---: |",
    ]
    for group, _ in GROUPS:
        count = sum(1 for i in items if i.group == group)
        if count:
            lines.append(f"| [{group}](#{_anchor(group)}) | {count} |")
    lines.append("")

    for group, blurb in GROUPS:
        rows = [i for i in items if i.group == group]
        if not rows:
            continue
        lines += [f"## {group}", "", blurb, "", "| Repository | Area | Section | Notes |",
                  "| --- | --- | --- | --- |"]
        for item in sorted(rows, key=lambda i: (i.area, i.repo)):
            lines.append(
                f"| `{item.repo}` | {item.area} | `{item.section}` | {item.detail} |"
            )
        lines.append("")
    return "\n".join(lines)


def _anchor(text: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^\w\s-]", "", text.lower()).strip().replace(" ", "-"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="A 3.0 tree.")
    parser.add_argument("--version", default="1.19")
    parser.add_argument("--out", type=Path, default=ROOT / "docs/still-to-port.md")
    args = parser.parse_args()

    items = classify(args.source, args.version)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(items, args.version, args.source), encoding="utf-8")
    print(f"{len(items)} repositories still to port -> {args.out}")
    for group, _ in GROUPS:
        count = sum(1 for i in items if i.group == group)
        if count:
            print(f"  {count:3}  {group}")


if __name__ == "__main__":
    main()
