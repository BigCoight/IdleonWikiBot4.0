"""Claims the bot holds about the game, checked against a build on every update.

A repository reads a ragged section's entry by name (``section_index``); the entry's
``first`` in ``overrides/names/section_indexes/`` says what its first element is.
A build that moves the entry contradicts it here, before a table publishes another
list's values.
"""

from __future__ import annotations

import importlib
from collections import Counter
from string import capwords
from typing import Any

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.tools.checks.constants_scan import declared
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.currency import CountedCurrency
from idleonwikibot.models._core.plain_values import Shipped, TextRows
from idleonwikibot.overrides.constants import Check
from idleonwikibot.paths import ARCHIVE_ROOT
from idleonwikibot.repos._core.declared_sections import groups_of, rows_of
from idleonwikibot.repos._core.overrides import load, section_index_names, wiki_names
from idleonwikibot.repos._core.overrides.rows import override_rows
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_rotations


def index_claims(version: Version) -> list[str]:
    """Each entry a repository reads by name that this build no longer holds as recorded.

    An entry named by a rule (``evidence = "rule"``) is claimed only on a build whose code
    names that rule: an older build that predates the rule predates its entry too.
    """
    out: list[str] = []
    code = _code(version)
    for one in section_index_names():
        if one.first is None or not version.has_section(one.section):
            continue
        if one.evidence == "rule" and one.name.encode() not in code:
            continue
        section = rows_of(version, Shipped, one.section)
        where = f"{one.section}[{one.index}] ({one.name})"
        if len(section) <= one.index:
            out.append(f"{where}: the section has {len(section)} entries")
            continue
        entry = section[one.index].values
        held = entry[0] if isinstance(entry, list) and entry else None
        if held != one.first:
            out.append(f"{where}: starts with {held!r}, recorded as {one.first!r}")
    return out


def _code(version: Version) -> bytes:
    """The game code ``version`` was extracted from, out of the archive.

    Raises:
        KeyError: When the build's manifest names no bundle.
    """
    return Archive(ARCHIVE_ROOT).read_bundle(str(version.manifest()["sha256"]))


def _load(path: str) -> Any:
    module, _, name = path.partition(":")
    return getattr(importlib.import_module(module), name)


def sentinel_claims(version: Version) -> list[str]:
    """Each repository field that holds a value at or beyond a typed threshold that is not one of
    the sentinels recorded for it (a ``game_claim`` checked by ``Check.SENTINEL``).

    The threshold is the constant itself: a "no limit" max level is any value from it up, and the
    claim is that the build writes only the recorded sentinels there. A real value that crosses
    the threshold in a later build is reported instead of being drawn as "no limit".
    """
    out: list[str] = []
    source = Source.for_version(version)
    for key, entry in declared().items():
        if entry.check != Check.SENTINEL.name:
            continue
        threshold = float(_load(key))
        allowed = {float(one) for one in entry.sentinels}
        repo: Any = _load(entry.repo)
        for row in source.repo(repo).as_list:
            value = getattr(row, entry.field, None)
            if value is None:
                continue
            if float(value) >= threshold and float(value) not in allowed:
                out.append(f"{key}: {entry.repo}.{entry.field} holds {value}, "
                           f"not one of the recorded sentinels {sorted(allowed)}")
                break
    return out


def table_claims(version: Version) -> list[str]:
    """Hand tables that name things of the build, with each name that the build no longer holds."""
    source = Source.for_version(version)
    out: list[str] = []
    items, monsters = source.repo(ItemRepo), source.repo(MonsterRepo)
    for one in load("drop_inserts").get("insert", []):
        if items.get(str(one["item"])) is None:
            out.append(f"drop_inserts: {one['item']} (into {one['table']}) is not an item of the build")
    for one in load("flurbo_keychains").get("dice", []):
        if items.get(str(one["item"])) is None:
            out.append(f"flurbo_keychains: {one['item']} is not an item of the build")
    for world, crystal in load("enemy_tables").get("crystals", {}).items():
        if monsters.get(str(crystal)) is None:
            out.append(f"enemy_tables: {world}'s crystal {crystal} is not a monster of the build")
    named = [("enemy_pages", str(one["monster"])) for part in ("page", "place") for one in load("enemy_pages").get(part, [])]
    named += [("sprite_groups", str(key)) for one in load("sprite_groups").get("group", []) for key in one["monsters"]]
    out += [f"{stem}: {key} is not a monster of the build" for stem, key in named if monsters.get(key) is None]
    kinds = {str(one.afk_type) for one in monsters.as_list}
    for one in load("skill_drops").get("skill", []):
        if str(one["afk_type"]) not in kinds:
            out.append(f"skill_drops: no monster of the build has afk type {one['afk_type']}")
    spelled = {capwords(str(one.name).replace("_", " ")) for one in source.repo(TalentRepo).as_list}
    for one in load("talent_names").get("talent", []):
        if str(one["ours"]) not in spelled:
            out.append(f"talent_names: no talent of the build is spelled {one['ours']} by the bot")
    if version.has_section("MTXinfo"):
        groups = groups_of(version, TextRows, "MTXinfo")
        shop = load("gem_shop").get("section", [])
        if len(shop) != len(groups):
            out.append(f"gem_shop: {len(shop)} groups named; MTXinfo has {len(groups)}")
        for named, held in zip(shop, groups, strict=False):
            if len(named["names"]) != len(held.rows):
                out.append(f"gem_shop: group {named['group']} names {len(named['names'])} lists; MTXinfo has {len(held.rows)}")
    return out


#: Override files whose rows carry :class:`Evidence`: the file, its table and its rows' shape.
EVIDENCED: tuple[tuple[str, str, Any], ...] = (("arcade_currencies", "currency", CountedCurrency),)


def evidence_claims(version: Version) -> list[str]:
    """Each override row whose evidence item no longer says its text in the field it names."""
    items = Source.for_version(version).repo(ItemRepo)
    out: list[str] = []
    for name, table, shape in EVIDENCED:
        for row in override_rows(name, table, shape):
            evidence = getattr(row, "evidence", None)
            if evidence is None:
                continue
            said: Any = items.get(evidence.item)
            for part in evidence.field.split("."):
                said = getattr(said, part, None)
            if said is None or evidence.text not in str(said):
                out.append(f"{name}: {evidence.item}.{evidence.field} no longer says {evidence.text!r}")
    return out


def rotation_claims(version: Version) -> list[str]:
    """``arcade_rotations``' entry for this build where the rotation the build was captured at is
    before the first rotation the entry says it shows (the server's ``ArcadeRotation``)."""
    out: list[str] = []
    for rotation in arcade_rotations():
        if rotation.build != version.version:
            continue
        shown = Source.for_version(version).repo(ServerVarRepo).get("ArcadeRotation")
        held = str(shown.value).lstrip("_") if shown else ""
        if not held.isdigit() or rotation.first_rotation > int(held):
            out.append(f"arcade_rotations: {rotation.build} was captured at rotation {held or 'unknown'}, "
                       f"before its first rotation {rotation.first_rotation}")
    return out


def rename_claims(version: Version) -> list[str]:
    """Each ``[wiki_names]`` rename that parenthesises a name the build no longer gives two things."""
    names = Source.for_version(version).repo(DisplayNameRepo)
    said = {key: str(row.display_name) for key, row in names.items()}
    held = Counter(said.values())
    return [f"item_tables wiki_names: {key} is titled {title!r} for {said[key]!r}, which nothing else is called"
            for key, title in wiki_names().items()
            if key in said and title.startswith(f"{said[key]} (") and held[said[key]] < 2]


def claims(version: Version) -> list[str]:
    """Every claim a build contradicts, each with where it is recorded."""
    return (index_claims(version) + sentinel_claims(version) + table_claims(version) + evidence_claims(version)
            + rotation_claims(version) + rename_claims(version))
