"""A build's new pictures the wiki lacks: each under the name its kind's rule gives, or why it is not sent.

``wiki-files --new-art`` plans them, and ``wiki-publish``'s images batch passes the flag, so
every build's art reaches the wiki with the rest of the send's go. A new picture is one
``new/new.json`` lists with a picture written; one whose bytes a wiki file already holds is
not listed. The rest are judged in order, the first that applies deciding:

1. a ``part`` of ``overrides/wiki/row_pictures.toml`` ``[new_art]``: shown on the wiki another way, never sent;
2. a name ``row_pictures.toml`` gives it by hand, or a ``hand`` kind it belongs to that lacks one;
3. a row's rule (``row_pictures.toml``, through the build's picture index): the name the rule
   gives, or the reason the row has none;
4. a rule's ``asset`` pattern that no row reaches: no row of the game draws it yet;
5. the wiki's naming for the rest of its family, read from the family's files the wiki holds:
   most named by their display name, or most by the game's file name with the number the
   game gives or one more (the wiki often counts from 1 where the game counts from 0);
6. an item's picture: the item's name;
7. a family the wiki holds none of: no wiki convention, not sent;
8. anything else: no rule names it, for the maintainer to decide.

The animations ``sprites`` cut from a build's new sheets join them under the export's names, which
are the wiki's (``<Name> Idle.gif``); a companion's only as its idle one, all the wiki keeps of one.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from functools import partial
from pathlib import Path
from typing import TypedDict

from pydantic import TypeAdapter

from idleonwikibot.core.store import generated_files
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.picture_index import PictureIndex, Rule
from idleonwikibot.core.wiki.wiki_file_list import WikiFiles, loose
from idleonwikibot.models.overrides.wiki.row_pictures import NewArt
from idleonwikibot.models.plumbing.assets.asset import Asset
from idleonwikibot.models.plumbing.assets.asset_kind import NamedBy

#: The list of a build's arrivals, beside its export.
ARRIVALS = Path("new") / "new.json"

#: The folder the export writes companions' animations to: the wiki holds only a companion's idle one.
COMPANIONS = "Companion"


class _Arrival(TypedDict):
    key: str
    id: str
    picture: str


class _Sheet(TypedDict):
    key: str


class _Arrivals(TypedDict):
    art: list[_Arrival]
    sheets: list[_Sheet]


_ARRIVALS: TypeAdapter[_Arrivals] = TypeAdapter(_Arrivals)


@dataclass(frozen=True)
class Judged:
    """One new picture: the wiki name it is sent under, or ``""`` and why it is not sent."""

    asset: str
    name: str
    why: str


@dataclass
class ArtPlan:
    """A build's new pictures the wiki lacks, judged, and what the hand-kept file claims wrongly."""

    judged: list[Judged] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)


def arrivals(label: str, exported_root: Path) -> list[str]:
    """The internal paths of the pictures a build added, as ``update`` listed them.

    Raises:
        FileNotFoundError: If the build has no ``new/new.json``.
    """
    return [one["id"] for one in _arrived(label, exported_root)["art"] if one["picture"]]


def animations(label: str, exported_root: Path, images: ImageIndex) -> list[tuple[str, Path]]:
    """The animations ``sprites`` cut from the sheets a build added, each with its sheet's internal
    path: a monster's every one (``<Name> Idle.gif``, as the wiki names them), a companion's idle one.

    Raises:
        FileNotFoundError: If the build has no ``new/new.json``.
    """
    listed = _arrived(label, exported_root)
    paths = {one["key"]: one["id"] for one in listed["art"]}
    found: list[tuple[str, Path]] = []
    for sheet in listed["sheets"]:
        source = paths.get(sheet["key"])
        if source is None or source not in images.written:
            continue
        drawn = images.root / images.written[source]
        cut = sorted(drawn.parent.glob(f"{drawn.stem} *.gif"))
        found += [(source, one) for one in cut if drawn.parent.name != COMPANIONS or one.stem.endswith(" Idle")]
    return found


def _arrived(label: str, exported_root: Path) -> _Arrivals:
    return _ARRIVALS.validate_json(generated_files.read_bytes(exported_root / label / ARRIVALS))


def asset_pattern(rule: Rule) -> re.Pattern[str] | None:
    """The asset names a rule's sprite pattern can give (``PachiShopICON{#i}``), or None."""
    if not rule.asset:
        return None
    pieces = re.split(r"\{[^}]*\}", rule.asset)
    return re.compile(r"\d+".join(re.escape(one) for one in pieces))


def _stem(path: str) -> str:
    return path.rsplit("/", 1)[-1].rsplit(".", 1)[0]


def _file(name: str) -> str:
    return f"{name[:1].upper()}{name[1:]}.png"


class _Judge:
    def __init__(self, assets: Mapping[str, Asset], game: Mapping[str, str], wiki: WikiFiles,
                 index: PictureIndex, rule_of: Mapping[str, Rule], kept: NewArt) -> None:
        self.assets, self.game, self.wiki, self.kept = assets, game, wiki, kept
        self.parts = [(re.compile(one.pattern), one.why) for one in kept.part]
        self.hand = [(re.compile(one.pattern), one.why) for one in kept.hand]
        self.rows: dict[str, tuple[str, str, Mapping[str, str]]] = {
            entry["sprite"]: (repository, key, entry)
            for repository, entries in index.rows.items() for key, entry in entries.items() if "sprite" in entry
        }
        self.ahead = [(repository, pattern) for repository, rule in rule_of.items()
                      if (pattern := asset_pattern(rule)) is not None]
        self.families: dict[str, list[Asset]] = defaultdict(list)
        for one in assets.values():
            if one.family:
                self.families[one.family].append(one)

    def judge(self, path: str) -> Judged:
        stem, asset = _stem(path), self.assets.get(path)
        for pattern, why in self.parts:
            if pattern.fullmatch(stem):
                return Judged(path, "", why)
        if stem in self.kept.names:
            return Judged(path, self.kept.names[stem], "named in row_pictures.toml")
        for pattern, why in self.hand:
            if pattern.fullmatch(stem):
                return Judged(path, "", f"no rule names it: {why}; its name goes in row_pictures.toml")
        if path in self.rows:
            repository, key, entry = self.rows[path]
            if "want" in entry:
                return Judged(path, entry["want"], f"{repository} {key}")
            return Judged(path, "", f"{repository} {key}: {entry.get('none', 'its rule names no file')}")
        for repository, pattern in self.ahead:
            if pattern.fullmatch(stem):
                return Judged(path, "", f"no {repository} row draws it yet; its rule names it when one does")
        return self._by_family(path, stem, asset)

    def _by_family(self, path: str, stem: str, asset: Asset | None) -> Judged:
        family = self.families.get(asset.family, []) if asset is not None and asset.family else []
        held = [(one, names) for one in family
                if one.path in self.game and (names := self.wiki.with_bytes(self.game[one.path]))]
        if asset is not None and held:
            if asset.display_name and _most(held, _named_by_display):
                return Judged(path, _file(asset.display_name), f"its family is named by display name ({held[0][1][0]})")
            for shift in (0, 1) if asset.family and asset.index is not None else ():
                if _most(held, partial(_named_with, shift=shift)):
                    name = _file(_numbered(asset, shift))
                    return Judged(path, name, f"its family is named by the game's file name, from {shift} "
                                              f"({held[0][0].name} is {held[0][1][0]})")
        if asset is not None and asset.named_by is NamedBy.Item and asset.display_name:
            return Judged(path, _file(asset.display_name), "an item, by its name")
        if not held:
            return Judged(path, "", "the wiki holds none of its family: no convention, not sent")
        example = f"{held[0][0].name} is {held[0][1][0]}"
        return Judged(path, "", f"no rule names it: the wiki names {len(held)} of its family otherwise ({example})")

    def problems(self) -> list[str]:
        names = {_stem(one) for one in self.assets}
        found = [f"row_pictures.toml: the part `{pattern.pattern}` matches no asset of the build"
                 for pattern, _why in self.parts + self.hand if not any(pattern.fullmatch(one) for one in names)]
        found += [f"row_pictures.toml: names {one}, which the build does not hold"
                  for one in self.kept.names if one not in names]
        return found


def _most(held: list[tuple[Asset, tuple[str, ...]]], follows: Callable[[Asset, tuple[str, ...]], bool]) -> bool:
    """Whether most of a family's files on the wiki follow one naming: a few renamed to tell
    two things apart (``Ghost (Event) Card``) do not break it."""
    return sum(1 for one, names in held if follows(one, names)) * 2 > len(held)


def _numbered(asset: Asset, shift: int) -> str:
    """The game's file name with its number moved by ``shift``: the wiki numbers most families
    from 1 where the game counts from 0 (``Ribbon20`` is ``Ribbon21.png``)."""
    if asset.family is None or asset.index is None:
        return asset.name
    return f"{asset.family}{asset.index + shift}"


def _named_by_display(one: Asset, names: tuple[str, ...]) -> bool:
    return one.display_name is not None and _matches(names, one.display_name)


def _named_with(one: Asset, names: tuple[str, ...], shift: int) -> bool:
    return _matches(names, _numbered(one, shift))


def _matches(names: tuple[str, ...], wanted: str) -> bool:
    return any(loose(one.rsplit(".", 1)[0]) == loose(wanted) for one in names)


def judge(new: list[str], assets: Mapping[str, Asset], game: Mapping[str, str], wiki: WikiFiles,
          index: PictureIndex, rule_of: Mapping[str, Rule], kept: NewArt) -> ArtPlan:
    """Each new picture whose bytes no wiki file holds, judged in the module's order.

    Args:
        new: The pictures the build added, by internal path (:func:`arrivals`).
        assets: The build's ``AssetRepo`` rows, by internal path.
        game: Each internal path the images export wrote, to its picture's SHA-1.
    """
    judging = _Judge(assets, game, wiki, index, rule_of, kept)
    lacking = [one for one in new if one in game and not wiki.with_bytes(game[one])]
    return ArtPlan([judging.judge(one) for one in lacking], judging.problems())
