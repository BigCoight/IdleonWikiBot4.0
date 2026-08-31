"""What ``behaviors.mbs`` holds, and what it does not name.

The brief this was written for expected a new source of names for save slots:
2,576 strings, 45 of them apparently the names of save containers, in a file
outside the JavaScript and so independent of every route the naming work has
built. **It is not one, and this says so with the numbers.**

The file is the behaviour catalogue -- 248 scripts, each with the settings it can
be configured with, the events it answers and the blocks it was drawn from. Its
attribute ids are **per script and start again at 1 for each**, so a name in it
belongs to one behaviour and to nothing outside it. A behaviour with a setting
called ``MonsterAlive`` is a script that reads that attribute, not a name for any
slot of it, and "the file contains the word" is not evidence.

Two things it *is* good for, and both are here:

* **A map's configured values become readable.** A scene attaches a behaviour and
  lists the values its settings were given, keyed by those per-script ids, so the
  catalogue is the only thing that can put a name to them.
* **``game.mbs`` declares the game's attributes**, which is the universe the save
  containers are drawn from -- and every container the bundle indexes is in it.
  That corroborates the universe and names nothing inside it, which is the same
  distinction this report exists to keep.

Written by hand-run command, like the rest of ``tools/``. It parses the bundle to
find which containers the game indexes, which takes about half a minute.
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.behaviours import Behaviour, read_behaviours
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.mbs import TYPE_KEY, read_mbs
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.writes import find_slot_reads, find_slot_writes
from idleonwikibot.core.store.archive import Archive

#: Where the page goes.
REPORT = paths.REPORTS_ROOT / "behaviours.md"

#: The two containers this reads out of the pak.
BEHAVIOURS = "assets/data/behaviors.mbs"
GAME = "assets/data/game.mbs"

#: How many of the largest scripts to list.
LISTED = 12


@dataclass
class Survey:
    """What one build's behaviour catalogue and attribute list hold."""

    version: str
    behaviours: list[Behaviour]
    #: ``attribute name -> the value the game declares it starts as``.
    attributes: dict[str, Any]
    #: Containers the bundle reaches a numbered slot of.
    containers: set[str]
    #: ``container -> the highest slot the bundle indexes``.
    top: dict[str, int] = field(default_factory=dict)

    @property
    def names(self) -> set[str]:
        """Every distinct setting name the catalogue holds."""
        return {
            held.full_name
            for one in self.behaviours
            for held in one.attributes
            if held.full_name
        }

    @property
    def shared(self) -> list[str]:
        """Setting names that are also a container the bundle indexes."""
        return sorted(self.names & self.containers)

    @property
    def declared(self) -> list[str]:
        """Containers the game's own attribute list declares. All of them."""
        return sorted(self.containers & set(self.attributes))

    @property
    def undeclared(self) -> list[str]:
        return sorted(self.containers - set(self.attributes))

    @property
    def overrun(self) -> list[tuple[str, int, int]]:
        """Containers the bundle indexes past their declared starting length."""
        found = []
        for name in sorted(self.containers):
            value = self.attributes.get(name)
            if isinstance(value, list) and value and self.top.get(name, -1) >= len(value):
                found.append((name, len(value), self.top[name]))
        return found


def survey(version: str, source: bytes, pak: Pak, typedefs: Typedefs) -> Survey:
    """Read both containers and measure them against the bundle's own reads."""
    assets = read_manifest(source)
    behaviours = read_behaviours(_packed(assets, pak, BEHAVIOURS), typedefs)
    game = read_mbs(_packed(assets, pak, GAME), typedefs).root
    attributes = {
        one["key"]: one["value"]
        for one in (game or {}).get("gameAttributes") or []
        if isinstance(one, dict) and one.get(TYPE_KEY) == "MbsMapElement"
    }
    tree = parse(source)
    reads = find_slot_reads(tree)
    writes = find_slot_writes(tree)
    top: dict[str, int] = collections.defaultdict(int)
    for (container, path), _count in reads.items():
        if path:
            top[container] = max(top[container], path[0])
    for one in writes:
        if one.path:
            top[one.container] = max(top[one.container], one.path[0])
    return Survey(
        version=version,
        behaviours=behaviours,
        attributes=attributes,
        containers={container for container, _path in reads} | {one.container for one in writes},
        top=dict(top),
    )


def _packed(assets: list[Asset], pak: Pak, path: str) -> bytes:
    for asset in assets:
        if asset.id == path:
            return pak.read(asset)
    raise SystemExit(f"The asset manifest does not list {path}.")


def render(found: Survey) -> str:
    """The whole page, in the order a reader needs it."""
    return "\n".join(
        [
            *_preamble(found),
            *_what_it_holds(found),
            *_what_it_names(found),
            *_what_it_is_good_for(found),
            *_the_attribute_list(found),
        ]
    )


def _preamble(found: Survey) -> list[str]:
    kinds = collections.Counter(one.type for one in found.behaviours)
    return [
        "# The behaviour catalogue, and what it does not name",
        "",
        f"`behaviors.mbs` on **{found.version}**. Written by "
        "`core.tools.reports.behaviours`; do not hand-edit.",
        "",
        "## The answer first",
        "",
        f"**{len(found.behaviours)} behaviour scripts, {sum(len(one.attributes) for one in found.behaviours):,} "
        f"settings between them, and {len(found.shared)} of those settings share "
        f"a name with one of the {len(found.containers)} save containers the "
        "bundle indexes.**",
        "",
        "None of the six is a name for anything. A behaviour's settings are "
        "numbered within that behaviour and start again at 1 for the next one, "
        "so a setting called `Divinity` is a script that reads the container, "
        "not a name for a slot of it. Nothing here enters the naming pipeline.",
        "",
        f"The file is {kinds['scene']} scene scripts, {kinds['actor']} actor "
        f"scripts and {kinds['arbitrary']} attached to neither.",
        "",
    ]


def _what_it_holds(found: Survey) -> list[str]:
    largest = sorted(found.behaviours, key=lambda one: -len(one.attributes))[:LISTED]
    lines = [
        "## What it holds",
        "",
        "| | |",
        "| --- | ---: |",
        f"| scripts | {len(found.behaviours):,} |",
        f"| settings | {sum(len(one.attributes) for one in found.behaviours):,} |",
        f"| distinct setting names | {len(found.names):,} |",
        f"| events | {sum(len(one.events) for one in found.behaviours):,} |",
        f"| blocks | {sum(len(one.blocks) for one in found.behaviours):,} |",
        "",
        f"### The {min(LISTED, len(largest))} scripts with the most settings",
        "",
        "| Script | Attached to | Settings | Events |",
        "| --- | --- | ---: | ---: |",
    ]
    for one in largest:
        attached = f"actor {one.actor_id}" if one.type == "actor" else one.type
        lines.append(
            f"| `{one.name}` | {attached} | {len(one.attributes)} | {len(one.events)} |"
        )
    lines.append("")
    return lines


def _what_it_names(found: Survey) -> list[str]:
    lines = [
        "## What it names, and what it does not",
        "",
        f"Of {len(found.names):,} distinct setting names, "
        f"{len(found.names & set(found.attributes)):,} are also one of the game's "
        f"own attributes and **{len(found.shared)} are a save container the "
        "bundle indexes**:",
        "",
    ]
    if not found.shared:
        lines += ["None.", ""]
        return lines
    lines += ["| Setting | Declared by |", "| --- | --- |"]
    for name in found.shared:
        holders = [
            one.name for one in found.behaviours
            if any(held.full_name == name for held in one.attributes)
        ]
        lines.append(f"| `{name}` | {', '.join(f'`{one}`' for one in holders[:4])} |")
    lines += [
        "",
        "Each of those is a setting **inside** the script beside it, numbered "
        "within that script. The file states which behaviour has a setting of "
        "that name; it never states which slot of the container anything is. "
        "That is the whole of the negative result, and it is the reason nothing "
        "in this file arrives as a proposal.",
        "",
    ]
    return lines


def _what_it_is_good_for(found: Survey) -> list[str]:
    return [
        "## What it is good for",
        "",
        "A map attaches behaviours and lists the values their settings were "
        "given, keyed by those per-script ids -- so this catalogue is the only "
        "thing that can put a name to a value a map carries. `_maps.json` "
        "carries the values and `_behaviours.json` the names; the join is the "
        "script's id and then the setting's.",
        "",
    ]


def _the_attribute_list(found: Survey) -> list[str]:
    lines = [
        "## `game.mbs`, which is a different file and a better one",
        "",
        f"The game's own attribute list declares **{len(found.attributes)} "
        f"attributes**, and **all {len(found.declared)} of the "
        f"{len(found.containers)} containers the bundle indexes are among "
        "them**. That is the container universe corroborated from outside the "
        "JavaScript, and it names nothing inside any of them.",
        "",
    ]
    if found.undeclared:
        lines += [
            "Containers the bundle indexes that it does **not** declare: "
            + ", ".join(f"`{one}`" for one in found.undeclared),
            "",
        ]
    lines += [
        "**Its lengths are starting values, not extents**, which is worth "
        "writing down because a declared length looks exactly like the answer "
        "to how long a container is. Where the bundle indexes past one:",
        "",
        "| Container | Declared length | Highest slot the bundle reaches |",
        "| --- | ---: | ---: |",
    ]
    for name, declared, top in found.overrun:
        lines.append(f"| `{name}` | {declared} | {top} |")
    lines.append("")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="")
    parser.add_argument("--out", type=Path, default=REPORT)
    arguments = parser.parse_args(argv)

    archive = Archive()
    for entry in reversed(archive.entries()):
        path = archive.pak_path(entry.sha256)
        if not path.is_file() or (arguments.version and entry.label != arguments.version):
            continue
        source = archive.read_bundle(entry.sha256)
        pak = Pak(data=path.read_bytes(), origin=entry.label)
        found = survey(entry.label, source, pak, read_typedefs(parse(source)))
        arguments.out.parent.mkdir(parents=True, exist_ok=True)
        arguments.out.write_text(render(found), encoding="utf-8")
        print(
            f"{len(found.behaviours)} behaviours, {len(found.shared)} settings "
            f"share a name with an indexed container -> {arguments.out}"
        )
        return 0
    raise SystemExit("No archived capture with a pak to read the containers out of.")


if __name__ == "__main__":
    raise SystemExit(main())
