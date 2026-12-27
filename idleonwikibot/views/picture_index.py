"""One picture for every row of every repository: the index the changelog and the bonus lists read.

``wiki-pictures --version N`` builds it once per build into ``exported/<v>/pictures.json``
from each repository's rows, the game's pictures (the images export, by SHA-1) and the
wiki's files (its file list with each file's SHA-1, read-only). Each repository's rule is
in ``overrides/wiki/row_pictures.toml``. A row's picture is the first of:

1. ``item``: the item the row names, drawn by ``{{ItemDisplay}}``;
2. ``none``: no picture, for the reason the rule gives;
3. ``owner``: the picture of the row it is a step of (``Repository|key``, the key a
   pattern filled from the row, or ``Repository|field=value`` for the row whose field holds it);
4. ``asset``: the wiki file byte-identical to the game's sprite for the row; where several
   are, the one ``picture`` names, else the first by name;
5. ``picture``: the file the wiki's naming gives, where the wiki holds it, exactly or as
   the one file differing only in case or punctuation;
6. for a repository with no rule, the row's own name as a file (``.png``, ``.gif``), or the wiki's
   name for a row the game names nowhere (``bonus_systems.toml`` ``[names]``).

**Only a file the wiki holds is named**, so a page never draws a broken file link. A row
matching none records what an upload needs: the sprite, and the name ``picture`` gives
it (``wiki-files --pictures``). The readers never ask the wiki: a build without an index
stops them, naming the command.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass, field
from functools import cache, cached_property
from pathlib import Path

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.models._core.base import Model
from idleonwikibot.models.overrides.wiki.asset_files import AssetFilesFile
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.models.overrides.wiki.row_pictures import RowPicturesFile
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.read_inputs import note_file
from idleonwikibot.repos._core.row_paths import blanks, cased, filled
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos._core.view import View

#: The index's file, beside the build's export.
INDEX = "pictures.json"

#: The rule file, under ``overrides/wiki/``.
RULES = "row_pictures"

#: The extensions a row's own name is tried with, in order.
EXTENSIONS = (".png", ".gif")

#: The fields a row with no rule is named by, in order.
NAME_FIELDS = ("name", "displayName")

#: Where a bare sprite name lives in the game's assets.
SPRITES = "assets/data/"



class MissingIndex(Carried, FileNotFoundError):
    """A build has no picture index yet."""

    def __init__(self, label: str, path: Path) -> None:
        super().__init__(f"no picture index for {label} at {path}: run `wiki-pictures --version {label}`")


@dataclass(frozen=True)
class Rule:
    """How one repository's rows are pictured (``row_pictures.toml``)."""

    repository: str
    #: The game's sprite for a row: a pattern filled from the row, a bare name under ``assets/data/``.
    asset: str = ""
    #: The wiki's file for a row, by the wiki's naming; several joined by ``|``, tried in order.
    picture: str = ""
    #: The item a row names, drawn by ``{{ItemDisplay}}``.
    item: str = ""
    #: The namespace of ``wiki_names`` (``item``) whose ids are this repository's keys: the wiki's
    #: name for such an id replaces the game's in ``item``, as two items sharing a name are told apart.
    renamed: str = ""
    #: Why the game draws no picture for these rows.
    none: str = ""
    #: The row this one is a step of: ``Repository|key``, the key filled from the row.
    owner: str = ""
    #: ``title``: the game's capitals and underscores as the wiki writes names.
    case: str = ""
    #: A field's value as the file name writes it (a bubble's cauldron to its colour).
    words: dict[str, dict[str, str]] = field(default_factory=dict)
    #: Rows the game draws with a sprite no field of theirs names, by key: the sprite, or
    #: ``Repository|key`` for the row whose picture they share. Checked on every build.
    rows: dict[str, str] = field(default_factory=dict)

    def names(self, row: Mapping[str, Json], place: int) -> list[str]:
        """The wiki files a row's picture could be, in the order the rule prefers them;
        a pattern naming a field the row leaves blank gives none."""
        found: list[str] = []
        for pattern in self.picture.split("|"):
            if blanks(pattern, row):
                continue
            name = filled(pattern.strip(), row, place, words=self.words)
            stem, dot, suffix = name.rpartition(".")
            if self.case == "title" and dot:
                name = f"{cased(stem)}.{suffix}"
            if name:
                found.append(name)
        return found

    def sprite(self, row: Mapping[str, Json], place: int, key: str = "") -> str:
        """The internal path of the row's sprite, or ``""`` where the rule names none."""
        given = self.rows.get(key, "")
        if not (self.asset or given) or "|" in given:
            return ""
        name = given or filled(self.asset, row, place)
        return name if "/" in name else f"{SPRITES}{name}.png"


@cache
def loose(name: str) -> str:
    """A file name with case and everything but letters and digits dropped."""
    return re.sub(r"[^a-z0-9]", "", name.lower())


@dataclass
class WikiFiles:
    """The files the wiki holds: each SHA-1 to the files holding those bytes, and file redirects."""

    by_sha1: dict[str, tuple[str, ...]]
    redirects: frozenset[str] = frozenset()
    names: frozenset[str] = field(init=False)
    _loose: dict[str, list[str]] = field(init=False, repr=False)
    _sha1: dict[str, str] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.names = frozenset(name for held in self.by_sha1.values() for name in held) | self.redirects
        found: dict[str, list[str]] = defaultdict(list)
        for name in self.names:
            found[loose(name)].append(name)
        self._loose = dict(found)
        self._sha1 = {name: sha for sha, held in self.by_sha1.items() for name in held}


    def held(self, name: str) -> str:
        """The file ``name`` stands for on the wiki, or ``""``: itself, or the one
        file it differs from only in case or punctuation."""
        if name in self.names:
            return name
        matched = self._loose.get(loose(name), [])
        return matched[0] if len(matched) == 1 else ""

    def sha1_of(self, name: str) -> str:
        """The SHA-1 of a wiki file, or ``""`` for a redirect or a file whose bytes are unknown."""
        return self._sha1.get(name, "")

    def with_bytes(self, sha1: str) -> tuple[str, ...]:
        """The wiki files holding these bytes, by name."""
        return self.by_sha1.get(sha1, ())


def rules() -> dict[str, Rule]:
    """Each repository's rule, by class name.

    Raises:
        pydantic.ValidationError: If a rule names a field a rule does not take.
    """
    return {
        repository: Rule(repository, asset=one.asset, picture=one.picture, item=one.item, renamed=one.renamed,
                         none=one.none, owner=one.owner, case=one.case, words=one.words, rows=one.rows)
        for repository, one in override_file(RowPicturesFile).repository.items()
    }




@dataclass(frozen=True)
class RowPicture:
    """A row's picture: a file the wiki holds, or an item drawn by ``{{ItemDisplay}}``."""

    file: str = ""
    item: str = ""

    def __bool__(self) -> bool:
        return bool(self.file or self.item)


@dataclass(frozen=True)
class PictureIndex:
    """A build's index, as ``wiki-pictures`` wrote it."""

    rows: Mapping[str, Mapping[str, Mapping[str, str]]]
    problems: tuple[str, ...] = ()
    #: The files the wiki held when the index was built.
    files: frozenset[str] = frozenset()

    @classmethod
    def load(cls, label: str, exported_root: Path = EXPORTED_ROOT) -> PictureIndex:
        """The index ``wiki-pictures`` wrote for a build.

        Raises:
            MissingIndex: If the build has none.
        """
        return _loaded(label, exported_root)

    @classmethod
    def for_version(cls, version: Version) -> PictureIndex:
        """The index of the build a version reads: beside the sections it was read from.

        Raises:
            MissingIndex: If the build has none.
        """
        exported = version.sections_root.parent / "exported"
        # Read once per process, and by every page that asks.
        note_file(exported / version.version / INDEX)
        return _loaded(version.version, exported)

    @cached_property
    def items(self) -> frozenset[str]:
        """Every item name a row is drawn by."""
        return frozenset(item for held in self.rows.values() for entry in held.values() if (item := entry.get("item")))

    def of(self, repository: str, key: str) -> RowPicture:
        """One row's picture; an empty one where it has none.

        An index built before a combined repository existed holds its rows
        under its primary, whose keys it keeps.
        """
        held = self.rows.get(repository)
        if held is None:
            held = self.rows.get(_primaries().get(repository, ""), {})
        entry = held.get(key, {})
        return RowPicture(file=entry.get("file", ""), item=entry.get("item", ""))

    def first_step(self, repository: str, owner: str | int) -> RowPicture:
        """The picture of a stepped repository's first step of ``owner`` (key ``owner:0``): the owner's own."""
        return self.of(repository, f"{owner}:0")

    def named(self, repository: str, name: str) -> RowPicture:
        """A shown name as a file the wiki held, for a repository with no picture rule:
        the name a page draws a row by where its row holds no name field (``Power Statue``)."""
        if repository in rules() or not name:
            return RowPicture()
        for extension in EXTENSIONS:
            found = self._held.held(f"{name}{extension}")
            if found:
                return RowPicture(file=found)
        return RowPicture()

    @cached_property
    def _held(self) -> WikiFiles:
        return WikiFiles({"": tuple(self.files)})

    def unpictured(self) -> dict[str, list[str]]:
        """Each repository's rows with no picture and no recorded reason."""
        found: dict[str, list[str]] = {}
        for repository, entries in self.rows.items():
            keys = [key for key, entry in entries.items() if not {"file", "item", "none"} & set(entry)]
            if keys:
                found[repository] = keys
        return found

    def wanted(self) -> dict[str, dict[str, Mapping[str, str]]]:
        """Each repository's rows the wiki lacks a picture for whose sprite and name are known: an upload."""
        return {repository: picked for repository, entries in self.rows.items()
                if (picked := {key: entry for key, entry in entries.items() if "want" in entry and "sprite" in entry})}


@cache
def _loaded(label: str, exported_root: Path) -> PictureIndex:
    path = exported_root / label / INDEX
    if not generated_files.exists(path):
        raise MissingIndex(label, path)
    raw = json.loads(generated_files.read_bytes(path))
    return PictureIndex(raw["rows"], tuple(raw.get("problems", ())), frozenset(raw.get("files", ())))


def forget_loaded() -> None:
    """Drop the indexes read so far: a build's index was written anew."""
    _loaded.cache_clear()


class RowPictureFile(Model):
    """A row's picture as the index holds it: a file the wiki holds, or an item ``{{ItemDisplay}}`` draws."""

    file: str | None = None
    item: str | None = None


class RowPictures(View[RowPictureFile]):
    """Every row's picture, keyed ``Repository|key``, for a view to join (``Join(RowPictures, on="{repository}|{key}")``).
    A combined repository the index was built before holds its primary's rows under its own name."""

    sections = ()
    place = Place("Pictures")
    source = "derived"

    def build(self) -> None:
        index = PictureIndex.for_version(self.version)
        for repository, entries in index.rows.items():
            self._pictured(repository, entries)
        for combined, primary in _primaries().items():
            if combined not in index.rows:
                self._pictured(combined, index.rows.get(primary, {}))

    def _pictured(self, repository: str, entries: Mapping[str, Mapping[str, str]]) -> None:
        for key, entry in entries.items():
            self.add(f"{repository}|{key}", RowPictureFile(file=entry.get("file"), item=entry.get("item")))


@cache
def asset_files_held() -> dict[str, str]:
    """Each game picture, by its internal path, to the wiki file holding the same bytes
    (``overrides/wiki/asset_files.toml``, written by ``core/wiki/asset_files.py``)."""
    return dict(override_file(AssetFilesFile).files)


class AssetFile(Model):
    """The wiki file holding a game picture's bytes."""

    file: str


class AssetFiles(View[AssetFile]):
    """Each game picture the wiki holds, keyed by its internal path, for a view to join by a sprite field."""

    sections = ()
    place = Place("Pictures")
    source = "derived"

    def build(self) -> None:
        for asset, name in asset_files_held().items():
            self.add(asset, AssetFile(file=name))


@cache
def _primaries() -> dict[str, str]:
    """Each combined repository's primary, by class name."""
    from idleonwikibot.repos._core.combined_captures import combined_repositories

    return {repo.__name__: repo.primary.__name__ for repo in combined_repositories()}


def row_names(repository: str) -> tuple[str, ...]:
    """The wiki's names for ``repository``'s rows the game names nowhere (the reef's corals), by place from 0:
    ``bonus_systems.toml`` ``[names]``, one list per repository in the rows' order. A bonus list, the system's
    own page and the row's picture read the same."""
    return tuple(override_file(BonusSystemsFile).names.get(repository, ()))


def row_name(repository: str, place: int | None) -> str:
    """The wiki's name for the row at ``place``, or "" where it has none."""
    names = row_names(repository)
    return names[place] if place is not None and 0 <= place < len(names) else ""
