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
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.extract.errors import StaleSection
from idleonwikibot.core.text import file_stem
from idleonwikibot.models.items.item_detail import ItemDetail
from idleonwikibot.models.plumbing.assets.asset import Asset, split_family
from idleonwikibot.models.plumbing.assets.asset_kind import AssetKind, NamedBy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import (
    FamilyBinding,
    bound_asset_families,
    is_placeholder,
    sprite_sheets,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

#: ``sprite-204-7``, ``background-228-0``, ``sound-717``. The trailing number is
#: a frame or animation index and varies; the resource id is the first one.
RESOURCE_NAMED = re.compile(r"(sound|sprite|background)-(\d+)(?:-\d+)?")

#: ``sprite-2-158``: a sprite id and the sheet's position among that sprite's
#: files. Separate from :data:`RESOURCE_NAMED`, which deliberately ignores the
#: second number -- here it is the whole point.
SHEET_NAMED = re.compile(r"sprite-(\d+)-(\d+)")

#: ``scene-15``, which is both ``scene-15.mbs`` and ``scene-15.scn``. Scene ids
#: live in their own numbering, not Stencyl's resource ids, so they get their own
#: pattern rather than another alternative in the one above.
SCENE_NAMED = re.compile(r"scene-(\d+)")

#: The record types this names things from, **as the row itself declares them**.
#: The ``kind`` beside a row is a typecode, which is a position in that build's
#: own type list rather than a fixed number, so matching on it reads one build's
#: table with another's key.
BACKGROUND, SOUND, ACTOR_TYPE = "MbsBackground", "MbsMusic", "MbsActorType"

#: Where the resource and scene tables are written by the extractor.
RESOURCES_SECTION = "_resources"
SCENES_SECTION = "_scenes"


@dataclass
class _Naming:
    """The five routes to an asset's display name, and the order they are tried.

    The order is not arbitrary and each step of it was earned. An item's own
    internal name and Stencyl's resource table are the game saying what a file
    is, so they come first. **The more specific answer wins**: a sprite sheet's
    animation says which picture that one file is, and the actor type's name
    says what the whole sprite is, so the sheet is asked first -- otherwise
    `Monster` answers for all 238 of sprite 2's files and no monster sheet is
    ever reached. The scene table comes before the family bindings deliberately:
    `scene-15` also splits into the family `scene-` at index 15, so a binding on
    that prefix would otherwise shadow the game's own answer. The family route
    is last because it is the only one that rests on a human's confirmed
    judgement rather than on something the game itself says.

    Anything none of the four names is left `Unnamed`, never guessed at. A
    minified name is worse than admitting the file is unidentified, because it
    looks like an answer.

    **Every route that reads a name out of another table is guarded**, because
    every one of them can come back with something that is not a name. The item
    table calls a card by its own id and calls 278 unused slots `DONTFILL`;
    `MonsterRepo` calls seven of its registrations `Error`, `Filler` or
    `behemoth`'s blank; a family binding can land on a row reading `UNDER
    CONSTRUCTION`. A refused name falls through to the next route, and if
    nothing else answers the file is honestly `Unnamed`.
    """

    by_internal: dict[str, ItemDetail]
    monsters: dict[str, str]
    resources: dict[str, str]
    #: ``sprite-2-158`` -> the animation that sheet holds, which for sprite 2 is
    #: a monster's registration key. Keyed by the whole stem rather than by
    #: sprite id, because working out which animation a file is takes the *set
    #: of files that exist* and that is only known once.
    sheets: dict[str, str]
    #: ``sprite-2-158`` -> how many frames that animation has.
    sheet_frames: dict[str, int]
    scenes: dict[int, str]
    bindings: dict[str, Any]
    loader: Loader
    #: Repositories fetched for a family binding, kept so a binding used by 690
    #: files resolves its repository once.
    targets: dict[str, Repository[Any]] = field(default_factory=dict)

    def name_for(
        self, name: str, family: str | None, index: int | None
    ) -> tuple[str | None, NamedBy]:
        """The best name for one file, and which route produced it.

        The route is returned alongside the name because it is what makes the
        27.3% named figure meaningful: a name from the game's own tables and a
        name from a human's confirmed binding are not the same claim.
        """
        item = self.by_internal.get(name)
        if item is not None and _is_a_name(item.render(), name):
            return item.render(), NamedBy.Item
        monster = self.monsters.get(name)
        if monster is not None and _is_a_name(monster, name):
            return monster, NamedBy.Monster
        # Before the resource route, not after it. Both are the game's own table;
        # this is it read one level deeper, and it is about the single picture
        # rather than about the sprite the picture belongs to. A sprite's actor
        # type has one name for all of its files -- `Monster` covers 238 of them
        # -- so asking it first buries every sheet name underneath it.
        sheet = self.monsters.get(self.sheets.get(name, ""))
        if sheet and _is_a_name(sheet, name):
            return sheet, NamedBy.Sprite
        resource = self.resources.get(_resource_key(name))
        if resource:
            return resource, NamedBy.Resource
        scene = self.scenes.get(_scene_id(name))
        if scene:
            return scene, NamedBy.Scene
        return self._by_family(family, index)

    def _by_family(
        self, family: str | None, index: int | None
    ) -> tuple[str | None, NamedBy]:
        """The row a confirmed family binding says this file is a picture of.

        A binding that resolves to no row still yields no name and no route: the
        family is right about which table, and simply has more pictures in it
        than the table has rows.
        """
        if family is None or family not in self.bindings:
            return None, NamedBy.Unnamed
        binding = self.bindings[family]
        repo = self.targets.get(binding.repo)
        if repo is None:
            repo = self.loader.get(by_name(binding.repo))
            self.targets[binding.repo] = repo
        display = _row_name(repo, index, binding)
        if display is None or not _is_a_name(display, ""):
            return None, NamedBy.Unnamed
        return display, NamedBy.Family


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
        sources = _Naming(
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
            int(record["id"]): str(record["name"])
            for record in self.version.section(SCENES_SECTION)
            if record.get("name")
        }


def _is_a_name(display: str, internal: str) -> bool:
    """Whether a name a table handed back says anything worth recording.

    Two ways it does not, both measured on 1.20a. **The id spelled back**: ten
    items, `CardsA0` among them, whose table entry is their own internal name,
    which is the id spelled back and not a name. And **the game's own
    placeholder vocabulary**: 278 item slots are named `DONTFILL`, seven monsters
    are named `Error` or `Filler`, and three family rows read `UNDER
    CONSTRUCTION`. All of those say the entry is unused; none says what the
    picture is of.

    Refusing them is what makes the later routes reachable -- the card families
    resolve through `CardRepo` and would otherwise never be asked -- and it is
    what stops four different sprite sheets all being called `Error`.

    Pass "" for `internal` where the comparison does not apply, as it does not
    for a family binding: the row is looked up by index, so it was never going
    to be the filename spelled back.
    """
    return bool(display) and display != internal and not is_placeholder(display)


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
    section: list[dict[str, Any]] = version.section(RESOURCES_SECTION)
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
        for animation in record.get("animations") or ()
    ):
        raise StaleSection(
            RESOURCES_SECTION,
            version.version,
            "an animation stated its id",
            "which picture each sprite sheet is of",
        )
    return section


def _resource_key(name: str) -> str:
    """``sprite-204-7`` -> ``sprite-204``, or "" if it is not resource-numbered."""
    match = RESOURCE_NAMED.fullmatch(name)
    return f"{match.group(1)}-{match.group(2)}" if match else ""


def _scene_id(name: str) -> int:
    """``scene-15`` -> 15, or -1 if it is not a scene file.

    -1 rather than ``None`` so the caller can look it up without a branch; no
    scene id is negative, so it can never collide with a real one.
    """
    match = SCENE_NAMED.fullmatch(name)
    return int(match.group(1)) if match else -1


#: The family split, which lives on the model beside the fields it fills in.
_split = split_family


def _row_name(
    repo: Repository[Any], index: int | None, binding: FamilyBinding
) -> str | None:
    """The name of the row an asset's index points at.

    An index past the end of the table is not an error -- the game ships spare
    artwork, and several families run longer than the data they illustrate -- but
    it is not a name either, so the asset stays unnamed.
    """
    if index is None:
        return None
    if binding.key:
        row = repo.get(binding.key.format(index=index))
        if row is None:
            return None
    else:
        at = index - binding.offset
        rows = repo.as_list
        if not 0 <= at < len(rows):
            return None
        row = rows[at]

    # `render()` is the model's wikitext, which for some models is every field
    # laid out end to end. A model that carries a display name means it, and the
    # field it keys itself on is the fallback -- a card's key is `A7`, which is
    # an identifier rather than a name.
    keyed = getattr(getattr(row, "Meta", None), "match_on", None)
    for attribute in ("display_name", "name", keyed):
        if not attribute:
            continue
        value = getattr(row, attribute, None)
        if isinstance(value, str) and value.strip():
            return value.strip()
    rendered = row.render().strip()
    return rendered or None
