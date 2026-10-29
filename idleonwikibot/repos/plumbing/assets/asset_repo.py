"""Every file the game ships, named where the data can account for it.

The bundle carries an OpenFL manifest of all 17,936 packaged assets. Their
filenames are internal handles -- ``Ccards27.png``, ``EquipmentHats42.png`` --
so the catalogue is only useful once each one is tied back to the thing it
depicts. Two routes do that, and neither of them guesses:

* the filename *is* an item's internal name, which settles it outright;
* the filename carries a Stencyl resource id -- ``sprite-204-7.png``,
  ``sound-717.mp3`` -- and the game ships its own table of what those ids are
  called;
* the filename carries a scene id -- ``scene-15.mbs``, ``scene-15.scn`` -- and
  the game ships its own table of what those maps are called;
* the filename is a **sprite sheet** -- ``sprite-2-158.png`` -- and the sprite's
  own animation list says which monster that sheet is of;
* the filename is a prefix plus an index, and a binding in
  ``overrides/names/asset_families.toml`` records which table that index counts
  through, along with the evidence for saying so.

Everything else is listed as ``Unnamed``. ``python -m idleonwikibot.core.tools.assets.asset_families``
writes the shortlist of families still to identify.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.extract.errors import StaleSection
from idleonwikibot.core.extract.game_values import records, whole
from idleonwikibot.core.text import file_stem
from idleonwikibot.models.plumbing.assets.asset import Asset, split_family
from idleonwikibot.models.plumbing.assets.asset_kind import AssetKind, NamedBy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import (
    bound_asset_families,
    sprite_sheets,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.plumbing.assets.asset_naming import Naming

#: ``sprite-2-158``: a sprite id and the sheet's position among that sprite's
#: files. Separate from :data:`RESOURCE_NAMED`, which deliberately ignores the
#: second number -- here it is the whole point.
SHEET_NAMED = re.compile(r"sprite-(\d+)-(\d+)")


#: The record types this names things from, **as the row itself declares them**.
#: The ``kind`` beside a row is a typecode, which is a position in that build's
#: own type list rather than a fixed number, so matching on it reads one build's
#: table with another's key.
BACKGROUND, SOUND, ACTOR_TYPE = "MbsBackground", "MbsMusic", "MbsActorType"

#: Where the resource and scene tables are written by the extractor.
RESOURCES_SECTION = "_resources"
SCENES_SECTION = "_scenes"


class AssetRepo(Repository[Asset]):
    sections = ("_assets",)
    place = Place("Assets")

    item_details: ItemDetailRepo
    #: The other of the game's two id namespaces. 77 image filenames are a
    #: monster's registration key -- `Boss2A`, `Bug10`, `Bandit_Bob` -- and the
    #: item tables have no route to a name for any of them.
    monsters: MonsterRepo

    def build(self) -> None:
        sheets, sheet_frames = self._sheet_animations()
        sources = Naming(
            by_internal={
                model.internal_name: model
                for _key, model in self.item_details.items()
                if model.internal_name
            },
            monsters={
                key: model.render()
                for key, model in self.monsters.items()
                if model.render()
            },
            resources=self._resource_names(),
            sheets=sheets,
            sheet_frames=sheet_frames,
            scenes=self._scene_names(),
            bindings=bound_asset_families(),
            # Family bindings name repositories at runtime rather than through an
            # annotation, so they are fetched from the shared loader. It is the
            # same loader that built this repository, so ordering and cycle
            # detection still apply.
            loader=Loader.for_version(self.version),
        )

        for record in self.section():
            path = str(record["id"])
            name = file_stem(path)
            family, index = _split(name)
            display, named_by = sources.name_for(name, family, index)
            self.add(
                path,
                Asset(
                    path=path,
                    name=name,
                    kind=AssetKind(record["kind"]),
                    size=int(record["bytes"]),
                    preload=bool(record["preload"]),
                    display_name=display,
                    named_by=named_by,
                    family=family,
                    frames=sources.sheet_frames.get(name),
                    monster=(
                        sources.sheets.get(name)
                        if named_by is NamedBy.Sprite
                        else None
                    ),
                    index=index,
                ),
            )

    def _resource_names(self) -> dict[str, str]:
        """Stencyl's names for the numbered assets, keyed by filename prefix.

        Absent when the extraction had no packed asset blob to read the table
        out of. That costs the numbered names and nothing else, so it is not an
        error -- a bundle handed over on its own has no blob beside it.

        Raises:
            StaleSection: If the section is present but older than the fields
                this reads. Absent and stale are different answers: one is a
                capture that never had the table, the other is one whose table
                is a command away.
        """
        if not self.version.has_section(RESOURCES_SECTION):
            return {}
        names: dict[str, str] = {}
        for record in resource_records(self.version):
            name = str(record.get("name") or "")
            if not name:
                continue
            kind = str(record["type"])
            if kind == SOUND:
                names[f"sound-{record['id']}"] = name
            elif kind == BACKGROUND:
                names[f"background-{record['id']}"] = name
            elif kind == ACTOR_TYPE and record.get("spriteId") is not None:
                # The actor type's name, which is what the sprite as a whole is:
                # `NPCs`, `Scenery2`, `Monster`. It answers for every one of that
                # sprite's files, so it is asked after the sheet route, which
                # knows which picture a single file is.
                names[f"sprite-{record['spriteId']}"] = name
        return names

    def _sheet_animations(self) -> tuple[dict[str, str], dict[str, int]]:
        """Which animation each sheet holds, and how many frames that has.

        ``sprite-2-158`` -> ``w6a1``, and ``sprite-2-158`` -> 26.

        **An animation states its own id and the id is the number in the
        filename.** ``sprite-84-37.png`` is animation 37, not the thirty-eighth
        animation, and a file whose number no animation claims is left unnamed.
        Six of the game's 861 sprite files are that: spare art a sprite ships
        with nothing behind it.

        **Counting instead is the tempting wrong answer.** Matching the *k*th
        animation to the *k*th file that ships looks equivalent and is not: a
        record may list its animations out of id order, and a sprite may ship a
        file no animation claims, either of which slides every later name along
        by one. That is a real monster's name on another monster's picture -- a
        wrong answer with a plausible one in front of it. Measured against the
        size each animation records for its own sheet, counting had 75 of 534
        sheets under the wrong name.

        Raises:
            StaleSection: If the section predates the id. Falling back to the
                count for those captures is the same wrong answer arrived at
                more politely, and it would have to be kept working for every
                later change to the table.
        """
        if not self.version.has_section(RESOURCES_SECTION):
            return {}, {}
        shipped = {
            stem
            for record in self.section()
            if SHEET_NAMED.fullmatch(stem := file_stem(str(record["id"])))
        }

        sheets: dict[str, str] = {}
        counts: dict[str, int] = {}
        frames: dict[str, int] = {}
        for record in resource_records(self.version):
            animations = record.get("animations")
            if not isinstance(animations, list):
                continue
            for animation in animations:
                name = str(animation.get("name") or "")
                durations = animation.get("durations")
                count = len(durations) if isinstance(durations, list) else 0
                if name and count:
                    frames[name] = count
                stem = f"sprite-{record['id']}-{animation['id']}"
                if stem not in shipped:
                    continue
                if name:
                    sheets[stem] = name
                if count:
                    counts[stem] = count
        _bind_by_hand(sheets, counts, frames)
        return sheets, counts

    def _scene_names(self) -> dict[int, str]:
        """The game's names for the numbered maps, keyed by scene id.

        Absent for the same reason as the resource names: the table is packed
        into ``default.pak``, so a bundle extracted without its blob has no map
        names and every ``scene-<id>`` file stays honestly unnamed.
        """
        if not self.version.has_section(SCENES_SECTION):
            return {}
        return {
            whole(record["id"], f"{SCENES_SECTION} id"): str(record["name"])
            for record in self.version.section_records(SCENES_SECTION)
            if record.get("name")
        }


def _bind_by_hand(
    sheets: dict[str, str], counts: dict[str, int], frames: dict[str, int]
) -> None:
    """Apply ``overrides/sprites/sprite_sheets.toml``, in place.

    **An entry always wins**, the rule `sprite_grids.toml` already uses: an
    entry is only worth writing where the derived answer is wrong, and a file
    that could only fill gaps could not correct one. So a monster named there
    gives up whichever sheet was derived for it, and a sheet claimed there gives
    up whichever monster it had.

    The file is empty. The game states which picture each animation is drawn on,
    so there is nothing here for a person to work out; the route stays because
    a build that broke that rule would need somewhere to say so.

    The frame count comes from the animation's **own record entry**, looked up
    by name rather than by position, and sprite 2 has no two animations sharing
    a name, so the lookup is unambiguous.
    """
    bindings = sprite_sheets()
    if not bindings:
        return
    for stem, monster in list(sheets.items()):
        if monster in bindings and bindings[monster] != stem:
            del sheets[stem]
            counts.pop(stem, None)
    for monster, stem in bindings.items():
        sheets[stem] = monster
        count = frames.get(monster)
        if count:
            counts[stem] = count
        else:
            counts.pop(stem, None)


def resource_records(version: Version) -> list[dict[str, Any]]:
    """One capture's resource table, or a refusal if an older extractor wrote it.

    Two fields carry the whole of what this module asks the table for: a
    record's **type**, which says whether a row names a sound, a background or a
    sprite, and an animation's **id**, which is the number in the sheet's
    filename. A section written before either was carried still parses, and
    answers wrongly rather than emptily.

    Raises:
        StaleSection: If either field is missing anywhere in the section.
            **Not a fallback and not a warning.** The typecode beside a row
            looks like a way to read the older shape and is not one: it is a
            position in that build's own type list, so reading it as though it
            were fixed puts a record's own id back as its name -- ``'f'`` where
            the answer is ``Scenery2``, on a row that looks perfectly ordinary.
            A capture is brought current by re-extracting that one, which is
            what the message says.
    """
    section = version.section_records(RESOURCES_SECTION)
    if any(not record.get("type") for record in section):
        raise StaleSection(
            RESOURCES_SECTION,
            version.version,
            "a record stated its type",
            "the names it holds for the numbered assets",
        )
    if any(
        animation.get("id") is None
        for record in section
        for animation in records(record.get("animations") or [], f"{RESOURCES_SECTION} animations")
    ):
        raise StaleSection(
            RESOURCES_SECTION,
            version.version,
            "an animation stated its id",
            "which picture each sprite sheet is of",
        )
    return section


#: The family split, which lives on the model beside the fields it fills in.
_split = split_family


