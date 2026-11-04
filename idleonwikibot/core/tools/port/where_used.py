"""Find out what an index into a ragged section actually means.

Several sections are ragged arrays where each entry is a different table, and the
repositories that read them just index in with a magic number. Nothing in the data
says what entry 54 of ``HolesInfo`` is for -- but the game's own logic reads the
same entry, and the rule doing so is *named*.

So::

    python -m idleonwikibot.core.tools.port.where_used --version 1.19 HolesInfo 54

lists the rules that touch it, which names the thing. This is how a magic index
gets checked rather than copied on faith.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.store import generated_files

ROOT = paths.REPO_ROOT


def usages(
    logic_dir: Path, section: str, index: int | None = None
) -> dict[str, list[tuple[str, str]]]:
    """Rules referencing a section, grouped by the index they use.

    Returns:
        Index (as written) to a list of (rule, snippet).
    """
    pattern = re.compile(
        rf"(?:CustomLists\.)?{re.escape(section)}\[(\d+)\]"
        if index is None
        else rf"(?:CustomLists\.)?{re.escape(section)}\[({index})\]"
    )
    found: dict[str, list[tuple[str, str]]] = defaultdict(list)

    for page in sorted(logic_dir.glob("*.md")):
        if page.name == "README.md":
            continue
        rule = "?"
        for line in page.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                rule = f"{page.stem}.{line[4:].strip()}"
                continue
            for match in pattern.finditer(line):
                snippet = " ".join(line.split())
                found[match.group(1)].append((rule, snippet[:160]))
    return dict(found)


def render(section: str, found: dict[str, list[tuple[str, str]]]) -> str:
    if not found:
        return f"No rule in the deciphered logic reads {section}[...]."
    lines = [f"{section}: {len(found)} index(es) used by the game's own logic", ""]
    for index in sorted(found, key=int):
        rules = found[index]
        names = sorted({rule for rule, _ in rules})
        lines.append(f"  [{index}]  {len(rules)} reference(s)")
        for name in names[:6]:
            lines.append(f"        {name}")
        example = rules[0][1]
        lines.append(f"        e.g. {example}")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("section", help="Section name, e.g. HolesInfo.")
    parser.add_argument("index", nargs="?", type=int, help="One index to look at.")
    parser.add_argument("--version", default="1.19")
    parser.add_argument("--logic-dir", type=Path)
    args = parser.parse_args()

    logic_dir = generated_files.place(args.logic_dir or paths.EXPORTED_ROOT / args.version / "logic")
    if not logic_dir.is_dir():
        raise SystemExit(
            f"No deciphered logic at {logic_dir}. Run:\n"
            f"  python -m idleonwikibot logic --version {args.version} --markdown"
        )
    print(render(args.section, usages(logic_dir, args.section, args.index)))


if __name__ == "__main__":
    main()
