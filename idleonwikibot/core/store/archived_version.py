"""One captured build in the archive: its artefacts, and what it holds by world, category and monster."""

from __future__ import annotations

import json
from collections.abc import Callable, Generator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from idleonwikibot.core.export.images import Category
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.rules import SavedRules
from idleonwikibot.core.sprites.grouping import NO_WORLD as _NO_WORLD
from idleonwikibot.core.sprites.grouping import sprite_folder
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.models._core.exported_data import ExportedData, ExportedRow
from idleonwikibot.models._core.manifest import ExtractionManifest
from idleonwikibot.models._core.plain_values import Document
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord, AssetRecords
from idleonwikibot.repos._core.places import key_of
from idleonwikibot.repos._core.renamed import current_keyed

if TYPE_CHECKING:
    from idleonwikibot.core.store.archive import Archive
    from idleonwikibot.repos._core.base import AnyRepository
    from idleonwikibot.repos._core.overrides.names import FamilyBinding


#: Where a picture of an item goes, and a picture of a monster. These are
#: `ItemDetailRepo`'s and `MonsterRepo`'s export folders, written out rather
#: than imported: reaching for those two classes here would pull the whole
#: repository package into the archive for two strings, and a capture is
#: read long after the code that built it.
ITEM_CATEGORY = "Items"


ENEMY_CATEGORY = "Enemies"


#: Where a monster's sprite sheet and the animations cut from it live, under
#: `Enemies/`. The layout is ``Sprites/<category>``, one level under the world.
SPRITES = "Sprites"


#: Re-exported so callers that already import this module for `SPRITES` get the
#: matching leftover folder from the one place that defines it.
NO_WORLD = _NO_WORLD


class MissingArtefact(FileNotFoundError):
    """A capture does not hold the file a comparison needs."""


#: Each build's data export read inside :func:`holding_data`, by its file; None outside one.
_held: dict[Path, ExportedData] | None = None


@contextmanager
def holding_data() -> Generator[None]:
    """Read each build's data export once while this is open, and let every read go when it closes.

    A comparison reads both builds' exports several times over. Nobody in it may change what it reads, and
    nothing in it may write an export it has read.
    """
    global _held  # noqa: PLW0603 -- one run's reads, shared by every version object of a build
    if _held is not None:
        yield
        return
    _held = {}
    try:
        yield
    finally:
        _held = None


@dataclass(frozen=True)
class ArchivedVersion:
    """One capture, and the artefacts it holds."""

    entry: VersionEntry
    directory: Path
    #: The archive it came out of, so a reader can reach its inputs.
    archive: Archive | None = None

    @property
    def label(self) -> str:
        return self.entry.label

    def path(self, artefact: Artefact) -> Path:
        return self.directory / artefact.filename

    def holds(self, artefact: Artefact) -> bool:
        return self.path(artefact).is_file()

    @property
    def has_bundle(self) -> bool:
        return self.archive is not None and self.archive.has_bundle(self.entry.sha256)

    @property
    def has_pak(self) -> bool:
        return self.archive is not None and self.archive.has_pak(self.entry.sha256)

    def inputs(self) -> str:
        """What of the game's own files this capture kept, for `archive list`."""
        held = [
            name
            for name, present in (("bundle", self.has_bundle), ("pak", self.has_pak))
            if present
        ]
        return "+".join(held) or "-"

    def _content(self, artefact: Artefact) -> Json:
        """One artefact's file, as JSON.

        Raises:
            MissingArtefact: If this capture does not hold it. The message names
                the command that writes it, because reporting "no changes" for a
                comparison that could not be made is the failure this whole
                package exists to prevent.
        """
        path = self.path(artefact)
        if not path.is_file():
            raise MissingArtefact(
                f"{self.label} has no {artefact.filename}, so {artefact.describes} "
                f"cannot be compared.\nIt is written by:\n    "
                f"{artefact.produced_by(self.label)}"
            )
        content: Json = json.loads(path.read_text(encoding="utf-8"))
        return content

    def manifest(self) -> ExtractionManifest:
        """What the extraction found, and each section's outcome.

        Raises:
            MissingArtefact: If this capture holds no manifest.
        """
        return ExtractionManifest.from_entry(Document.of(self._content(Artefact.MANIFEST), f"{self.label} manifest").values)

    def assets(self) -> list[AssetRecord]:
        """Every file the build ships.

        Raises:
            MissingArtefact: If this capture holds no asset manifest.
        """
        return AssetRecords.of(self._content(Artefact.ASSETS), f"{self.label} assets").values

    def rules(self) -> SavedRules:
        """The game's rules as the capture saved them.

        Raises:
            MissingArtefact: If this capture holds no rules.
        """
        return SavedRules.from_json(self._content(Artefact.RULES), f"{self.label} rules")

    def data(self) -> ExportedData:
        """The data export, under today's repository and field names.

        A capture keeps the names its code used when it was stored, and a
        reader asking for ``Enemies/MonsterMapRepo`` of a capture that stored it
        as ``Enemies/MapDataRepo`` would otherwise find nothing and carry on.

        Raises:
            MissingArtefact: If this capture holds no data export.
        """
        path = self.path(Artefact.DATA)
        if _held is not None and path in _held:
            return _held[path]
        stored = ExportedData.of(self._content(Artefact.DATA), f"{self.label} data")
        found = ExportedData(values=current_keyed(stored.values))
        if _held is not None:
            _held[path] = found
        return found

    def asset_categories(self) -> dict[str, Category]:
        """Which repository's subject each asset is a picture of, where one is.

        The repository decides the folder. Three routes, all read from the
        archived export rather than a live build, so
        this answers for a capture whose sections are long gone:

        * the filename **is** an item's internal name -- 2,412 images -- so it is
          a picture of an item, filed under that item's own ``Type``;
        * the filename is a **monster's** registration key -- 150 -- so it is a
          picture of an enemy;
        * the filename is a **sprite sheet** whose animation is a monster's, so
          it goes to ``Enemies/Sprites/<world>/`` beside the animations cut from
          it;
        * the family carries a **confirmed binding** in `asset_families.toml`, so
          it is a picture of whatever that repository holds.

        Item beats monster where both apply, which is not a tiebreak but the
        order `AssetRepo` already names in: 73 filenames are both an item id and
        a monster id -- 52 ids and their scale variants -- and the picture the
        item route named is the item's icon.

        **A bound row's own category is part of the answer**, so
        `CardsA0.png` reads `Cards/Blunder Hills` rather than `Cards`. Only a
        binding with a `key` template contributes one: an offset binding indexes
        the *ordered* export, which keeps the placeholders the keyed export drops,
        so resolving one from `data.json` would be off by however many
        placeholders precede it -- and a picture filed under the wrong set is
        worse than one filed under none.

        Returns:
            Asset path to :class:`export.images.Category` -- ``Item``,
            ``Enemies``, ``Cards`` plus the row's ``Blunder Hills``. Absent for an asset no repository accounts
            for, which is 73% of them: the game ships far more pictures than it
            ships data about, and a category invented for those would be a guess.
        """
        from idleonwikibot.repos._core.overrides import bound_asset_families
        from idleonwikibot.repos._core.registry import by_name

        if not self.holds(Artefact.DATA):
            return {}
        data = self.data()
        rows = data.rows(key_of("AssetRepo"))
        monsters = set(data.rows(key_of("MonsterRepo")))
        items = data.rows(key_of("ItemDetailRepo"))
        worlds = monster_worlds(data)
        keys = _monster_keys(data)
        companions = set(data.rows(key_of("CompanionRepo")))
        bindings = bound_asset_families()
        bound = {
            prefix: _category_of(binding.repo, by_name)
            for prefix, binding in bindings.items()
        }

        categories: dict[str, Category] = {}
        for key, row in rows.items():
            if row.get("namedBy") == "Item":
                categories[key] = Category(
                    ITEM_CATEGORY, _item_type(items, str(row.get("name") or ""))
                )
            elif row.get("name") in monsters:
                categories[key] = Category(ENEMY_CATEGORY)
            elif row.get("namedBy") == "Sprite":
                display = str(row.get("displayName") or "")
                # Not `key`: that is the asset's path and the loop variable, and
                # shadowing it files 219 categories under a monster id rather
                # than under a picture. Nothing fails; the sheets quietly stop
                # being categorised.
                monster = keys.get(display, "")
                folder = sprite_folder(
                    monster, worlds.get(display, ""), monster in companions
                )
                categories[key] = Category(ENEMY_CATEGORY, f"{SPRITES}/{folder}")
            elif (category := bound.get(str(row.get("family") or ""))) is not None:
                family = str(row.get("family") or "")
                within = _row_category(data, category, bindings[family], row)
                categories[key] = Category(category, within)
        return categories

    def asset_names(self) -> dict[str, str]:
        """What each asset depicts, from the archived export.

        ``AssetRepo`` is keyed by path and its keyed and ordered exports are
        identical -- 17,936 rows either way on 1.19, none of them placeholders --
        so the merged ``data.json`` carries the names and the ordered export does
        not need archiving as well.

        Absent is fine: the asset diff still runs, it just reads in the game's
        internal names.
        """
        if not self.holds(Artefact.DATA):
            return {}
        return self.data().texts(key_of("AssetRepo"), "displayName")


def _monster_keys(data: ExportedData) -> dict[str, str]:
    """Monster display name -> registration key, from the archived export.

    A sprite sheet's row carries the name and not the key, and the key is what
    `sprite_groups` is written against -- `Pet0` rather than `Squirrel`, because
    a registration key is stable across the renames a display name goes through.
    """
    return {name: key for key, name in data.texts(key_of("MonsterRepo"), "name").items()}


def monster_worlds(data: ExportedData) -> dict[str, str]:
    """Monster display name -> the world the map table places it in.

    Keyed by display name rather than by registration key, because a sprite
    sheet's row carries the name and not the key -- both sides come out of
    `MonsterRepo.render()`, so they are the same string by construction.
    Checked on 1.20a: 115 display names, none of them in two worlds.

    Covers **112 of 223** sprite sheets. The rest are bosses, pets, crystals and
    spawned-only enemies, which appear in no map table -- so they have no world
    in the data, and inventing one from the shape of their ids would be a guess
    that reads as a fact.
    """
    names = data.texts(key_of("MonsterMapRepo"), "displayName")
    worlds = data.texts(key_of("MonsterMapRepo"), "world")
    return {names[key]: worlds[key] for key in data.rows(key_of("MonsterMapRepo")) if key in names and key in worlds}


def _item_type(items: dict[str, ExportedRow], internal_name: str) -> str:
    """The item's own ``Type`` -- ``Helmet``, ``Monster Drop``, ``Boost Food``.

    The item's own type field is the category where it has one: 2,458 items carry
    it, already title-cased and already the words a player would use, so `Item/`
    becomes a hundred-odd readable folders instead of 2,119 files in one.

    Empty where the item has none, and the picture then sits in `Item/` itself.
    Inventing a folder for it would be a claim the data does not make.
    """
    kind = items.get(internal_name, {}).get("Type")
    return kind.strip() if isinstance(kind, str) else ""


def _row_category(data: ExportedData, category: str, binding: FamilyBinding, row: ExportedRow) -> str:
    """The bound row's own category, where the archived export can reach it.

    Empty whenever anything is missing -- an offset binding, an index past the
    end of the table, a repository whose rows carry no category. Empty means the
    picture is filed under the repository alone, which is a true statement about
    it; a guessed subfolder would not be.
    """
    index = row.get("index")
    if not binding.key or index is None:
        return ""
    within = data.rows(f"{category}/{binding.repo}").get(binding.key.format(index=index), {}).get("category")
    return within.strip() if isinstance(within, str) else ""


def _category_of(repo: str, by_name: Callable[[str], type[AnyRepository]]) -> str:
    """The export folder of a repository named in a family binding.

    Falls back to `General` for a binding naming a repository that no longer
    exists. That is a real state -- a binding outlives a rename -- and it is
    already reported by the loader; failing the whole image export over it would
    lose 17,440 pictures to one stale line of TOML.
    """
    from idleonwikibot.repos._core.places import folder_of

    try:
        return folder_of(by_name(repo))
    except (KeyError, ValueError):
        return "General"
