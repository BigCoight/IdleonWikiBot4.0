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

So nothing here writes a binding. This module gathers the evidence;
:mod:`asset_family_report` turns it into ``reports/asset-families.md``, ranked by
how much evidence there is, for a human to confirm into
``overrides/names/asset_families.toml``. Confirmed bindings are never re-proposed, and
the two halves are separate modules so that boundary stays visible.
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
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.locate import Definition, find_definitions, parse
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.dispatch import branches_of
from idleonwikibot.models.plumbing.assets.asset import split_family
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import bound_asset_families
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version

ROOT = paths.REPO_ROOT

#: Families smaller than this are sprite variants of a single actor, not tables.
MIN_MEMBERS = 8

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
    #: How many rows each of those repositories holds. **A surplus is a
    #: question, not a rounding error.** The size test admits a family up to
    #: four files larger than its table, which on a six-row table is a family
    #: two thirds too big -- so the report prints both numbers and only calls a
    #: candidate settled where they are equal.
    by_section_rows: dict[str, int] = field(default_factory=dict)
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


def already_named(version: Version) -> dict[str, int]:
    """Family prefixes every one of whose files another route already names.

    A binding says which table a family's trailing number counts through. Where
    the filename *is* an item's internal name, `AssetRepo` has already answered
    that from the game's own data, and a family binding could only restate it or
    override it with something worse.

    Measured on 1.20a without it: **ten of the round's twenty slots** are
    families already 100% named -- `EquipmentKeychain`, `InvStorage`, `CardsZ`,
    `NPCtoken` and six more -- so half a sitting's review is work already done.
    That is waste of the other kind: not a wrong answer, but a review slot
    spent where there was no question.

    Asked of `AssetRepo` rather than recomputed from the item table. The rule for
    what counts as named lives there, with the resource and scene routes beside
    it, and a second implementation of it here could disagree with the first.

    Returns:
        Prefix to member count, for families that are fully named. A partly named
        family is deliberately absent: `StampB` at 57 of 58 still has a question.
    """
    from idleonwikibot.repos.plumbing.assets.asset_repo import AssetRepo

    total: Counter[str] = Counter()
    named: Counter[str] = Counter()
    for _key, asset in Loader.for_version(version).get(AssetRepo).items():
        if not asset.family:
            continue
        total[asset.family] += 1
        if asset.display_name:
            named[asset.family] += 1
    return {p: n for p, n in total.items() if named[p] == n}


def families(assets: list[Any], folder: str) -> dict[str, Family]:
    """Group one folder's asset names into prefix families."""
    found: dict[str, Family] = {}
    for asset in assets:
        if asset.folder != folder:
            continue
        prefix, index = split_family(asset.name)
        if prefix is None or index is None:
            continue
        found.setdefault(prefix, Family(prefix)).indexes.add(index)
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


def _tables_near(source: bytes, offset: int) -> list[str]:
    """Tables named in the expression that builds a filename, in a fixed order.

    Sorted, and a list rather than a set, because these go into a `Counter` whose
    `most_common` breaks ties on insertion order. Feeding it a set made the
    report's Reads column depend on string hash randomisation: two runs of
    identical code over the same bundle produced different documents, which is
    indistinguishable from the game having changed.
    """
    window = source[offset : offset + NEARBY]
    found = set()
    for match in ATTRIBUTE.finditer(window):
        name = (match.group(1) or match.group(2)).decode()
        if name not in UNINFORMATIVE:
            found.add(name)
    return sorted(found)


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


def match_repositories(found: dict[str, Family], version: Version) -> dict[str, str]:
    """Fill in the size and name-similarity candidates for each family.

    Returns:
        The repositories this build could not build, by name, with why: a build
        extracted before a section existed lacks it, and its repository is left
        out of the matching.
    """
    loader = Loader.for_version(version)
    profiles: list[tuple[str, set[str], int, set[str]]] = []
    unbuilt: dict[str, str] = {}
    for cls in all_repositories():
        name = cls.__name__.removesuffix("Repo")
        try:
            repo: AnyRepository = loader.get(cls)
            if not repo.as_list:
                continue
        except SectionNotFound as error:
            unbuilt[name] = str(error)
            continue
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
                family.by_section_rows[name] = size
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
    return unbuilt


def main() -> None:
    # Imported here, not at module level: the report reads `Family` from this
    # module, so a module-level import back the other way is a cycle. The
    # dependency runs reporter -> gatherer, and only the entry point needs both.
    from idleonwikibot.core.tools.assets.asset_family_report import (
        answered_outright,
        write_report,
    )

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

    version = Version(args.version, strict=False)
    match_repositories(found, version)

    # A family every file of which is already named needs no binding, and a
    # proposal for one spends a review slot on a question nobody has. Narrowed
    # to the families this run actually gathered: `AssetRepo` groups every
    # folder and every size, so counting its 258 against a document that only
    # covers 353 would report an exclusion most of which was never in scope.
    settled = {p: n for p, n in already_named(version).items() if p in found}
    confirmed = set(bound_asset_families())
    left = write_report(
        found, confirmed, paths.REPORTS_ROOT / "asset-families.md", settled
    )

    # The same test the report applies: a family with more files than its
    # table has rows is a question, not an entry to paste.
    ready = [
        f
        for f in found.values()
        if f.prefix not in confirmed
        and f.prefix not in settled
        and answered_outright(f)
        and f.offset is not None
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
    print(f"  already named another way   : {len(settled)}")
    print(f"  left to identify            : {left}  -> reports/asset-families.md")


if __name__ == "__main__":
    main()
