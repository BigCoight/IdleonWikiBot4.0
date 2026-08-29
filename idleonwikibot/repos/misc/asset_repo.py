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
  ``overrides/asset_families.toml`` records which table that index counts
  through, along with the evidence for saying so.

Everything else is listed as ``Unnamed``. ``python -m idleonwikibot.core.tools.assets.asset_families``
writes the shortlist of families still to identify.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.models.enums.asset_kind import AssetKind, NamedBy
from idleonwikibot.models.item.item_detail import ItemDetail
from idleonwikibot.models.misc.asset import Asset, split_family
from idleonwikibot.repos.base import Loader, Repository
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.overrides import (
    FamilyBinding,
    asset_families,
    is_placeholder,
    sprite_sheets,
)
from idleonwikibot.repos.registry import by_name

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

#: Stencyl's resource kinds, from :mod:`extract.resources`.
BACKGROUND, SOUND, ACTOR_TYPE = 11, 15, 16

#: Where the resource and scene tables are written by the extractor.
RESOURCES_SECTION = "_resources"
SCENES_SECTION = "_scenes"


@dataclass
class _Naming:
    """The five routes to an asset's display name, and the order they are tried.

    The order is not arbitrary and each step of it was earned. An item's own
    internal name and Stencyl's resource table are the game saying what a file
    is, so they come first. The scene table comes before the family bindings
    deliberately: `scene-15` also splits into the family `scene-` at index 15, so
    a binding on that prefix would otherwise shadow the game's own answer. The
    family route is last because it is the only one that rests on a human's
    confirmed judgement rather than on something the game itself says.

    Anything none of the four names is left `Unnamed`, never guessed at. A
    minified name is worse than admitting the file is unidentified, because it
    looks like an answer (decision 22).

    **Every route that reads a name out of another table is guarded**, because
    every one of them can come back with something that is not a name. The item
    table calls a card by its own id and calls 278 unused slots `DONTFILL`;
    `MonsterRepo` calls seven of its registrations `Error`, `Filler` or
    `behemoth`'s blank; a family binding can land on a row reading `UNDER
    CONSTRUCTION`. A refused name falls through to the next route, and if
    nothing else answers the file is honestly `Unnamed` (decision 129).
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
        resource = self.resources.get(_resource_key(name))
        if resource:
            return resource, NamedBy.Resource
        # After the resource route, not before it: where the resource table
        # names the actor, that name is the game speaking directly, and this is
        # the same table read one level deeper. It only ever answers where the
        # first left off, because a sprite whose actor has a name has 63 files
        # that would otherwise all be called the same thing.
        sheet = self.monsters.get(self.sheets.get(name, ""))
        if sheet and _is_a_name(sheet, name):
            return sheet, NamedBy.Sprite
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
    category = "Misc"

    item_details: ItemDetailRepo
    #: The other of the game's two id namespaces. 77 image filenames are a
    #: monster's registration key -- `Boss2A`, `Bug10`, `Bandit_Bob` -- and had
    #: no route to a name at all until Task 10.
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
            bindings=asset_families(),
            # Family bindings name repositories at runtime rather than through an
            # annotation, so they are fetched from the shared loader. It is the
            # same loader that built this repository, so ordering and cycle
            # detection still apply.
            loader=Loader.for_version(self.version),
        )

        for record in self.section():
            path = str(record["id"])
            name = _stem(path)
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
                    index=index,
                ),
            )

    def _resource_names(self) -> dict[str, str]:
        """Stencyl's names for the numbered assets, keyed by filename prefix.

        Absent when the extraction had no packed asset blob to read the table
        out of. That costs the numbered names and nothing else, so it is not an
        error -- a bundle handed over on its own has no blob beside it.
        """
        if not self.version.has_section(RESOURCES_SECTION):
            return {}
        names: dict[str, str] = {}
        for record in self.version.section(RESOURCES_SECTION):
            name = str(record.get("name") or "")
            if not name:
                continue
            kind = int(record["kind"])
            if kind == SOUND:
                names[f"sound-{record['id']}"] = name
            elif kind == BACKGROUND:
                names[f"background-{record['id']}"] = name
            elif kind == ACTOR_TYPE and record.get("spriteId") is not None:
                # An actor's sprite is what the file is named after, but the
                # sprite's own record holds animation names -- the actor is the
                # thing with a name worth having.
                names[f"sprite-{record['spriteId']}"] = name
        return names

    def _sheet_animations(self) -> tuple[dict[str, str], dict[str, int]]:
        """Which animation each sheet holds, and how many frames that has.

        ``sprite-2-158`` -> ``w6a1``, and ``sprite-2-158`` -> 26.

        **The correspondence is ordinal, not positional.** The game does not
        number its sheets by animation id -- 11 of sprite 2's 249 slots ship no
        picture at all, and the filenames close over the gaps -- so the *k*th
        animation the record lists belongs to the *k*th sheet that **exists**.
        That is why this is worked out here, where the whole manifest is in
        hand, rather than in the extractor.

        Verified before it was built, against a tool that had hardcoded 135 of
        these by hand: 135 of 135, no mismatches (`context/state/assets.md`).
        That check covered the head of the list, which is where all 135 of them
        were, and it is where this is right.

        **The tail is where an ordinal goes wrong, and it did.** The parse used
        to walk past an animation whose record it could not read and carry on
        counting, which moved every sheet after it along by one: 58 of 1.20a's
        219 named sheets carried another monster's name, and `sprite-2-239` --
        the Gold Champion Troll -- was filed and animated as Armadillo.
        `extract.resources._animations` now stops where it loses count, so the
        list is short rather than shifted, and a sheet past the stop keeps its
        internal name. Short is recoverable by reading the record properly.
        Shifted is a real name on the wrong picture, which is decision 22's
        failure with a plausible answer in front of it.
        """
        if not self.version.has_section(RESOURCES_SECTION):
            return {}, {}
        existing: dict[int, list[int]] = {}
        for record in self.section():
            match = SHEET_NAMED.fullmatch(_stem(str(record["id"])))
            if match is not None:
                existing.setdefault(int(match.group(1)), []).append(int(match.group(2)))

        sheets: dict[str, str] = {}
        counts: dict[str, int] = {}
        frames: dict[str, int] = {}
        for record in self.version.section(RESOURCES_SECTION):
            animations = record.get("animations")
            if not isinstance(animations, list):
                continue
            aligned = int(record.get("aligned", len(animations)))
            indexes = sorted(existing.get(int(record["id"]), []))
            for position, animation in enumerate(animations):
                name = str(animation.get("name") or "")
                durations = animation.get("durations")
                count = len(durations) if isinstance(durations, list) else 0
                if name and count:
                    frames[name] = count
                if position >= aligned or position >= len(indexes):
                    continue
                stem = f"sprite-{record['id']}-{indexes[position]}"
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
    items, `CardsA0` among them, whose table entry is their own internal name --
    decision 22's rule, in the one place it had not reached. And **the game's own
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
    """Apply ``overrides/sprite_sheets.toml``, in place.

    **An entry always wins**, the rule `sprite_grids.toml` already uses: the
    bindings worth writing down are the ones the derived answer gets wrong, and
    a file that could only fill gaps could never have corrected the 58 sheets of
    decision 139. So a monster named here gives up whichever sheet the ordinal
    handed it, and a sheet claimed here gives up whichever monster it had.

    The frame count comes from the animation's **own record entry**, looked up
    by name rather than by position. That is the part that was never in doubt --
    what the scan lost was which file an entry belongs to, not what the entry
    says -- and sprite 2 has no two animations sharing a name, so the lookup is
    unambiguous.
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


def _stem(identifier: str) -> str:
    """``assets/data/Ccards27.png`` -> ``Ccards27``."""
    return identifier.rsplit("/", 1)[-1].rsplit(".", 1)[0]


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
