"""``Module:EventShop/data.json``: every upgrade the event shop sells, and every edition that sold it.

`EventShopUpgradeRepo` holds this build's upgrades (name, description, price);
`EventShopHistoryRepo` every edition of the shop that sold each, from the
archived builds, **named as the wiki names it** (``Summer Break 2025``, from
`overrides/wiki/event_editions.toml`). Each upgrade lists its editions oldest
first, one per edition, with the price and the name it was sold at there; a
page draws the Source column and the earlier prices from them. The server key
and the build label are the game's internal names and are not published.

Refused: a sale whose edition the table names no edition for, which would
leave a Source cell short.

The keys the unconverted ``Module:EventShop`` reads (upgrades) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.event_shop_history_repo import EventShopHistoryRepo
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo


class ShopRefused(ValueError):
    """A sale this cannot name without showing an internal name."""


def _editions(index: int, sold: Any) -> list[dict[str, Any]]:
    """Each edition that sold the upgrade, oldest first, once per price and name.

    The history holds one entry per archived build whose lineup changed, so an
    edition can appear more than once; it is listed again only where it sold
    the upgrade at another price or under another name.

    Raises:
        ShopRefused: A sale with no edition name.
    """
    out: list[dict[str, Any]] = []
    for one in sold.editions if sold else []:
        if not one.edition:
            raise ShopRefused(f"upgrade {index}: a sale in an edition the table does not name")
        event, _, year = str(one.edition).rpartition(" ")
        entry = {
            "edition": str(one.edition),
            "event": event,
            "year": int(year),
            "name": str(one.name) if one.name else None,
            "price": one.price,
        }
        if entry not in out:
            out.append(entry)
    return out


def _upgrades(source: Source) -> list[dict[str, Any]]:
    history = {one.index: one for one in source.repo(EventShopHistoryRepo).as_list}
    return [
        {
            "index": one.index,
            "name": str(one.name),
            "description": str(one.description),
            "price": one.price,
            "editions": _editions(one.index, history.get(one.index)),
        }
        for one in source.repo(EventShopUpgradeRepo).as_list
    ]


def _listed(items: list[str]) -> str:
    """``a``, ``a and b``, ``a, b and c``."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _earlier(upgrade: dict[str, Any]) -> list[dict[str, Any]]:
    """The editions that sold the upgrade at another price, by price."""
    by_price: dict[Any, list[str]] = {}
    for one in upgrade["editions"]:
        if one["price"] is not None and one["price"] != upgrade["price"]:
            editions = by_price.setdefault(one["price"], [])
            if not editions or editions[-1] != one["edition"]:
                editions.append(one["edition"])
    return [{"price": price, "editions": _listed(editions)} for price, editions in by_price.items()]


def _sources(upgrade: dict[str, Any]) -> list[dict[str, Any]]:
    """Every edition that sold the upgrade, oldest first; one sold under another name says so."""
    out: list[dict[str, Any]] = []
    for one in upgrade["editions"]:
        entry = {"edition": one["edition"], "page": f"Events/{one['event']}/{one['year']}",
                 "as_name": one["name"] if one["name"] and one["name"] != upgrade["name"] else None}
        if entry not in out:
            out.append(entry)
    return out


class EventShop(Subject):
    """Every event shop upgrade, in the game's order."""

    # A note's image= names an upgrade's picture, its also= a line under the text.
    shop = Table(
        "upgrade_rows", key="name", caption="Event Shop",
        columns=[
            col.picture("Upgrade", file="{name}.png", id="upgrade", size=40, name="name", noted=Noted("image")),
            # The price, with the earlier prices on hover.
            col.amount("{{Icons|Event Point|18}} Price", "price", then=[
                col.list_of(None, "past", col.amount(field="price", after=" in ", then=[col.plain(field="editions")]),
                            sep="; ", before=" {{Tooltip|Sold for ", after="|*}}")]),
            col.text("Description", "description", then=[
                col.plain(noted=Noted("also"), before="<br>''", after="''")]),
            col.list_of("Source", "sources", col.link(field="edition", to=Field("page"), then=[
                col.plain(field="as_name", before=" (as ", after=")")]), id="source", sep=", "),
        ],
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        return [one | {"past": _earlier(one), "sources": _sources(one)} for one in _upgrades(self.source)]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:EventShop`` reads until its table is drawn from ``_tables``."""
        return {"upgrades": _upgrades(self.source)}
