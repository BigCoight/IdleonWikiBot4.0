"""Work out what each entry of a ragged section is for.

Several sections are arrays of unrelated tables, and repositories index into them
with bare numbers. Nothing in the data says what entry 42 of ``HolesInfo`` holds
-- but the game reads the same entry somewhere, and that code has a name.

Three sources of evidence, in descending order of usefulness:

1. a named rule inside a string-dispatching function (`Holes.BellCosts`),
2. the enclosing function alone, where the reference is not inside a named rule,
3. nothing at all, which is what gets escalated for a human to identify.

The result is written to ``overrides/section_indexes.toml``, which then feeds back
into the deciphered logic so ``HolesInfo[42]`` reads ``HolesInfo[42 = BellCosts]``.
"""

from __future__ import annotations

import argparse
import json
import re
import tomllib
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.locate import Definition, find_definitions, parse
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.dispatch import branches_of
from idleonwikibot.core.save.evidence import Corpus, load_corpus
from idleonwikibot.repos.overrides import shared_index_names
from idleonwikibot.repos.version import Version

ROOT = paths.REPO_ROOT

#: Where the generated reports live, since Task 40 split them from the manual.
REPORTS = paths.REPORTS_ROOT

#: `getGameAttribute("CustomLists").h.HolesInfo[42]` survives minification as a
#: `.h.<Section>[<index>]` access, which is enough to find every reference.
REFERENCE = re.compile(rb"\.h\.(\w+)\[(\d+)\]")

#: What the compiler renamed a function to. Not a name worth reporting.
MINIFIED = re.compile(r"[A-Za-z_]{1,2}\d*")


@dataclass
class Entry:
    """One (section, index) pair and everything that reads it."""

    section: str
    index: int
    #: Named branches that read it. A rule's name was written by a person, and is
    #: the evidence this tool is actually looking for.
    rules: set[str] = field(default_factory=set)
    #: Enclosing functions, which the compiler may have renamed. Weaker evidence
    #: than :attr:`rules`, and filtered accordingly -- decision 22.
    functions: set[str] = field(default_factory=set)
    #: How many times it is read anywhere. Read once is usually not a table.
    hits: int = 0

    @property
    def name(self) -> str | None:
        """The best available name, preferring a named rule.

        A minified identifier is not a name. The compiler renames most functions
        to one or two letters, and calling entry 35 of Spelunky "N" is worse than
        admitting it is unidentified, because it looks like an answer.
        """
        if self.rules:
            return sorted(self.rules, key=len)[0].split(".", 1)[-1]
        if len(self.functions) == 1:
            only = next(iter(self.functions))
            if not MINIFIED.fullmatch(only):
                return only
        return None

    @property
    def confidence(self) -> str:
        if self.rules:
            return "rule"
        if self.functions:
            return "function"
        return "none"


def build(source: bytes, sections: set[str]) -> dict[tuple[str, int], Entry]:
    """Every reference to a section index anywhere in the bundle."""
    tree = parse(source)
    definitions = find_definitions(tree)

    # Innermost-first, so a reference inside a nested function is attributed to it.
    spans: list[tuple[int, int, Definition]] = sorted(
        ((d.body.start_byte, d.body.end_byte, d) for d in definitions),
        key=lambda s: s[1] - s[0],
    )
    branch_spans: list[tuple[int, int, str]] = []
    for definition in definitions:
        if definition.is_data_function:
            continue
        for branch in branches_of(definition, source):
            branch_spans.append(
                (
                    branch.body.start_byte,
                    branch.body.end_byte,
                    f"{branch.function}.{branch.key}",
                )
            )
    branch_spans.sort(key=lambda s: s[1] - s[0])

    entries: dict[tuple[str, int], Entry] = {}
    for match in REFERENCE.finditer(source):
        section = match.group(1).decode()
        if section not in sections:
            continue
        index = int(match.group(2))
        offset = match.start()
        entry = entries.setdefault((section, index), Entry(section, index))
        entry.hits += 1

        for start, end, rule in branch_spans:
            if start <= offset < end:
                entry.rules.add(rule)
                break
        for start, end, definition in spans:
            if start <= offset < end:
                name = definition.name.removeprefix("_customBlock_")
                if not re.fullmatch(r"[a-z_]?\d*|make|get", name):
                    entry.functions.add(name)
                break
    return entries


def named_constants(fork: Path) -> dict[str, int]:
    """Every ``NAME = <whole number>`` in the fork, by name.

    A repository does not always write its index as a digit. The hole
    repositories index through an enum -- ``data[HoleOrder.BellBonusTypes.value]``
    -- and the sushi ones through a class attribute --
    ``data[cls.RESEARCH_NAMES_ROW]``. Matching digits alone finds neither, which
    left **8 `HolesInfo` entries and several others out of the question list
    entirely**: the repositories that read them were reported as needing no
    answer, when between them they are what blocks 24 ports.

    One flat map by name is enough. A name defined twice with different values
    would be ambiguous, so those are dropped rather than guessed at.
    """
    found: dict[str, int] = {}
    clashed: set[str] = set()
    for path in fork.rglob("*.py"):
        text = path.read_text(encoding="utf-8", errors="replace")
        for name, value in re.findall(r"^\s*([A-Za-z_]\w*)\s*=\s*(\d+)\s*(?:#.*)?$", text, re.M):
            if name in found and found[name] != int(value):
                clashed.add(name)
            found[name] = int(value)
    for name in clashed:
        del found[name]
    return found


def used_indexes(fork: Path, ragged: set[str]) -> dict[str, set[int]]:
    """Which entries of a ragged section the 3.0 repositories index into.

    Only subscripts of the section array itself count. A repository reading a
    uniform section subscripts *rows* -- ``line[0]`` is a column, not an entry --
    so those are ignored, and only sections known to be ragged are considered.

    An index written as a name rather than a digit is resolved through
    :func:`named_constants`; see there for what that was hiding.
    """
    from idleonwikibot.core.tools.port import port as porter
    from idleonwikibot.core.tools.port.port import section_map

    porter.FORK = fork
    sections = section_map()
    constants = named_constants(fork)
    wanted: dict[str, set[int]] = defaultdict(set)

    for path in (fork / "repositories").rglob("*Repo.py"):
        text = path.read_text(encoding="utf-8")
        gm = re.search(r"def getSections\(cls\)[^:]*:\s*return \[(.*?)\]", text, re.S)
        aliases = re.findall(r'"([^"]+)"', gm.group(1)) if gm else []
        if not aliases:
            continue
        name = sections.get(aliases[0])
        if not name or name not in ragged:
            continue

        body = text.split("def generateRepo", 1)[-1]
        # The variable the whole section was read into, e.g. `data = getFrom...`.
        holders = set(
            re.findall(r"(\w+)\s*=\s*getFrom\w+\(\s*cls\.getSection\(", body)
        )
        for holder in holders:
            for index in re.findall(rf"\b{holder}\[(\d+)\]", body):
                wanted[name].add(int(index))
            # An index written as a name, not a digit:
            # `data[HoleOrder.BellBonusTypes.value]` in the hole repositories
            # and `data[cls.RESEARCH_NAMES_ROW]` in the sushi ones.
            for token in re.findall(
                rf"\b{holder}\[\s*(?:cls\.)?([A-Za-z_][\w.]*)\s*\]",
                body,
            ):
                resolved = constants.get(token.removesuffix(".value").rsplit(".", 1)[-1])
                if resolved is not None:
                    wanted[name].add(resolved)
    return wanted


def ragged_sections(version: str, sections: set[str]) -> set[str]:
    """Sections whose entries are tables of differing shape.

    Only these have meaningful indexes: a uniform section is subscripted by row,
    and a row is not an entry.
    """
    ragged = set()
    for name in sections:
        path = paths.SECTIONS_ROOT / version / f"{name}.json"
        rows = json.loads(path.read_text(encoding="utf-8"))
        if not (isinstance(rows, list) and rows):
            continue
        if all(isinstance(r, list) for r in rows) and len({len(r) for r in rows}) > 1:
            ragged.add(name)
    return ragged


def write_overrides(entries: dict[tuple[str, int], Entry], path: Path) -> int:
    """Record every index that could be named, keeping the hand-worked ones.

    The file invites editing, so it must survive a regeneration: an entry it
    holds that this run cannot name is kept exactly as written, and one it holds
    that this run *can* name is still kept, because a person who wrote a name
    down knew more than a rule reference does.

    Before this, a run replaced the file outright. Five hand-worked entries were
    lost that way the first time it was run after they were added, silently,
    which makes "edit freely" a trap rather than an invitation.
    """
    written = {
        key: (str(e.name), e.confidence, "")
        for key, e in entries.items()
        if e.name
    }
    written.update(_existing(path))
    lines = [
        "# What each entry of a ragged section holds.",
        "#",
        "# Worked out by finding where the game itself reads the entry: a named rule",
        "# inside a dispatching function is strong evidence, the enclosing function",
        "# alone is weaker. Regenerate with:",
        "#",
        "#   python -m idleonwikibot.core.tools.reports.index_atlas --source <3.0 tree> --version <n>",
        "#",
        "# Edit freely -- a name you work out by hand is better than one inferred.",
        "# A regeneration keeps every entry already here, including ones it could",
        "# have named itself, and adds the ones it found that were missing.",
        "#",
        "# `evidence = \"content\"` means the entry names itself: a list of 15 place",
        "# names beside a list of 15 depths, read by a repository about tunnels, is",
        "# not a guess in the way a size coincidence is. Weaker than \"rule\" and",
        "# stronger than nothing, and always written with a `note` saying what the",
        "# contents are.",
        "",
    ]
    for (section, index), (name, evidence, note) in sorted(written.items()):
        lines.append("[[entry]]")
        lines.append(f'section = "{section}"')
        lines.append(f"index = {index}")
        lines.append(f"name = {json.dumps(name)}")
        lines.append(f"evidence = {json.dumps(evidence)}")
        if note:
            lines.append(f"note = {json.dumps(note)}")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(written)


def _existing(path: Path) -> dict[tuple[str, int], tuple[str, str, str]]:
    """What the override already says, so a regeneration does not lose it.

    Returns:
        ``(section, index)`` to ``(name, evidence, note)``, exactly as written.
    """
    if not path.is_file():
        return {}
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    return {
        (str(one["section"]), int(one["index"])): (
            str(one["name"]),
            str(one.get("evidence", "")),
            str(one.get("note", "")),
        )
        for one in data.get("entry", [])
    }


#: How many same-sized save slots to name before saying "and N more". Four is
#: enough to see the shape of a match; twenty is a column nobody reads.
CORRELATION_LIMIT = 4


def _correlation(
    section: str, index: int, version: Version, corpus: Corpus | None
) -> str:
    """A real save's row of the same size, inside a container of the same name.

    The question this file asks is *what indexes a row*, and a save row of the
    same length in a similarly named container is a candidate answer to it. It
    is a candidate and never more: decision 24 says a size coincidence is not
    evidence, and this is a size coincidence with a name test bolted on.

    Measured on the current build: of the 34 unknown indexes, 20 match twenty or
    more save slots by size alone. Three match anything once the container has to
    share a word with the section, which is why the column is filtered rather
    than complete.
    """
    if corpus is None:
        return ""
    try:
        rows = version.section(section)
    except SectionNotFound:
        return ""
    if not isinstance(rows, list) or index >= len(rows):
        return ""
    row = rows[index]
    if not isinstance(row, list):
        return ""
    found = corpus.slots_of_length(len(row), section)
    if not found:
        return ""
    shown = ", ".join(f"`save.{one}`" for one in found[:CORRELATION_LIMIT])
    extra = len(found) - CORRELATION_LIMIT
    return f"{len(row)} entries; {shown}" + (f", and {extra} more" if extra > 0 else "")


def write_unknowns(
    entries: dict[tuple[str, int], Entry],
    wanted: dict[str, set[int]],
    path: Path,
    version: Version,
    corpus: Corpus | None = None,
) -> int:
    """Escalate the entries a repository needs but nothing in the game names."""
    rows = []
    shared = shared_index_names()
    for section, indexes in sorted(wanted.items()):
        for index in sorted(indexes):
            entry = entries.get((section, index))
            if entry is None:
                rows.append((section, index, "no reference anywhere in the bundle", 0))
            elif not entry.name:
                rows.append((section, index, "read, but by nothing that carries a name", entry.hits))
            elif (section, entry.name) in shared:
                # Named, but the name is the rule that reads it and that rule
                # reads several slots of this section -- so it tells a reader
                # which rule to look at and nothing about which slot this is.
                # The page does not print these either.
                rows.append(
                    (
                        section,
                        index,
                        f"read by `{entry.name}`, which reads several slots here",
                        entry.hits,
                    )
                )

    lines = [
        "# Indexes I could not identify",
        "",
        "A repository reads each of these entries, but nothing in the game names it,",
        "so I cannot check the index is the right one. Copying it on faith is exactly",
        "how wrong-but-plausible data reaches the wiki.",
        "",
        "If you know what any of these hold, add it to `overrides/section_indexes.toml`",
        "and the port becomes verifiable:",
        "",
        "```toml",
        "[[entry]]",
        'section = "HolesInfo"',
        "index = 54",
        'name = "JarBonuses"',
        'evidence = "wiki"',
        "```",
        "",
        f"**{len(rows)} to identify.**",
        "",
    ]
    found = {
        (section, index): _correlation(section, index, version, corpus)
        for section, index, _why, _hits in rows
    }
    filled = sum(1 for one in found.values() if one)
    lines += [
        "The last column is the only thing a real cloud save can offer here, and",
        "it is weaker than it looks. It says a player's save holds a row of the",
        "same size, in a container whose name shares a word with this section --",
        "which is a candidate for *what indexes the row* and never a name for it.",
        f"Empty for {len(rows) - filled} of these, because a size match with no name"
        " test is twenty candidates apiece and says nothing at all.",
        "",
        "| Section | Index | Why | References in bundle | A save row of the same size |",
        "| --- | ---: | --- | ---: | --- |",
    ]
    for section, index, why, hits in rows:
        correlation = found[(section, index)] or "--"
        lines.append(f"| `{section}` | {index} | {why} | {hits} | {correlation} |")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(rows)


def _corpus(saves: Path, version: Version) -> Corpus | None:
    """The real saves, or nothing when they are not there.

    A missing save directory is not an error here: the atlas is about the game's
    own tables and worked before any save existed. The column goes empty and the
    report says so, rather than the run failing over a file this analysis does
    not depend on.
    """
    try:
        return load_corpus(saves, version)
    except (FileNotFoundError, NotADirectoryError):
        return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="A 3.0 tree.")
    parser.add_argument("--version", default="1.19")
    parser.add_argument("--bundle", type=Path)
    parser.add_argument(
        "--saves",
        type=Path,
        default=paths.SAVES_ROOT,
        help="Real cloud saves, for the length-correlation column.",
    )
    args = parser.parse_args()

    data = args.bundle.read_bytes() if args.bundle else load_bundle().data
    version = Version(args.version)
    sections = {p.stem for p in (paths.SECTIONS_ROOT / args.version).glob("*.json")}
    entries = build(data, sections)

    wanted = used_indexes(args.source, ragged_sections(args.version, sections))

    named = write_overrides(entries, paths.OVERRIDES_DIR / "section_indexes.toml")
    unknown = write_unknowns(
        entries,
        wanted,
        REPORTS / "unknown-indexes.md",
        version,
        _corpus(args.saves, version),
    )

    by_rule = sum(1 for e in entries.values() if e.confidence == "rule")
    by_function = sum(1 for e in entries.values() if e.confidence == "function")
    print(f"section indexes referenced anywhere : {len(entries)}")
    print(f"  named by a rule                   : {by_rule}")
    print(f"  named only by their function      : {by_function}")
    print(f"  written to overrides              : {named}")
    print()
    needed = sum(len(v) for v in wanted.values())
    print(f"indexes a 3.0 repository reads      : {needed}")
    print(f"  still unidentified                : {unknown}  -> reports/unknown-indexes.md")


if __name__ == "__main__":
    main()
