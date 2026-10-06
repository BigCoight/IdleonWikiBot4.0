"""``Module:Events/data.json``: every event edition the game's builds hold, each from its own build.

**An edition is read from the build that ran it, never from the current one.**
The game keeps one site per kind of event data -- a box's open branch, the
minigame's prize chain, the shop lineup -- and the next edition rewrites it in
place, so the current build holds the current edition and another edition's
prices and odds are that build's. `overrides/wiki/event_editions.toml` names
each edition's build; this opens each build and reads its repositories.

Names are printed as the build the page is generated from calls them (the
wiki's item pages are titled by the current names); every number and chance is
the edition's own build's.

Each edition holds, as its entry asks:

- ``minigame``: the live minigame's tiers, best first, each with the chance the
  screen shows and what it pays: account prizes by slot (Event Points, Cosmic
  Balls), items, and cooking ribbons;
- ``shop``: the lineup in the game's order, four to a page, at this build's
  prices;
- ``boxes``: each box's loot for an ordinary box (:mod:`.boxes`);
- ``uses``: what an item's own use rolls (the Skeleton Key).

A tier's payout the code computes is not drawn, and is listed under
``_generated.notDrawn`` so it is visible rather than lost.
"""

from __future__ import annotations

import json
from datetime import UTC, datetime
from decimal import Decimal
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.events.boxes import box_table
from idleonwikibot.core.wiki.subjects.events.uses import use_table
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.event_minigame_prize_facts import EventMinigamePrizeFacts
from idleonwikibot.repos.misc.event_shop_lineup_repo import EventShopLineupRepo
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo
from idleonwikibot.repos.misc.running_event_facts import RunningEventFacts
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.version import Version

#: Upgrades to a page of the event shop: a page opens once the one before it is
#: bought out.
SHOP_PAGE = 4


class EditionRefused(ValueError):
    """An edition entry or build this cannot read without guessing."""


def editions() -> list[dict[str, Any]]:
    """The edition entries, each checked for the fields it needs.

    Raises:
        EditionRefused: An entry without its evidence, or two with one name.
    """
    entries = list(load("event_editions").get("edition", []))
    seen: set[str] = set()
    for entry in entries:
        key = f"{entry['event']} {entry['year']}"
        if not str(entry.get("why", "")).strip():
            raise EditionRefused(f"{key}: no evidence for its build")
        if key in seen:
            raise EditionRefused(f"{key}: listed twice")
        seen.add(key)
    return entries


def currencies() -> dict[str, dict[str, Any]]:
    """What a page shows for each account slot a tier raises, by slot."""
    out: dict[str, dict[str, Any]] = {}
    for entry in load("event_editions").get("currency", []):
        out[str(entry["slot"])] = {
            key: entry[key] for key in ("name", "icon", "item", "link") if key in entry
        }
    return out


def events_data(source: Source, version: str) -> DataPage:
    """Every edition, from its own build; names from ``source``."""
    shown = currencies()
    not_drawn: list[str] = []
    rows: list[dict[str, Any]] = []
    for entry in editions():
        edition = Source.for_version(Version(entry["build"], source.version.sections_root))
        rows.append(_edition(entry, edition, source, shown, not_drawn))
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": {row["key"]: row["build"] for row in rows},
            "names": version,
            "notice": NOTICE,
            "editions": len(rows),
            "notDrawn": not_drawn,
        },
        "currencies": [{"slot": slot, **fields} for slot, fields in shown.items()],
        "editions": rows,
    }
    return DataPage(
        title="Module:Events/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Events-data.json",
    )


def _edition(
    entry: dict[str, Any],
    edition: Source,
    names: Source,
    shown: dict[str, dict[str, Any]],
    not_drawn: list[str],
) -> dict[str, Any]:
    key = f"{entry['event']} {entry['year']}"
    row: dict[str, Any] = {
        "key": key,
        "event": entry["event"],
        "year": entry["year"],
        "build": entry["build"],
        "ends": _ends(edition),
    }
    if entry.get("minigame"):
        row["minigame"] = _minigame(key, edition, names, shown, not_drawn)
    if entry.get("shop"):
        row["shop"] = _shop(key, edition)
    row["boxes"] = [box_table(edition, names, box) for box in entry.get("boxes", [])]
    row["uses"] = [use_table(edition, names, item, shown) for item in entry.get("uses", [])]
    return row


def _ends(edition: Source) -> str | None:
    """The latest epoch the build's event status tests, as UTC."""
    running = edition.repo(RunningEventFacts).as_list
    epochs = [one.epoch for event in running for one in event.epochs]
    if not epochs:
        return None
    return datetime.fromtimestamp(max(epochs) / 1000, tz=UTC).strftime("%Y-%m-%d %H:%M UTC")


def _minigame(
    key: str,
    edition: Source,
    names: Source,
    shown: dict[str, dict[str, Any]],
    not_drawn: list[str],
) -> dict[str, Any]:
    """The live minigame's tiers, best first.

    Raises:
        EditionRefused: No live chain, a tier without odds, or a tier raising a
            slot no ``[[currency]]`` names.
    """
    tiers = sorted(
        (one for one in edition.repo(EventMinigamePrizeFacts).as_list if one.live),
        key=lambda one: one.tier,
    )
    if not tiers or any(one.chance_shown is None and one.chance is None for one in tiers):
        raise EditionRefused(f"{key}: no live minigame with its odds in {edition.version.version}")
    out: list[dict[str, Any]] = []
    for one in tiers:
        unknown = sorted(set(one.account_slots) - set(shown))
        if unknown:
            raise EditionRefused(f"{key} tier {one.tier}: account slots {unknown} have no currency")
        not_drawn.extend(f"{key} tier {one.tier}: {text}" for text in one.computed)
        out.append(
            {
                "tier": one.tier + 1,
                "chance": _chance(one.chance_shown, one.chance),
                "shown": one.chance_shown,
                "ribbons": list(one.ribbons),
                "currencies": [
                    {"slot": slot, "quantity": _number(one.account_slots[slot])}
                    for slot in shown
                    if slot in one.account_slots
                ],
                "items": [
                    {"id": item.item, "name": names.item_name(item.item), "quantity": _number(item.quantity)}
                    for item in one.items
                ],
            }
        )
    named = [
        event.names.get("Event_Game_Name") for event in edition.repo(RunningEventFacts).as_list
    ]
    game = next((name for name in named if name), None)
    return {"name": game.replace("_", " ") if game else None, "tiers": out}


def _shop(key: str, edition: Source) -> list[dict[str, Any]]:
    """The lineup in the game's order, at this build's prices.

    Raises:
        EditionRefused: A lineup position naming no upgrade.
    """
    upgrades = {one.index: one for one in edition.repo(EventShopUpgradeRepo).as_list}
    out: list[dict[str, Any]] = []
    for slot in sorted(edition.repo(EventShopLineupRepo).as_list, key=lambda one: one.position):
        upgrade = upgrades.get(slot.upgrade_index)
        if upgrade is None:
            raise EditionRefused(f"{key}: lineup position {slot.position} names no upgrade")
        out.append(
            {
                "page": slot.position // SHOP_PAGE + 1,
                "index": upgrade.index,
                "name": str(upgrade.name),
                "description": str(upgrade.description),
                "price": int(upgrade.price),
            }
        )
    return out


def _chance(shown: str | None, chance: float | None) -> float:
    """The chance the screen shows, as a fraction; the computed one where it shows none.

    The wheel before the selector shows no odds, and its tiers carry the share of
    the turn their slices cover.
    """
    if shown is not None:
        return float(Decimal(shown.strip().rstrip("%")) / 100)
    if chance is None:
        raise EditionRefused("a tier with neither odds shown nor a chance")
    return float(chance)


def _number(value: object) -> int | float:
    number = float(value)  # type: ignore[arg-type]
    return int(number) if number.is_integer() else number
