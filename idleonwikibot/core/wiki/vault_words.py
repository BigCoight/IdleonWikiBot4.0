"""The Upgrade Vault's page words: an upgrade's lines and extra levels, and what raises its max level.

A source raising a max level is written as the page's ``raised_by`` entries and the ``max_levels`` sources,
each named by the bonus flow where the flow names it (`VaultBooster`).
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.account.upgrade_vault.vault_listing import (
    VaultListing,
    VaultRaise,
)

#: Mining Payday's running total, the bonus times the power of ten of ores mined, as the table says it.
PAYDAY_TOTAL = ("(Total:+^%)", "(+^% per POW 10 ores mined)")

#: The bundle's, Glimbo's and the Event Shop's pages.
GEM_SHOP, SWAP_MEET, EVENT_SHOP = "Gem Shop", "Glimbo's Swap Meet", "Event Shop"

#: A booster's fields the max-level sources publish, where it has them.
SOURCE_FIELDS = ("name", "system", "page", "text", "picture")


@dataclass(frozen=True, slots=True)
class VaultBooster:
    """A term of ``VaultUpgMaxLV`` as the bonus flow publishes it (``entry``): whether it is the Event Shop item
    of ``VaultUpgMaxLV_most`` (``most_item``), and whether it is a Research grid square read by its level."""

    entry: dict[str, Json]
    most_item: bool
    grid: bool


def vault_text(description: object) -> str:
    """An upgrade's first line, with Mining Payday's running total as the table says it."""
    return spaced(description).replace(*PAYDAY_TOTAL)


def second_line(line: object) -> str | None:
    """The second line without the player's running totals (Total Bonus: +$%, ~x, Current Target: &), which
    only a save can fill; None where nothing else is left."""
    text = re.sub(r"\s*[Tt]otal[^$~]*[$~].*$", "", spaced(line) if line is not None else "", flags=re.S)
    kept = "" if re.search(r"[$~&]", text) else text
    return kept if re.search(r"[A-Za-z0-9]", kept) else None


def shown_name(name: object) -> str:
    """An upgrade's name without the ``$`` the screen draws the player's count in (- 1M ores mined)."""
    return spaced(name).replace("$", "").strip()


def vault_extras(extra_levels: Sequence[Sequence[float]] | None, every_levels: Sequence[float] | None) -> str | None:
    """The bonus past the plain amount per level: more per level past some levels, and a multiplier every so many
    levels."""
    parts = [f"+{figure(more)} more per level past level {figure(past)}" for more, past in extra_levels or []]
    if every_levels:
        every, divisor = every_levels
        parts.append(f"times (1 + {figure(1 / divisor)} for every {figure(every)} levels)")
    return ", ".join(parts) or None


def spaced_hints(hints: Sequence[object] | None) -> list[str] | None:
    """The lines the screen writes under an upgrade when tapped, or None."""
    return [spaced(hint) for hint in hints] if hints else None


def vault_name(upgrade: VaultUpgrade | None) -> str | None:
    """The vault upgrade a trade raises, by name; None past the vault's upgrades."""
    return spaced(upgrade.name) if upgrade is not None else None


def bundle_name(raised: VaultRaise) -> str:
    """The bundle that raises vault max levels, by the companion it gives, else the game's bundle key."""
    return f"{raised.bundle_companion} bundle" if raised.bundle_companion else raised.bundle


def raised_by(one: VaultListing, raised: VaultRaise | None, boosters: Sequence[VaultBooster]) -> list[dict[str, Json]] | None:
    """What can raise one upgrade's max level past its own, each with the levels it adds: Glimbo's trades (and
    what boosts a boosted one), the bundle, the Event Shop item of ``VaultUpgMaxLV_most``. None where nothing
    does."""
    if raised is None:
        return None
    out: list[dict[str, Json]] = []
    if one.traded:
        more: list[Json] = [{"name": each.entry["name"], "page": each.entry.get("page")} for each in boosters
                            if not each.most_item]
        out.append({"name": "Glimbo's trades", "page": SWAP_MEET, "adds": 1, "per": "trade",
                    "with": more if one.boosted else None})
    if one.bundled:
        out.append({"name": bundle_name(raised), "page": GEM_SHOP, "adds": raised.bundle_adds})
    if one.listed:
        item = next((each.entry for each in boosters if each.most_item), None)
        out.append({"name": item["name"] if item else f"Event Shop {raised.most_shop}",
                    "page": item.get("page") if item else EVENT_SHOP, "adds": raised.most_adds})
    return out or None


def raise_sources(raised: VaultRaise, boosters: Sequence[VaultBooster]) -> list[dict[str, Json]]:
    """Every source raising a vault max level, as the max-level block lists it: the bundle, Glimbo's trades, and
    each booster; the Event Shop item of ``VaultUpgMaxLV_most`` a fixed amount, the others one more a boosted
    trade (per square level, for a grid square read by its level)."""
    sources: list[dict[str, Json]] = [
        {"name": bundle_name(raised), "system": GEM_SHOP, "page": GEM_SHOP, "fixed": raised.bundle_adds,
         "most": raised.bundle_adds},
        {"name": "Glimbo's trades", "system": "Upgrade Vault", "page": "Upgrade Vault", "perLevel": 1, "per": "trade",
         "most": None},
    ]
    for each in boosters:
        shown = {key: each.entry[key] for key in SOURCE_FIELDS if each.entry.get(key)}
        if each.most_item:
            sources.append(shown | {"fixed": raised.most_adds, "most": raised.most_adds})
            continue
        per = "boosted trade per square level" if each.grid else "boosted trade"
        sources.append(shown | {"perLevel": 1, "per": per, "most": None})
    return sources


def raise_block(raised: VaultRaise, boosters: Sequence[VaultBooster]) -> dict[str, Json]:
    """The max-level block's ``vault`` entry: its sources and the upgrades none reaches."""
    return {"base": None, "adds": None, "most": None, "sources": list[Json](raise_sources(raised, boosters)),
            "exemptNames": [spaced(name) for name in raised.unreached]}
