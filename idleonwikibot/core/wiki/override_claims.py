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
from idleonwikibot.models._core.currency import CountedName
from idleonwikibot.models._core.override_row import Evidence
from idleonwikibot.models._core.plain_values import Shipped, TextRows
from idleonwikibot.models.overrides.names.arcade_currencies import ArcadeCurrenciesFile
from idleonwikibot.models.overrides.sprites.sprite_groups import SpriteGroupsFile
from idleonwikibot.models.overrides.tables.drop_inserts import DropInsertsFile
from idleonwikibot.models.overrides.tables.enemy_pages import EnemyPagesFile
from idleonwikibot.models.overrides.tables.enemy_tables import EnemyTablesFile
from idleonwikibot.models.overrides.tables.flurbo_keychains import FlurboKeychainsFile
from idleonwikibot.models.overrides.tables.gem_shop import GemShopFile
from idleonwikibot.models.overrides.tables.pack_mule_hard_items import (
    PackMuleHardItemsFile,
)
from idleonwikibot.models.overrides.tables.skill_drops import SkillDropsFile
from idleonwikibot.models.overrides.wiki.arcade_rotations import ArcadeRotationsFile
from idleonwikibot.models.overrides.wiki.talent_names import TalentNamesFile
from idleonwikibot.overrides.constants import Check
from idleonwikibot.paths import ARCHIVE_ROOT
from idleonwikibot.repos._core.declared_sections import groups_of, rows_of
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import section_index_names, wiki_names
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_2.arcade.arcade_levels import (
    ArcadeLevelCounterRepo,
)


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
    for insert in override_file(DropInsertsFile).insert:
        if items.get(insert.item) is None:
            out.append(f"drop_inserts: {insert.item} (into {insert.table or insert.monster}) is not an item of the build")
    counters = {one.counter for one in source.repo(ArcadeLevelCounterRepo).as_list}
    for counted in override_file(ArcadeCurrenciesFile).currency:
        if counted.counter in counters and counted.currency.item is not None and items.get(counted.currency.item) is None:
            out.append(f"arcade_currencies: counter {counted.counter} names {counted.currency.item}, not an item of the build")
    for hard in override_file(PackMuleHardItemsFile).item:
        if items.get(hard.item) is None:
            out.append(f"pack_mule_hard_items: {hard.item} ({hard.name}) is not an item of the build")
    for dice in override_file(FlurboKeychainsFile).dice:
        if items.get(dice.item) is None:
            out.append(f"flurbo_keychains: {dice.item} is not an item of the build")
    for world, crystal in override_file(EnemyTablesFile).crystals.items():
        if monsters.get(crystal) is None:
            out.append(f"enemy_tables: {world}'s crystal {crystal} is not a monster of the build")
    pages = override_file(EnemyPagesFile)
    named = [("enemy_pages", one.monster) for one in pages.page] + [("enemy_pages", one.monster) for one in pages.place]
    named += [("sprite_groups", key) for one in override_file(SpriteGroupsFile).group for key in one.monsters]
    out += [f"{stem}: {key} is not a monster of the build" for stem, key in named if monsters.get(key) is None]
    kinds = {str(one.afk_type) for one in monsters.as_list}
    for skill in override_file(SkillDropsFile).skill:
        if skill.afk_type not in kinds:
            out.append(f"skill_drops: no monster of the build has afk type {skill.afk_type}")
    spelled = {capwords(str(one.name).replace("_", " ")) for one in source.repo(TalentRepo).as_list}
    for talent in override_file(TalentNamesFile).talent:
        if talent.ours not in spelled:
            out.append(f"talent_names: no talent of the build is spelled {talent.ours} by the bot")
    if version.has_section("MTXinfo"):
        groups = groups_of(version, TextRows, "MTXinfo")
        shop = override_file(GemShopFile).section
        if len(shop) != len(groups):
            out.append(f"gem_shop: {len(shop)} groups named; MTXinfo has {len(groups)}")
        for section, held in zip(shop, groups, strict=False):
            if len(section.names) != len(held.rows):
                out.append(f"gem_shop: group {section.group} names {len(section.names)} lists; MTXinfo has {len(held.rows)}")
    return out


def _evidenced() -> list[tuple[str, Evidence]]:
    """Each override row that carries :class:`Evidence`, with its file's stem."""
    file = override_file(ArcadeCurrenciesFile)
    return [(file.stem, one.evidence) for one in file.currency if isinstance(one, CountedName)]


def evidence_claims(version: Version) -> list[str]:
    """Each override row whose evidence item no longer says its text in the field it names."""
    items = Source.for_version(version).repo(ItemRepo)
    out: list[str] = []
    for name, evidence in _evidenced():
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
    for rotation in override_file(ArcadeRotationsFile).build:
        if rotation.build != version.version:
            continue
        shown = Source.for_version(version).repo(ServerVarRepo).get("ArcadeRotation")
        held = str(shown.value).lstrip("_") if shown else ""
        if not held.isdigit() or rotation.first_rotation > int(held):
            out.append(f"arcade_rotations: {rotation.build} was captured at rotation {held or 'unknown'}, "
                       f"before its first rotation {rotation.first_rotation}")
    return out


def rename_claims(version: Version) -> list[str]:
    """Each ``[wiki_names]`` rename the build no longer needs: its name is held by nothing else.

    An item is renamed only to part it from another of its name, whatever the new title. Any other
    kind may be renamed to spell its name out (``D. Coral``), so there only a title that
    parenthesises the game's name claims that the name is shared.
    """
    names = Source.for_version(version).repo(DisplayNameRepo)
    said = {key: str(row.display_name) for key, row in names.items()}
    held = Counter(said.values())
    return [f"item_tables wiki_names: {key} is titled {title!r} for {said[key]!r}, which nothing else is called"
            for key, title in wiki_names().items()
            if key in said and held[said[key]] < 2
            and (key.startswith(f"{NameSource.ITEM.value}:") or title.startswith(f"{said[key]} ("))]


def claims(version: Version) -> list[str]:
    """Every claim a build contradicts, each with where it is recorded."""
    return (index_claims(version) + sentinel_claims(version) + table_claims(version) + evidence_claims(version)
            + rotation_claims(version) + rename_claims(version))
