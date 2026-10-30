"""One picture for every row of every repository: the index the changelog and the bonus lists read.

``wiki-pictures --version N`` builds it once per build into ``exported/<v>/pictures.json``
from each repository's rows, the game's pictures (the images export, by SHA-1) and the
wiki's files (its file list with each file's SHA-1, read-only). Each repository's rule is
in ``overrides/wiki/row_pictures.toml``. A row's picture is the first of:

1. ``item``: the item the row names, drawn by ``{{ItemDisplay}}``;
2. ``none``: no picture, for the reason the rule gives;
3. ``owner``: the picture of the row it is a step of (``Repository|key``, the key a
   pattern filled from the row);
4. ``asset``: the wiki file byte-identical to the game's sprite for the row; where several
   are, the one ``picture`` names, else the first by name;
5. ``picture``: the file the wiki's naming gives, where the wiki holds it, exactly or as
   the one file differing only in case or punctuation;
6. for a repository with no rule, the row's own name as a file (``.png``, ``.gif``).

**Only a file the wiki holds is named**, so a page never draws a broken file link. A row
matching none records what an upload needs: the sprite, and the name ``picture`` gives
it (``wiki-files --pictures``). The readers never ask the wiki: a build without an index
stops them, naming the command.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass, field
from functools import cache, cached_property
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.row_patterns import cased, filled
from idleonwikibot.models.overrides.wiki.row_pictures import RowPicturesFile
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.overrides import wiki_names
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version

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


class MissingIndex(FileNotFoundError):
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

    def names(self, row: Mapping[str, Any], place: int) -> list[str]:
        """The wiki files a row's picture could be, in the order the rule prefers them."""
        found = []
        for pattern in self.picture.split("|"):
            name = filled(pattern.strip(), dict(row), place, words=self.words)
            stem, dot, suffix = name.rpartition(".")
            if self.case == "title" and dot:
                name = f"{cased(stem)}.{suffix}"
            if name:
                found.append(name)
        return found

    def sprite(self, row: Mapping[str, Any], place: int, key: str = "") -> str:
        """The internal path of the row's sprite, or ``""`` where the rule names none."""
        given = self.rows.get(key, "")
        if not (self.asset or given) or "|" in given:
            return ""
        name = given or filled(self.asset, dict(row), place)
        return name if "/" in name else f"{SPRITES}{name}.png"


@cache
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

    @classmethod
    def from_wiki(cls, wiki: Wiki) -> WikiFiles:
        """Every file the wiki holds, with its SHA-1, and its file redirects (read-only)."""
        by_sha1: dict[str, list[str]] = defaultdict(list)
        redirects: set[str] = set()
        for params in ({"action": "query", "list": "allimages", "ailimit": "500", "aiprop": "sha1"},
                       {"action": "query", "list": "allpages", "apnamespace": "6", "apfilterredir": "redirects",
                        "aplimit": "500"}):
            listed = str(params["list"])
            while True:
                got = wiki._call(params)  # noqa: SLF001
                for one in got["query"][listed]:
                    if listed == "allimages":
                        by_sha1[str(one["sha1"])].append(str(one["name"]).replace("_", " "))
                    else:
                        redirects.add(str(one["title"]).partition(":")[2])
                if "continue" not in got:
                    break
                params = {**params, **{key: str(value) for key, value in got["continue"].items()}}
        return cls({sha: tuple(sorted(held)) for sha, held in by_sha1.items()}, frozenset(redirects))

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


def game_hashes(images: Path) -> dict[str, str]:
    """Each internal asset path the images export wrote, to its file's SHA-1.

    Raises:
        FileNotFoundError: If the export has no ``_index.json``.
    """
    index = json.loads((images / "_index.json").read_text(encoding="utf-8"))
    return {asset: hashlib.sha1((images / written).read_bytes()).hexdigest()
            for asset, written in index["written"].items() if (images / written).is_file()}


@dataclass
class Built:
    """The index of one build: each repository's rows, and what the build contradicted."""

    rows: dict[str, dict[str, dict[str, str]]]
    problems: list[str]
    #: The files the wiki held when the index was built, for a name a page shows.
    files: frozenset[str] = frozenset()

    def payload(self, label: str) -> dict[str, Any]:
        return {"_generated": {"from": label}, "rows": self.rows, "problems": self.problems,
                "files": sorted(self.files)}


def _own_name(row: Mapping[str, Any], key: str, game: Mapping[str, str], sprites: frozenset[str],
              wiki: WikiFiles) -> dict[str, str]:
    """A rule-less row's picture: the file its name gives, unless that file holds another sprite.

    The row's own sprite is the game's ``assets/data/<key>.png``. A name match whose bytes are
    another game sprite's (``Witch Hat.png`` for the second Witch Hat) is refused: the row takes
    the wiki file holding its own sprite, or records that its name is taken.
    """
    sprite = f"{SPRITES}{key}.png"
    own = game.get(sprite, "")
    for one in NAME_FIELDS:
        value = row.get(one)
        if not isinstance(value, str) or not value.strip():
            continue
        for name in dict.fromkeys((value.strip(), cased(value.strip()))):
            for extension in EXTENSIONS:
                held = wiki.held(f"{name}{extension}")
                if not held:
                    continue
                shown = wiki.sha1_of(held)
                if own and shown != own and shown in sprites:
                    if holders := wiki.with_bytes(own):
                        return {"file": holders[0], "by": "sprite"}
                    return {"none": f"{held} holds another sprite's bytes; {sprite} has no wiki file", "sprite": sprite}
                return {"file": held, "by": "row name"}
    return {}


def _entry(rule: Rule, key: str, row: Mapping[str, Any], place: int, game: Mapping[str, str], wiki: WikiFiles,
           problems: list[str], where: str, titles: Mapping[str, str]) -> dict[str, str]:
    if "|" in rule.rows.get(key, ""):
        return {"owner": rule.rows[key]}
    if rule.item:
        name = filled(rule.item, dict(row), place).strip()
        name = titles.get(f"{rule.renamed}:{key}", name) if rule.renamed else name
        return {"item": cased(name) if rule.case == "title" else name} if name else {}
    if rule.none:
        return {"none": rule.none}
    if rule.owner:
        repository, _, key = rule.owner.partition("|")
        at = filled(key, dict(row), place)
        return {"owner": f"{repository}|{at}"} if at else {"none": f"names no {repository} row"}
    wanted = rule.names(row, place)
    sprite = rule.sprite(row, place, key)
    if sprite and sprite not in game:
        problems.append(f"{where}: the game holds no sprite {sprite}")
        sprite = ""
    if sprite:
        holders = wiki.with_bytes(game[sprite])
        if holders:
            chosen = next((one for one in wanted if one in holders), holders[0])
            if len(holders) > 1 and chosen not in wanted:
                problems.append(f"{where}: {len(holders)} wiki files hold {sprite}'s bytes; {chosen} is used")
            return {"file": chosen, "by": "sprite"}
    for name in wanted:
        held = wiki.held(name)
        if held:
            return {"file": held, "by": "name"}
    return {key: value for key, value in (("want", wanted[0] if wanted else ""), ("sprite", sprite)) if value}


def build(rows: Mapping[str, Mapping[str, Mapping[str, Any]]], game: Mapping[str, str], wiki: WikiFiles,
          rule_of: Mapping[str, Rule] | None = None, titles: Mapping[str, str] | None = None) -> Built:
    """The index of every row.

    Args:
        rows: Each repository's rows by key, as the export writes them, in the repository's order.
        game: Each internal asset path to its picture's SHA-1.
        wiki: The files the wiki holds.
        rule_of, titles: The rules and the wiki's titles (``Source.titles``); by default the override files'.
    """
    rule_of, titles = rules() if rule_of is None else rule_of, wiki_names() if titles is None else titles
    problems: list[str] = []
    sprites = frozenset(game.values())
    out: dict[str, dict[str, dict[str, str]]] = {}
    for repository, held in rows.items():
        rule = rule_of.get(repository)
        out[repository] = {
            key: (_entry(rule, key, row, place, game, wiki, problems, f"{repository} {key}", titles) if rule is not None
                  else _own_name(row, key, game, sprites, wiki))
            for place, (key, row) in enumerate(held.items())
        }
    for repository, entries in out.items():
        for key, entry in entries.items():
            if "owner" not in entry:
                continue
            of, _, at = entry["owner"].partition("|")
            owned = out.get(of, {}).get(at)
            if owned is None:
                problems.append(f"{repository} {key}: its owner {of} {at} is no row")
                entries[key] = {}
            elif "owner" in owned:
                problems.append(f"{repository} {key}: its owner {of} {at} is a step itself")
                entries[key] = {}
            else:
                entries[key] = {**owned, "by": "owner"} if "file" in owned else dict(owned)
    for repository, rule in rule_of.items():
        problems += [f"{repository} {key}: row_pictures.toml names a row this build does not hold"
                     for key in rule.rows if repository in rows and key not in rows[repository]]
    unknown = sorted(set(rule_of) - set(rows))
    problems += [f"{one}: row_pictures.toml has a rule for a repository this build does not hold"
                 for one in unknown]
    return Built(out, problems, wiki.names)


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
        return _loaded(version.version, version.sections_root.parent / "exported")

    def of(self, repository: str, key: str) -> RowPicture:
        """One row's picture; an empty one where it has none.

        An index built before a combined repository existed holds its rows
        under its primary, whose keys it keeps.
        """
        held = self.rows.get(repository)
        if held is None:
            held = self.rows.get(_primaries().get(repository, ""), {})
        entry = held.get(str(key), {})
        return RowPicture(file=entry.get("file", ""), item=entry.get("item", ""))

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
    if not path.is_file():
        raise MissingIndex(label, path)
    raw = json.loads(path.read_text(encoding="utf-8"))
    return PictureIndex(raw["rows"], tuple(raw.get("problems", ())), frozenset(raw.get("files", ())))


def write(built: Built, label: str, exported_root: Path = EXPORTED_ROOT) -> Path:
    """Write a build's index beside its export."""
    path = exported_root / label / INDEX
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(built.payload(label), ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    _loaded.cache_clear()
    return path


@cache
def _primaries() -> dict[str, str]:
    """Each combined repository's primary, by class name."""
    from idleonwikibot.repos._core.combined_captures import combined_repositories

    return {repo.__name__: repo.primary.__name__ for repo in combined_repositories()}
