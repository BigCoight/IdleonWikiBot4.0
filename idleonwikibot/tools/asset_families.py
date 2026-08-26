"""Work out which table an asset family's trailing number counts through.

Asset filenames come in families: 690 ``UISkillIcon`` files, 74 ``CookingMB``,
42 ``Ccards``. Each family is a table rendered as pictures, and naming the
pictures means finding the table.

Three kinds of evidence, and the difference between them matters:

* **code** -- the bundle builds the filename by concatenation, as
  ``addImgInst("SumUpgIc" + r + ".png")``. The surrounding function says what is
  being drawn, which is the only evidence that actually demonstrates anything.
* **count** -- a repository happens to hold exactly as many rows as the family
  has members. On its own this is a coincidence generator: 127 families match
  some repository by size, and ``MineH`` matching ``StatueRepo`` at 32 apiece is
  meaningless.
* **name** -- the prefix reads like the repository's name.

So nothing here writes a binding. It writes ``docs/asset-families.md``, ranked
by how much evidence there is, for a human to confirm into
``overrides/asset_families.toml``. Confirmed bindings are never re-proposed.
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.extract.locate import Definition, find_definitions, parse
from idleonwikibot.extract.manifest import read_manifest
from idleonwikibot.extract.source import load_bundle
from idleonwikibot.logic.dispatch import branches_of
from idleonwikibot.repos.base import Loader, Repository
from idleonwikibot.repos.overrides import asset_families
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.version import Version

ROOT = paths.REPO_ROOT

#: Families smaller than this are sprite variants of a single actor, not tables.
MIN_MEMBERS = 8

#: How many proposals one review round carries. The maintainer's, on 2026-08-25: a document
#: of 300-odd candidates is not reviewable, and reviewing them all at once would
#: mean none of them benefited from the ones confirmed earlier. Each confirmed
#: binding sharpens the next round's evidence, so the count falls faster later.
ROUND = 20

#: ``Ccards27`` -> ``Ccards`` + 27.
NUMBERED = re.compile(r"^(.*?)(\d+)$")

#: What the compiler renamed a function to. Not a name worth reporting -- the
#: same rule the index atlas uses, for the same reason.
MINIFIED = re.compile(r"[A-Za-z_]{1,2}\d*")


@dataclass
class Family:
    """One asset family and everything known about it."""

    prefix: str
    indexes: set[int] = field(default_factory=set)
    #: Enclosing functions and named rules that build one of these filenames,
    #: counted -- a prefix used in twenty places has one real home and nineteen
    #: incidental ones, and the count is what tells them apart.
    sites: Counter[str] = field(default_factory=Counter)
    #: Tables read in the same expression that builds the filename. The index
    #: comes from somewhere, and this is usually it. Counted for the same reason.
    reads: Counter[str] = field(default_factory=Counter)
    #: The prefix that actually appears in the bundle. Usually the family's own,
    #: but a family split by a letter -- ``2CardsA``, ``2CardsB`` -- is built from
    #: the shared ``2Cards`` and only that appears as a literal.
    searched_as: str = ""
    #: Repositories whose own section is read where the filename is built. This
    #: is the game saying which table the index counts through, so it is the one
    #: candidate worth acting on without a human check.
    by_section: list[str] = field(default_factory=list)
    #: Repositories holding exactly as many rows as the family has members.
    same_size: list[str] = field(default_factory=list)
    #: Repositories whose name reads like the prefix, as (name, score).
    similar: list[tuple[str, float]] = field(default_factory=list)

    @property
    def members(self) -> int:
        return len(self.indexes)

    @property
    def span(self) -> str:
        return f"{min(self.indexes)}..{max(self.indexes)}"

    @property
    def contiguous(self) -> bool:
        return self.indexes == set(range(min(self.indexes), max(self.indexes) + 1))

    @property
    def strength(self) -> int:
        """How much evidence there is, for ranking. Code counts for most."""
        return (
            (8 if self.by_section else 0)
            + (2 if self.sites else 0)
            + (2 if self.reads else 0)
            + bool(self.same_size)
            + bool(self.similar)
        )

    @property
    def offset(self) -> int | None:
        """The number on the first file, when it is one the game plausibly used.

        Families start at 0 or 1. Anything else means the prefix split in a place
        that does not correspond to an index at all, and no offset is claimed.
        """
        low = min(self.indexes)
        return low if low in (0, 1) else None


def families(assets: list[Any], folder: str) -> dict[str, Family]:
    """Group one folder's asset names into prefix families."""
    found: dict[str, Family] = {}
    for asset in assets:
        if asset.folder != folder:
            continue
        match = NUMBERED.match(asset.name)
        if match is None or not match.group(1):
            continue
        prefix = match.group(1)
        found.setdefault(prefix, Family(prefix)).indexes.add(int(match.group(2)))
    return {p: f for p, f in found.items() if f.members >= MIN_MEMBERS}


def find_sites(source: bytes, found: dict[str, Family]) -> None:
    """Record where the bundle builds a filename from each prefix.

    Attribution is innermost-first, so a reference inside a nested function is
    credited to that function rather than to whatever encloses it.
    """
    tree = parse(source)
    definitions = find_definitions(tree)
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
                (branch.body.start_byte, branch.body.end_byte, f"{branch.function}.{branch.key}")
            )
    branch_spans.sort(key=lambda s: s[1] - s[0])

    for prefix, family in found.items():
        # The concatenated form: the prefix as a whole string literal, with the
        # index supplied separately. `"Ccards27.png"` written out in full says
        # nothing about the table, so only the bare prefix counts.
        family.searched_as = _literal_prefix(source, prefix)
        if not family.searched_as:
            continue
        needle = f'"{family.searched_as}"'.encode()
        at = 0
        while (at := source.find(needle, at)) != -1:
            offset = at
            at += len(needle)
            family.reads.update(_tables_near(source, offset))
            named = False
            for start, end, rule in branch_spans:
                if start <= offset < end:
                    family.sites[rule] += 1
                    named = True
                    break
            if named:
                continue
            for start, end, definition in spans:
                if start <= offset < end:
                    name = definition.name.removeprefix("_customBlock_")
                    if not MINIFIED.fullmatch(name) and not re.fullmatch(
                        r"[a-z_]?\d*|make|get", name
                    ):
                        family.sites[name] += 1
                    break


#: How far past the prefix literal to look for the expression supplying the index.
#: The whole thing is one concatenation, so it is short.
NEARBY = 120

#: `getGameAttribute("CustomLists").h.HolesInfo[3]` -- both halves name a table.
ATTRIBUTE = re.compile(rb'getGameAttribute\("(\w+)"\)|\.h\.(\w+)\[')

#: Attributes that say nothing about which table an index counts through: player
#: state, UI scratch space, and the generic container every section lives in.
UNINFORMATIVE = frozenset(
    {"CustomLists", "DummyNumber", "DNSM", "OptionsList", "DummyText", "ActorEvents"}
)


#: Below this a prefix is too short to mean anything -- `"Ca"` matches everywhere.
MIN_PREFIX = 3


def _literal_prefix(source: bytes, prefix: str) -> str:
    """The longest form of ``prefix`` the bundle actually writes as a literal.

    Families are split on the trailing number, which is one level too deep when
    a table is laid out across a letter as well: the files are ``2CardsA1`` ..
    ``2CardsH7``, but the code builds them from ``"2Cards"`` and neither
    ``"2CardsA"`` nor anything longer appears. Walking back over the trailing
    letters finds the prefix the game really uses.
    """
    candidate = prefix
    while len(candidate) >= MIN_PREFIX:
        if source.find(f'"{candidate}"'.encode()) != -1:
            return candidate
        if not candidate[-1].isalpha():
            break
        candidate = candidate[:-1]
    return ""


def _tables_near(source: bytes, offset: int) -> set[str]:
    """Tables named in the expression that builds a filename."""
    window = source[offset : offset + NEARBY]
    found = set()
    for match in ATTRIBUTE.finditer(window):
        name = (match.group(1) or match.group(2)).decode()
        if name not in UNINFORMATIVE:
            found.add(name)
    return found


def _covers(files: int, rows: int) -> bool:
    """Whether a family is the right size to be a picture of every row.

    Reading a repository's section next to the filename is not enough on its
    own: the summoning UI reads ``SummonUPG`` while drawing eight button
    sprites, which are not the 82 upgrades. So the family must also be large
    enough to cover the table, and not so much larger that it is plainly
    counting something else. A small surplus is normal -- the game ships spare
    artwork ahead of the rows that will use it.
    """
    return rows <= files <= rows + max(4, rows // 10)


def _words(text: str) -> set[str]:
    spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", text)
    return {word.lower() for word in re.findall(r"[A-Za-z]+", spaced)}


def match_repositories(found: dict[str, Family], version: Version) -> None:
    """Fill in the size and name-similarity candidates for each family."""
    loader = Loader.for_version(version)
    profiles: list[tuple[str, set[str], int, set[str]]] = []
    for cls in all_repositories():
        repo: Repository[Any] = loader.get(cls)
        if not repo.as_list:
            continue
        name = cls.__name__.removesuffix("Repo")
        tokens = _words(name)
        sections = set(repo.resolved_sections())
        for section in sections:
            tokens |= _words(section)
        profiles.append((name, tokens, len(repo.as_list), sections))

    for family in found.values():
        prefix_words = _words(family.prefix)
        for name, tokens, size, sections in profiles:
            if sections & set(family.reads) and _covers(family.members, size):
                family.by_section.append(name)
            if size == family.members:
                family.same_size.append(name)
            score = SequenceMatcher(None, family.prefix.lower(), name.lower()).ratio()
            shared = any(
                word == other
                or (len(word) > 3 and word in other)
                or (len(other) > 3 and other in word)
                for word in prefix_words
                for other in tokens
            )
            if shared or score > 0.6:
                family.similar.append((name, round(score, 2)))
        family.similar.sort(key=lambda pair: -pair[1])


def _round(pending: list[Family]) -> list[str]:
    """The next :data:`ROUND` proposals, as a section to review in one sitting.

    Only families the bundle actually builds by name get in. Padding the round
    out to twenty with the next-best size matches would fill it with exactly the
    coincidences that have twice produced wrong answers here -- a short round is
    the honest outcome when the evidence has run out.
    """
    ready = [f for f in pending if f.sites or f.reads][:ROUND]
    if not ready:
        return [
            "## This round",
            "",
            "Nothing left that the bundle builds by name. What remains is families",
            "with no evidence beyond their size, and a size is not evidence.",
            "",
        ]
    lines = [
        "## This round",
        "",
        f"The {len(ready)} best-evidenced of the {len(pending)} -- a sitting's "
        "review. Confirm",
        "what you can, then regenerate: each binding that lands gives the next",
        "round better evidence than this one had.",
        "",
        "Every family here is built by name somewhere in the bundle. One that",
        "matches a repository on size alone is not here and should not be -- 127",
        "families match something by size, and most of those mean nothing.",
        "",
    ]
    for family in ready:
        lines += [f"### `{family.prefix}` -- {family.members} files, {family.span}", ""]
        lines += _claim(family)
        lines += ["", *_hints(family), "", "```toml", "[[family]]"]
        lines.append(f'prefix = "{family.prefix}"')
        lines.append(
            f'repo = "{family.by_section[0]}Repo"' if family.by_section else 'repo = "?"'
        )
        lines.append(
            f"offset = {family.offset}" if family.offset is not None else "offset = ?"
        )
        lines += ['evidence = "code"' if family.by_section else 'evidence = "?"', "```", ""]
    return lines


def _claim(family: Family) -> list[str]:
    """The one sentence that says how strong this proposal actually is."""
    if family.by_section:
        return [
            f"The game reads **{family.by_section[0]}**'s own section where it builds "
            "this filename, and the family is the right size for it. This is the "
            "game's own answer and wants only a sanity check."
        ]
    if family.reads:
        reads = ", ".join(f"`{r}`" for r, _ in family.reads.most_common(2))
        return [
            f"Built where the game reads {reads}, but no repository owning one of "
            "those is the right size. Which table does the number count through?"
        ]
    where = ", ".join(f"`{s}`" for s, _ in family.sites.most_common(2))
    return [
        f"Built in {where}, which does not say what is being drawn. The function "
        "name is the only lead."
    ]


def _hints(family: Family) -> list[str]:
    """Everything that is suggestive and settles nothing, labelled as such."""
    hints = []
    if family.sites:
        sites = ", ".join(f"`{s}`" for s, _ in family.sites.most_common(2))
        hints.append(f"- Built in: {sites}")
    if family.reads and family.by_section:
        reads = ", ".join(f"`{r}`" for r, _ in family.reads.most_common(2))
        hints.append(f"- Reads: {reads}")
    if family.same_size:
        hints.append(f"- Same size as: {', '.join(family.same_size[:3])} -- a hint only")
    if family.similar:
        names = ", ".join(n for n, _ in family.similar[:3])
        hints.append(f"- Name resembles: {names} -- a hint only")
    return hints or ["- No further evidence."]


def write_report(found: dict[str, Family], confirmed: set[str], path: Path) -> int:
    """List the families still to identify, best-evidenced first."""
    pending = sorted(
        (f for p, f in found.items() if p not in confirmed),
        key=lambda f: (-f.strength, -f.members, f.prefix),
    )
    covered = sum(f.members for p, f in found.items() if p in confirmed)

    lines = [
        "# Asset families still to identify",
        "",
        "Each row is a set of asset files named `<prefix><number>`, which is the",
        "game rendering some table as pictures. Naming the pictures means saying",
        "which table -- and that is a judgement I should not make on a size",
        "coincidence, so these are proposals, not findings.",
        "",
        "To confirm one, add it to `overrides/asset_families.toml`:",
        "",
        "```toml",
        "[[family]]",
        'prefix = "SumUpgIc"',
        'repo = "SummonUpgradeRepo"',
        "offset = 0            # index of the first member",
        'evidence = "code"     # code | count | wiki',
        "```",
        "",
        "`offset` is the number on the *first* file: `Statue1.png` is the first",
        "statue, so offset 1.",
        "",
        f"**{len(confirmed)} families confirmed**, covering {covered} assets. "
        f"**{len(pending)} left**, covering {sum(f.members for f in pending)}.",
        "",
        *_round(pending),
        "## Everything still open",
        "",
        "**Reads its section** is a repository whose own section is read right where",
        "the filename is built -- the game's own answer, and the only column that",
        "settles anything on its own.",
        "",
        "Columns: **Reads** is the table the game looks at in the same expression that",
        "builds the filename, and **Where used** the function around it. Those two are",
        "the game's own account of itself. **Same size** and **Similar name** are",
        "hints and nothing more.",
        "",
        "| Family | Files | Range | Reads its section | Reads | Where used | Same size | Similar name |",
        "| --- | ---: | --- | --- | --- | --- | --- | --- |",
    ]
    for family in pending:
        sites = ", ".join(f"`{s}`" for s, _ in family.sites.most_common(2)) or "—"
        sizes = ", ".join(family.same_size[:3]) or "—"
        similar = ", ".join(n for n, _ in family.similar[:3]) or "—"
        span = family.span + ("" if family.contiguous else " (gaps)")
        reads = ", ".join(f"`{r}`" for r, _ in family.reads.most_common(2)) or "—"
        proven = ", ".join(f"**{n}**" for n in family.by_section[:3]) or "—"
        shown = (
            f"`{family.prefix}`"
            if family.searched_as in ("", family.prefix)
            else f"`{family.prefix}` (as `{family.searched_as}`)"
        )
        lines.append(
            f"| {shown} | {family.members} | {span} | {proven} | {reads} "
            f"| {sites} | {sizes} | {similar} |"
        )
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(pending)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.19")
    parser.add_argument("--bundle", type=Path)
    parser.add_argument("--folder", default="assets/data")
    args = parser.parse_args()

    data = args.bundle.read_bytes() if args.bundle else load_bundle().data
    assets = read_manifest(data)
    found = families(assets, args.folder)
    print(f"assets in {args.folder}: {sum(1 for a in assets if a.folder == args.folder)}")
    print(f"families of {MIN_MEMBERS}+: {len(found)}")

    find_sites(data, found)
    match_repositories(found, Version(args.version, strict=False))

    confirmed = set(asset_families())
    left = write_report(found, confirmed, ROOT / "docs/asset-families.md")

    ready = [
        f
        for f in found.values()
        if f.prefix not in confirmed and f.by_section and f.offset is not None
    ]
    if ready:
        print()
        print("Ready to confirm -- the game reads the repository's own section where")
        print("it builds the filename, and the family is the right size for it:")
        print()
        for family in sorted(ready, key=lambda f: f.prefix):
            print("[[family]]")
            print(f'prefix = "{family.prefix}"')
            print(f'repo = "{family.by_section[0]}Repo"')
            print(f"offset = {family.offset}")
            print('evidence = "code"')
            print(
                f'note = "built next to a read of '
                f'{family.reads.most_common(1)[0][0]}; {family.members} files for the table"'
            )
            print()

    with_code = sum(1 for f in found.values() if f.sites)
    print(f"  built by name in the bundle : {with_code}")
    print(f"  already confirmed           : {len(confirmed)}")
    print(f"  left to identify            : {left}  -> docs/asset-families.md")


if __name__ == "__main__":
    main()
