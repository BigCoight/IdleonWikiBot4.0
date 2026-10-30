"""What is still unnamed, and what each one would need.

The naming routes in :mod:`repos.misc.asset_repo` account for a quarter of the
game's pictures. This says what is in the other three quarters -- **grouped, with
a verdict, and ranked by how many pictures the verdict covers** -- so the next
round of work is chosen from evidence rather than from whichever family somebody
happened to notice.

The verdicts are deliberately few, and each is a fact rather than a judgement:

``bound``
    A confirmed binding already covers this family, and these particular indexes
    run past the end of the table it counts through. Nothing is missing. The game
    ships spare artwork, and several families are longer than the data they
    illustrate -- ``UISkillIcon`` is 690 pictures for 680 talents.

``keyed``
    The filename is an exact key in a repository that already builds, and no
    route asks it. **Re-measured every run rather than assumed closed**: a
    newly ported repository opens this seam again.

``resource``
    The filename carries a Stencyl resource id the game's own table holds -- and
    that entry has no name in it. The table is the answer and the answer is
    blank, so nothing downstream can fix it.

``family``
    A family big enough to be worth binding, and nothing binds it. Something
    *could* name these -- usually a table this project has not ported yet -- and
    ``reports/asset-families.md`` is where that evidence is ranked. Kept apart from
    ``none`` because the two need opposite things: work, and an answer nobody
    has.

``none``
    No family to count through, or one too small to be one. Nothing in the
    catalogue's own structure reaches these. **This is the honest ceiling**, and
    it is stated as a number rather than left as the remainder, because a report
    that only lists what could be fixed reads as though everything could be.

Nothing here writes a binding. It keeps the same firewall the family report
does: a tool proposes with its evidence, a human confirms into ``overrides/``,
and a size coincidence is not evidence.
"""

from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.export.images import SCALE_SUFFIX
from idleonwikibot.core.tools.assets.asset_families import MIN_MEMBERS
from idleonwikibot.models.plumbing.assets.asset import Asset
from idleonwikibot.models.plumbing.assets.asset_kind import AssetKind, NamedBy
from idleonwikibot.models.plumbing.assets.asset_records import ResourceRecord
from idleonwikibot.repos._core.declared_sections import rows_of
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import bound_asset_families
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.assets.asset_naming import RESOURCE_NAMED
from idleonwikibot.repos.plumbing.assets.asset_repo import AssetRepo

#: Where the report goes. Prose for a human, beside the other tools' output.
REPORT = paths.REPORTS_ROOT / "unnamed-images.md"

#: How many groups the ranked table carries. The tail is hundreds of families of
#: one or two, and a table nobody scrolls to the end of hides its own top.
LISTED = 40

#: What a group of images with no family at all is filed under.
NO_FAMILY = "(no family)"

#: Where the resource table is written by the extractor.
RESOURCES_SECTION = "_resources"

#: How many members a family needs before "nothing binds this" is work rather
#: than a fact of life. Borrowed from :mod:`core.tools.assets.asset_families` on purpose:
#: that tool decides what gets proposed, and a report claiming a family is
#: bindable while the proposer never offers it would be two answers to one
#: question.
WORTH_BINDING = MIN_MEMBERS


@dataclass
class Group:
    """One family's worth of unnamed pictures, and why they are unnamed."""

    family: str
    verdict: str
    unnamed: int = 0
    #: Pictures of this family that *are* named, which is what tells a binding
    #: that ran out of rows from a family nothing has ever bound.
    named: int = 0
    #: What the verdict points at -- the repository a binding names, the
    #: repository whose keys these are, or the resource id with no name.
    detail: str = ""
    examples: list[str] = field(default_factory=list)

    @property
    def members(self) -> int:
        return self.unnamed + self.named


def unnamed_images(repo: AssetRepo) -> list[Asset]:
    """Every picture with no name, leaving out the 1x copies.

    The 1x copies are unnamed on purpose and there are 2,244 of them, so
    counting them here would put the ceiling a seventh too high.
    """
    return [
        asset
        for asset in repo.as_list
        if asset.kind is AssetKind.Image
        and asset.named_by is NamedBy.Unnamed
        and not asset.name.endswith(SCALE_SUFFIX)
    ]


def repository_keys(version: Version) -> dict[str, str]:
    """``key -> repository`` across every repository that builds.

    Read through the repositories rather than the sections, so that a key this
    says exists is one the data layer agrees exists.
    """
    loader = Loader.for_version(version)
    keys: dict[str, str] = {}
    for repo_cls in all_repositories():
        if not repo_cls(version).sections_present():
            continue
        built = loader.get(repo_cls)
        for key, _row in built.items():
            keys.setdefault(key, repo_cls.__name__)
    return keys


def blank_resources(version: Version) -> set[str]:
    """Resource prefixes -- ``sprite-2`` -- whose table entry carries no name.

    33 of 691 entries on 1.20a. One of them is the actor every monster sprite
    sheet is a frame of, which is why the largest unnamed family in the game is
    unnamed: the table that would name it is the table with the blank in it.
    """
    if not version.has_section(RESOURCES_SECTION):
        return set()
    blank: set[str] = set()
    for record in rows_of(version, ResourceRecord, RESOURCES_SECTION).values():
        if record.name:
            continue
        for number in (record.id, record.sprite_id):
            if number is None:
                continue
            blank.update(
                (f"sprite-{number}", f"background-{number}", f"sound-{number}")
            )
    return blank


def gather(repo: AssetRepo, version: Version) -> list[Group]:
    """Group the unnamed pictures and give each group its verdict."""
    bindings = bound_asset_families()
    keys = repository_keys(version)
    blank = blank_resources(version)
    sizes: Counter[str] = Counter(
        asset.family
        for asset in repo.as_list
        if asset.kind is AssetKind.Image and asset.family
    )
    named_in_family: Counter[str] = Counter(
        asset.family or NO_FAMILY
        for asset in repo.as_list
        if asset.kind is AssetKind.Image and asset.named_by is not NamedBy.Unnamed
    )

    # Keyed by family *and* verdict, so a family whose members do not all fail
    # the same way is reported as the two things it is. `keyed` is a property of
    # one filename rather than of the family, and `(no family)` is not a family
    # at all -- lumping either under one verdict would put a number against a
    # claim that is only true of some of it.
    groups: dict[tuple[str, str], Group] = {}
    for asset in unnamed_images(repo):
        family = asset.family or NO_FAMILY
        verdict, detail = _verdict(asset, family, bindings, keys, blank, sizes)
        group = groups.get((family, verdict))
        if group is None:
            group = Group(family=family, verdict=verdict, detail=detail)
            group.named = named_in_family[family]
            groups[family, verdict] = group
        group.unnamed += 1
        if len(group.examples) < 3:
            group.examples.append(asset.name)
    return sorted(groups.values(), key=lambda g: (-g.unnamed, g.family))


def _verdict(
    asset: Asset,
    family: str,
    bindings: Mapping[str, object],
    keys: dict[str, str],
    blank: set[str],
    sizes: Mapping[str, int],
) -> tuple[str, str]:
    """Why one picture has no name, from the strongest fact available.

    Asked per picture rather than per family. `bound` and `resource` are
    properties of the family and would give the same answer either way, but
    `keyed` is a property of one filename, and a family where three files are
    keys and two hundred are not must not be reported as though all of it were.
    """
    binding = bindings.get(family)
    if binding is not None:
        return "bound", f"{getattr(binding, 'repo', '')} has fewer rows than this"
    if asset.name in keys:
        return "keyed", f"an exact key in {keys[asset.name]}"
    match = RESOURCE_NAMED.fullmatch(asset.name)
    if match is not None:
        prefix = f"{match.group(1)}-{match.group(2)}"
        if prefix in blank:
            return "resource", f"{prefix} is in the resource table with no name"
    if sizes.get(family, 0) >= WORTH_BINDING:
        return "family", f"{sizes[family]:,} files, nothing binds the family"
    return "none", ""


def render(version: str, groups: list[Group]) -> str:
    """The document, ceiling first."""
    total = sum(group.unnamed for group in groups)
    by_verdict: Counter[str] = Counter()
    for verdict in ("bound", "keyed", "resource", "family", "none"):
        by_verdict[verdict] = 0
    for group in groups:
        by_verdict[group.verdict] += group.unnamed
    reachable = total - by_verdict["none"]
    lines = [
        "# Images the data does not name",
        "",
        f"Generated from `{version}` by "
        "`python -m idleonwikibot.core.tools.assets.unnamed_images`. Nothing here is a "
        "binding: it is what the data says is missing, ranked by size.",
        "",
        f"**{total:,} pictures have no name**, in {len(groups):,} groups. The 1x "
        "copies are left out -- they are unnamed on purpose.",
        "",
        "| Verdict | Pictures | What it means |",
        "| --- | ---: | --- |",
        f"| `bound` | {by_verdict['bound']:,} | a binding covers the family, and "
        "the table it counts through has fewer rows than the family has pictures |",
        f"| `keyed` | {by_verdict['keyed']:,} | the filename is an exact key in a "
        "repository, and no naming route asks it |",
        f"| `resource` | {by_verdict['resource']:,} | the game's own resource "
        "table holds this entry, and its name is blank |",
        f"| `family` | {by_verdict['family']:,} | a family of "
        f"{WORTH_BINDING}+ with no binding -- ranked in `asset-families.md` |",
        f"| `none` | {by_verdict['none']:,} | no family to count through, or "
        "one too small to be one |",
        "",
        f"**{by_verdict['none']:,} pictures have nothing to count through** -- "
        "no family, or a family too small to be one -- so no binding can reach "
        "them and no route ever will. That is the honest ceiling. The other "
        f"{reachable:,} are work: mostly the {by_verdict['family']:,} in "
        f"{WORTH_BINDING}+ families that nobody has bound, which usually means "
        "the table they count through is one of the repositories still to port.",
        "",
        f"## The {min(LISTED, len(groups))} largest groups",
        "",
        "| Family | Unnamed | Named | Verdict | Detail | Examples |",
        "| --- | ---: | ---: | --- | --- | --- |",
    ]
    for group in groups[:LISTED]:
        examples = ", ".join(f"`{name}`" for name in group.examples)
        lines.append(
            f"| `{group.family}` | {group.unnamed:,} | {group.named:,} | "
            f"`{group.verdict}` | {group.detail or '--'} | {examples} |"
        )
    lines.append("")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20a")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    version = Version(args.version, args.sections_root)
    repo = Loader.for_version(version).get(AssetRepo)
    groups = gather(repo, version)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(args.version, groups), encoding="utf-8")

    total = sum(group.unnamed for group in groups)
    ceiling = sum(g.unnamed for g in groups if g.verdict == "none")
    print(f"{total:,} unnamed pictures in {len(groups):,} groups")
    print(f"{ceiling:,} of them have nothing in the data to count through")
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
