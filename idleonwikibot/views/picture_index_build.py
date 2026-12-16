"""Building a build's picture index (``wiki-pictures``): each repository's rows matched to the wiki's files.

The rules, the wiki's files and the index as the readers load it are :mod:`idleonwikibot.views.picture_index`'s;
what a row's picture is, in order, is written there.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.overrides import wiki_names
from idleonwikibot.repos._core.row_paths import blanks, cased, filled
from idleonwikibot.views.picture_index import (
    EXTENSIONS,
    INDEX,
    NAME_FIELDS,
    SPRITES,
    Rule,
    WikiFiles,
    forget_loaded,
    row_name,
    rules,
)


@dataclass
class Built:
    """The index of one build: each repository's rows, and what the build contradicted."""

    rows: dict[str, dict[str, dict[str, str]]]
    problems: list[str]
    #: The files the wiki held when the index was built, for a name a page shows.
    files: frozenset[str] = frozenset()

    def payload(self, label: str, stamp: Mapping[str, str] | None = None) -> dict[str, object]:
        """The index as written; ``stamp`` joins ``_generated``: what else it was built from."""
        return {"_generated": {"from": label, **(stamp or {})}, "rows": self.rows, "problems": self.problems,
                "files": sorted(self.files)}


def _own_name(row: Mapping[str, Json], key: str, game: Mapping[str, str], sprites: frozenset[str],
              wiki: WikiFiles, told: str = "") -> dict[str, str]:
    """A rule-less row's picture: the file its name gives, unless that file holds another sprite.

    A row the game names nowhere is named by the wiki's name for it (``told``, ``bonus_systems.toml``
    ``[names]``).

    The row's own sprite is the game's ``assets/data/<key>.png``. A name match whose bytes are
    another game sprite's (``Witch Hat.png`` for the second Witch Hat) is refused: the row takes
    the wiki file holding its own sprite, or records that its name is taken.
    """
    sprite = f"{SPRITES}{key}.png"
    own = game.get(sprite, "")
    for value in [filled(f"{{{one}}}", row, 0).strip() for one in NAME_FIELDS] + [told]:
        if not value:
            continue
        for name in (value,) if cased(value) == value else (value, cased(value)):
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


def _entry(rule: Rule, key: str, row: Mapping[str, Json], place: int, game: Mapping[str, str], wiki: WikiFiles,
           problems: list[str], where: str, titles: Mapping[str, str]) -> dict[str, str]:
    if "|" in rule.rows.get(key, ""):
        return {"owner": rule.rows[key]}
    if rule.item:
        name = filled(rule.item, row, place).strip()
        name = titles.get(f"{rule.renamed}:{key}", name) if rule.renamed else name
        return {"item": cased(name) if rule.case == "title" else name} if name else {}
    if rule.none:
        return {"none": rule.none}
    if rule.owner:
        repository, _, key = rule.owner.partition("|")
        at = filled(key, row, place)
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
    if rule.picture and not wanted:
        empty = sorted({one for pattern in rule.picture.split("|") for one in blanks(pattern, row)})
        return {"none": f"its picture is named by {', '.join(empty)}, which the row leaves blank",
                **({"sprite": sprite} if sprite else {})}
    return {key: value for key, value in (("want", wanted[0] if wanted else ""), ("sprite", sprite)) if value}


def _owner_key(rows: Mapping[str, Mapping[str, Json]], at: str) -> str:
    """The key of the owner row ``at`` names: the key itself, or ``field=value`` for the row whose field holds the
    value (a row keyed apart from the field the rule fills, as Kaipu's schematics by their place). A row no owner
    row matches has no picture, with that reason: the owner's list never places it."""
    field, equals, value = at.partition("=")
    if not equals:
        return at
    return next((key for key, row in rows.items() if str(row.get(field)) == value), at)


def build(rows: Mapping[str, Mapping[str, Mapping[str, Json]]], game: Mapping[str, str], wiki: WikiFiles,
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
                  else _own_name(row, key, game, sprites, wiki, row_name(repository, place)))
            for place, (key, row) in enumerate(held.items())
        }
    for repository, entries in out.items():
        for key, entry in entries.items():
            if "owner" not in entry:
                continue
            of, _, at = entry["owner"].partition("|")
            at = _owner_key(rows.get(of, {}), at)
            owned = out.get(of, {}).get(at)
            if owned is None and "=" in at:
                # A row named by a field no owner row holds: one the owner's list never places.
                entries[key] = {"none": f"no {of} row has {at}"}
            elif owned is None:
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


def write(built: Built, label: str, exported_root: Path = EXPORTED_ROOT, stamp: Mapping[str, str] | None = None) -> Path:
    """Write a build's index beside its export, ``stamp`` saying what else it was built from."""
    path = exported_root / label / INDEX
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(built.payload(label, stamp), ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    forget_loaded()
    return path
