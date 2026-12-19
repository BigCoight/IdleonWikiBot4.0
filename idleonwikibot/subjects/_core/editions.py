"""The event editions: each one's shop, minigame and dates, refused by name where the game does not say."""

from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Any, TypedDict

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import whole_or_float
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos.events.event_minigame_prize_facts import EventMinigamePrizeFacts
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.events.event_shop_lineup_repo import EventShopLineupRepo
from idleonwikibot.repos.events.running_event_facts import RunningEventFacts
from idleonwikibot.subjects._core.boxes import box_table
from idleonwikibot.subjects._core.uses import use_table
from idleonwikibot.subjects.npcs.quest import quest_rows

#: Upgrades to a page of the event shop: a page opens once the one before it is
#: bought out.
SHOP_PAGE = pending(4)


class SlotAmount(TypedDict):
    """An account prize: the account slot a tier raises, and by how much."""

    slot: str
    quantity: int | float


class ItemAmount(TypedDict):
    """An item a tier gives: its id, its name in the page's build, and how many."""

    id: str
    name: str
    quantity: int | float


class MinigameTier(TypedDict):
    """One tier of an edition's live minigame, as the page draws it."""

    tier: int
    chance: float
    shown: str | None
    ribbons: list[int]
    #: Daily Gifts boxes given, one box type an entry.
    gifts: list[int]
    currencies: list[SlotAmount]
    items: list[ItemAmount]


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
    return {
        str(entry["slot"]): {key: entry[key] for key in ("name", "icon", "item", "link") if key in entry}
        for entry in load("event_editions").get("currency", [])
    }


def payload(source: Source) -> dict[str, Any]:
    """Every edition, from its own build; names from ``source``."""
    shown = currencies()
    not_drawn: list[str] = []
    rows: list[dict[str, Any]] = []
    for entry in editions():
        edition = Source.for_version(source.version.sibling(entry["build"]))
        rows.append(_edition(entry, edition, source, shown, not_drawn))
    return {
        "builds": {row["key"]: row["build"] for row in rows},
        "notDrawn": not_drawn,
        "currencies": [{"slot": slot, **fields} for slot, fields in shown.items()],
        "editions": rows,
    }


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
    if entry["minigame"]:
        row["minigame"] = _minigame(key, edition, names, shown, not_drawn)
    if entry["shop"]:
        row["shop"] = _shop(key, edition)
    row["boxes"] = [box_table(edition, names, box, "idle" in entry) for box in entry["boxes"]]
    row["quests"] = [one for npc in entry.get("quests", []) for one in quest_rows(edition, only=npc)]
    row["uses"] = [use_table(edition, names, item, shown) for item in entry["uses"]]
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
    out: list[MinigameTier] = []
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
                "gifts": [gift.box_type for gift in one.gifts],
                "currencies": [
                    {"slot": slot, "quantity": whole_or_float(one.account_slots[slot])}
                    for slot in shown
                    if slot in one.account_slots
                ],
                "items": [
                    {"id": item.item, "name": names.item_name(item.item), "quantity": whole_or_float(item.quantity)}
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
