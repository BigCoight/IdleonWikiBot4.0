"""Where every NPC stands, and the places the game disagrees with itself.

Three sources say where an NPC is and no two of them are the same claim:

* ``head.location`` -- **the wiki's word, not the game's.** Held by hand in
  ``overrides/tables/npc_heads.toml``, a single string, and the only surviving
  record of a scrape nothing can regenerate. It is never written to.
* the map files -- an NPC actor stands on a map, and the map's own compiled
  behaviour says which NPC it is.
* ``MapMainNPC`` -- a shipped table naming each map's headline NPC. Not a
  census: a fifth of its values are monster ids or the game's own padding.

The last two are joined into ``Npc.derived_maps``; this page is where the first
meets them. **Nothing here resolves anything.** Where the wiki spells a place
differently from the map -- `Trappers Folly` against `Trappers Folley` -- both
spellings are printed and neither is preferred, because nothing in the data
says which the developer meant.

Run it with ``python -m idleonwikibot.core.tools.reports.npc_places --version 1.20d``.
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.models.npcs.npc import Npc
from idleonwikibot.models.npcs.npc_place import NpcPlace, PlacementEvidence
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.npcs.npc_repo import NpcRepo

#: Where the page goes.
REPORT = paths.REPORTS_ROOT / "npc-placement.md"


@dataclass(frozen=True)
class Disagreement:
    """One NPC whose declared location is no map it is placed in."""

    npc: Npc
    declared: str

    @property
    def shown(self) -> list[str]:
        """What the game displays the maps it stands in as."""
        return [one.name or one.internal_name for one in self.npc.derived_maps]


@dataclass
class Census:
    """What one build says about where its NPCs are."""

    version: str
    npcs: list[Npc]

    @property
    def placed(self) -> list[Npc]:
        return [one for one in self.npcs if one.derived_maps]

    @property
    def unplaced(self) -> list[Npc]:
        return [one for one in self.npcs if not one.derived_maps]

    @property
    def multi(self) -> list[Npc]:
        return [one for one in self.placed if len(one.derived_maps) > 1]

    @property
    def declared(self) -> list[Npc]:
        return [one for one in self.npcs if _declared(one)]

    @property
    def checkable(self) -> list[Npc]:
        """Placed and declaring a location, so the two can be put side by side."""
        return [one for one in self.placed if _declared(one)]

    @property
    def disagreements(self) -> list[Disagreement]:
        """Every NPC whose declared location names no map it is placed in.

        Compared against the display name, which is the form the declaration is
        written in. A declaration naming an internal name would read as a
        disagreement here, and none does.
        """
        found = []
        for one in sorted(self.checkable, key=lambda npc: npc.name):
            shown = {place.name for place in one.derived_maps if place.name}
            if _declared(one) not in shown:
                found.append(Disagreement(npc=one, declared=_declared(one)))
        return found

    @property
    def evidence(self) -> collections.Counter[str]:
        """Placements by what vouches for them, over every NPC."""
        return collections.Counter(
            place.evidence.value for one in self.npcs for place in one.derived_maps
        )


def _declared(npc: Npc) -> str:
    """What the wiki says the NPC's location is, or nothing.

    Nothing covers two different cases and neither is an error: an NPC with no
    head row at all, and one whose head row leaves the field empty.
    """
    return npc.head.location if npc.head else ""


def gather(version: Version) -> Census:
    """Build the NPCs for one capture and hold them for counting."""
    built = NpcRepo.load(version)
    return Census(version=version.version, npcs=list(built.by_key.values()))


def render(found: Census) -> str:
    return "\n".join(
        [
            *_preamble(found),
            *_the_disagreements(found),
            *_the_unplaced(found),
            *_the_multi_map(found),
            *_every_npc(found),
        ]
    )


def _preamble(found: Census) -> list[str]:
    evidence = found.evidence
    return [
        "# Where every NPC stands",
        "",
        f"**{found.version}**, written by `core.tools.reports.npc_places`; do "
        "not hand-edit.",
        "",
        "Two of the game's own sources place an NPC and a third, the wiki, "
        "declares where it is. This page puts them side by side and settles "
        "nothing: a declared location that disagrees with the map the NPC "
        "stands in is the developer's own inconsistency, and nothing in the "
        "data says which spelling was meant.",
        "",
        "| | |",
        "| --- | ---: |",
        f"| NPCs | {len(found.npcs)} |",
        f"| placed in at least one map | {len(found.placed)} |",
        f"| placed in more than one | {len(found.multi)} |",
        f"| placed nowhere | {len(found.unplaced)} |",
        f"| declaring a location | {len(found.declared)} |",
        f"| placed **and** declaring one | {len(found.checkable)} |",
        f"| of those, agreeing with a map it stands in "
        f"| {len(found.checkable) - len(found.disagreements)} |",
        f"| disagreeing | {len(found.disagreements)} |",
        "",
        "Every placement says which source vouches for it. An actor is a "
        "figure standing on the map; the main-NPC table names a map's headline "
        "NPC and places nothing.",
        "",
        "| Vouched for by | Placements |",
        "| --- | ---: |",
        f"| both | {evidence[PlacementEvidence.Both.value]} |",
        f"| an actor on the map only | {evidence[PlacementEvidence.Actor.value]} |",
        f"| the main-NPC table only | {evidence[PlacementEvidence.Main.value]} |",
        "",
    ]


def _the_disagreements(found: Census) -> list[str]:
    lines = [
        f"## The {len(found.disagreements)} disagreements",
        "",
        "Both sides are printed and neither is corrected. Two are the "
        "developer's own spelling and case, one names a place loosely, one "
        "records a kind of place rather than a place, and one is the declared "
        "field failing: it cannot hold two locations, so two were comma-joined "
        "into a single string.",
        "",
        "| NPC | Declared | Shown as | The map itself |",
        "| --- | --- | --- | --- |",
    ]
    for one in found.disagreements:
        shown = ", ".join(f"`{name}`" for name in one.shown)
        internal = ", ".join(f"`{place.internal_name}`" for place in one.npc.derived_maps)
        lines.append(f"| {one.npc.name} | `{one.declared}` | {shown} | {internal} |")
    lines.append("")
    return lines


def _the_unplaced(found: Census) -> list[str]:
    lines = [
        f"## The {len(found.unplaced)} placed nowhere",
        "",
        "An empty list, never a nearest guess. Each one carries what is known "
        "about it instead.",
        "",
        "| NPC | Kind | Declared location |",
        "| --- | --- | --- |",
    ]
    for one in sorted(found.unplaced, key=lambda npc: npc.name):
        kind = (one.head.kind if one.head else "") or "--"
        lines.append(f"| {one.name} | {kind} | {_declared(one) or '--'} |")
    lines += [
        "",
        "The ones typed `Event` are seasonal and stand in no map the game "
        "ships all year. The rest declare nothing either, and an NPC that "
        "neither source places and the wiki does not describe is one this "
        "project has nothing to say about.",
        "",
    ]
    return lines


def _the_multi_map(found: Census) -> list[str]:
    lines = [
        f"## The {len(found.multi)} in more than one map",
        "",
        "Every map is listed. This is why the derived field is a list: one "
        "field cannot hold three maps, and a field that silently picks one is "
        "worse than one that admits all three.",
        "",
        "| NPC | Maps |",
        "| --- | --- |",
    ]
    for one in sorted(found.multi, key=lambda npc: npc.name):
        maps = ", ".join(_one_map(place) for place in one.derived_maps)
        lines.append(f"| {one.name} | {maps} |")
    lines.append("")
    return lines


def _one_map(place: NpcPlace) -> str:
    """One placement, as internal name, display name and what vouches for it."""
    named = f" ({place.name})" if place.name else " (the name table does not name it)"
    return f"`{place.internal_name}`{named} -- {place.evidence.value}"


def _every_npc(found: Census) -> list[str]:
    lines = [
        "## Every NPC",
        "",
        "| NPC | Declared | Placed in | Vouched for by |",
        "| --- | --- | --- | --- |",
    ]
    for one in sorted(found.npcs, key=lambda npc: npc.name):
        where = ", ".join(f"`{place.internal_name}`" for place in one.derived_maps)
        vouch = ", ".join(sorted({place.evidence.value for place in one.derived_maps}))
        lines.append(
            f"| {one.name} | {_declared(one) or '--'} | {where or '--'} | "
            f"{vouch or '--'} |"
        )
    lines.append("")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20d")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    found = gather(Version(args.version, args.sections_root))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(found), encoding="utf-8")
    print(
        f"{len(found.placed)} of {len(found.npcs)} NPCs placed, "
        f"{len(found.multi)} in more than one map, "
        f"{len(found.disagreements)} declared location(s) disagree "
        f"-> {args.out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
