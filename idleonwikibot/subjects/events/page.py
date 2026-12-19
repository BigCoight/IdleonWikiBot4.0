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
  Balls), items, cooking ribbons, and Daily Gifts boxes;
- ``shop``: the lineup in the game's order, four to a page, at this build's
  prices;
- ``boxes``: each box's loot for an ordinary box (:mod:`.boxes`);
- ``uses``: what an item's own use rolls (the Skeleton Key).

A tier's payout the code computes is not drawn, and is listed under
``notDrawn`` so it is visible rather than lost.

Each edition's prizes, shop, item uses and boxes are declared tables, chosen
by ``edition=``; a box's call draws what it states and each of its tables.
"""

from __future__ import annotations

from collections import Counter
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.subject import Group, Highlight, Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.subjects._core.editions import MinigameTier, payload
from idleonwikibot.subjects.events.box_text import (
    box_item,
    box_lines,
    box_shape,
    counts,
    formula,
    ordinal,
)

#: The wiki's colours for the six prize tiers, best first.
TIER_COLOURS = (
    "rgba(27, 255, 252, 0.5)", "rgba(222, 76, 220, 0.5)", "rgba(255, 74, 70, 0.5)",
    "rgba(242, 156, 29, 0.5)", "rgba(160, 224, 38, 0.5)", "rgba(238, 189, 189, 0.5)",
)

#: The rows written between shop pages: what buying out a page unlocks. The
#: page names are the wiki's.
SHOP_DIVIDERS = {
    2: "Obtaining all bonuses from regular shop unlocks Blackmarket",
    3: "Obtaining all bonuses from Blackmarket unlocks Forbidden Aisle",
}

#: How an amount is drawn: varies (the code computes it), a range, or one figure.
AMOUNT = col.choose(by=Field("amount_kind"), kinds={
    "varies": col.plain(field="quantity", empty="Varies"),
    "range": col.amount(field="low", after="&ndash;", then=[col.amount(field="high")]),
    "one": col.amount(field="quantity"),
})


#: A Daily Gifts box a tier gives, by box type: the screen's name for the prize, with the
#: picture the calendar draws for the type (``DG_GiftSmall<type>``). A type not here fails.
GIFT_BOXES = {0: "{{Icons|Daily Gift|link=Daily Gifts|text=Daily Gift}}"}


class Events(Subject):
    """An event edition's prizes, shop, item uses and boxes (edition=, as the data names it).

    Built on request: each edition is read from its own archived build, which a
    checkout holds only once extracted."""

    place = Place("Events")

    on_request = True

    # The minigame's prize tiers, best first, each in its tier's colour.
    prizes = Table(
        "prize_rows", key="tier", caption="{prize_caption}", filters=("edition",), notes=False,
        highlight=Highlight("tier", {at: f" style='background-color: {colour}'"
                                     for at, colour in enumerate(TIER_COLOURS, start=1)}),
        columns=[
            col.list_of("Prize", "prizes", col.choose(by=Field("kind"), kinds={
                "ribbon": col.plain(field="label"),
                "amount": col.amount(field="quantity", after="x ", then=[col.plain(field="label")]),
            }), id="prize", sep=", "),
            col.chance("Chance", "chance"),
        ],
    )
    # The shop lineup in the game's order, four upgrades to a page; buying out a
    # page unlocks the next, as the row between them says.
    shop = Table(
        "shop_rows", key="name", caption="Shop", filters=("edition",), notes=False,
        group=Group("page", title="{divider}", style="text-align: center"),
        columns=[
            col.picture("Upgrade", file="{name}.png", size=40, name="name", id="name"),
            col.number("{{Icons|Event Point|18}} Price", "price", commas=True),
            col.text("Description", "description"),
        ],
    )
    # What an item's own use hands out (item=, its name or id).
    uses = Table(
        "use_rows", key="number", caption="Outcomes", filters=("edition", "item_id"), notes=False,
        columns=[
            col.plain("Outcome", "what", id="item"),
            col.chance("Chance", "chance"),
            col.choose("Amount", by=Field("times_kind"), id="amount", kinds={
                "none": col.plain(),
                "exact": col.number(field="times", commas=True, after=" &times; "),
                "range": col.amount(field="times_low", after="&ndash;", then=[
                    col.amount(field="times_high", after=" &times; ")]),
            }, then=[AMOUNT]),
        ],
    )
    # One box (box=, its name or id): what it states, then its tables, each
    # where it has rows: the rare prize's chance by box opened, its drops, the
    # monsters it spawns and how many.
    box = Table(
        "line_rows", key="line", form="text", filters=("edition", "box_id"), notes=False, skip_empty=True,
        after_tables=("rare", "drops", "spawns", "counts"),
        columns=[col.plain(None, "text")],
    )
    rare = Table(
        "rare_rows", key="opened", caption="Rare Drop Chance by Box Opened", filters=("edition", "box_id"),
        notes=False, skip_empty=True,
        columns=[
            col.plain("Opened", "opened"),
            col.choose("Chance on that one", by=Field("chance_kind"), id="chance", kinds={
                "certain": col.plain(field="certain"), "chance": col.chance(field="chance")}),
        ],
    )
    # A family (one of several cards) is one row per member, each its share.
    drops = Table(
        "drop_rows", key="name", caption="Box Drops", filters=("edition", "box_id"), notes=False, skip_empty=True,
        columns=[
            col.item("Item", "name", id="item", then=[col.template(None, "Tooltip", "{note}", "*", field="note")]),
            col.chance("Chance", "chance"),
            col.choose("Amount", by=Field("amount_kind"), id="amount", kinds={
                **AMOUNT.settings["kinds"],
                "bands": col.list_of(None, "bands", col.plain(field="counts", after=": ", then=[AMOUNT]), sep="<br>"),
            }),
        ],
    )
    spawns = Table(
        "spawn_rows", key="name", caption="Spawned Monsters", filters=("edition", "box_id"), notes=False,
        skip_empty=True, footer="{spawn_line}", footer_form="lines", around_sep="\n\n",
        columns=[col.template("Spawns", "Enemy", "{name}", id="monster"), col.chance("Chance", "chance")],
    )
    counts = Table(
        "count_rows", key="count", caption="Monsters Spawned", filters=("edition", "box_id"), notes=False,
        skip_empty=True,
        columns=[col.number("Monsters", "count", commas=True), col.chance("Chance", "chance")],
    )

    def events_payload(self) -> dict[str, Any]:
        """The editions, each read from its own build (see the module)."""
        if not hasattr(self, "_events"):
            self._events = payload(self.source)
        return self._events

    def _boxes(self) -> list[tuple[dict[str, Any], dict[str, Any]]]:
        return [(edition, box) for edition in self.events_payload()["editions"] for box in edition["boxes"]]

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``box=`` and ``item=`` (a name or an id) are the box's and item's id;
        ``part=`` draws one of a box's tables: drops, spawns or number."""
        named = dict(one.split("=", 1) for one in args.strip("|").split("|") if "=" in one)
        editions = {one["key"]: one for one in self.events_payload()["editions"]}
        edition = editions.get(named.get("edition", "").strip())
        if function == "box" and edition is not None:
            wanted = named.pop("box", "").strip()
            box = next(one for one in edition["boxes"] if wanted in ("", one["box"], one["boxId"]))
            part = named.pop("part", "").strip()
            table = {"spawns": "spawns", "number": "counts"}.get(part, "box")
            if part == "drops":
                named["also"] = "rare,drops"
            ordered = {"edition": named.pop("edition"), "box_id": box["boxId"]} | named
            return table, "".join(f"|{key}={value}" for key, value in ordered.items())
        if function == "uses" and edition is not None:
            wanted = named.pop("item", "").strip()
            use = next(one for one in edition["uses"] if wanted in ("", one["item"], one["itemId"]))
            ordered = {"edition": named.pop("edition"), "item_id": use["itemId"]} | named
            return function, "".join(f"|{key}={value}" for key, value in ordered.items())
        return function, args

    def _currency(self, slot: str, plural: bool) -> str:
        shown = next(one for one in self.events_payload()["currencies"] if str(one["slot"]) == str(slot))
        if shown.get("item"):
            return box_item(shown["item"]) + ("s" if plural else "")
        return f"{{{{Icons|{shown['icon']}|link={shown.get('link') or ''}|text={shown['name']}}}}}"

    def prize_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition in self.events_payload()["editions"]:
            minigame = edition.get("minigame")
            if not minigame:
                continue
            tiers: list[MinigameTier] = minigame["tiers"]
            for tier in tiers:
                # Ribbons, then account prizes, Daily Gifts boxes and items.
                prizes = [
                    *({"kind": "ribbon", "quantity": None,
                       "label": f"1x {{{{Icons|Ribbon Rank {rank}|text=Ribbon Rank {rank}}}}}"}
                      for rank in tier["ribbons"]),
                    *({"kind": "amount", "quantity": one["quantity"], "label": self._currency(one["slot"], True)}
                      for one in tier["currencies"]),
                    *({"kind": "amount", "quantity": count, "label": GIFT_BOXES[box]}
                      for box, count in sorted(Counter(tier["gifts"]).items())),
                    *({"kind": "amount", "quantity": one["quantity"], "label": box_item(one["name"])}
                      for one in tier["items"]),
                ]
                out.append({"edition": edition["key"], "tier": tier["tier"], "prizes": prizes,
                            "chance": tier["chance"], "prize_caption": minigame.get("name") or "Prizes"})
        return out

    def shop_rows(self) -> list[dict[str, Any]]:
        return [
            {"edition": edition["key"], "page": one["page"], "name": one["name"], "price": one["price"],
             "description": one["description"],
             "divider": f"'''{SHOP_DIVIDERS[one['page']]}'''" if one["page"] in SHOP_DIVIDERS else None}
            for edition in self.events_payload()["editions"] for one in edition.get("shop", [])
        ]

    def use_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition in self.events_payload()["editions"]:
            for use in edition["uses"]:
                for at, row in enumerate(use["rows"], start=1):
                    what = self._currency(row["slot"], False) if row.get("slot") else box_item(row["name"])
                    if row.get("times") is not None:
                        times = "exact"
                    elif row.get("timesLow") is not None:
                        times = "range"
                    else:
                        times = "none"
                    out.append({"edition": edition["key"], "item_id": use["itemId"], "number": at, "what": what,
                                "chance": row["chance"], "times_kind": times, "times": row.get("times"),
                                "times_low": row.get("timesLow"), "times_high": row.get("timesHigh")}
                               | box_shape(row))
        return out

    def line_rows(self) -> list[dict[str, Any]]:
        return [{"edition": edition["key"], "box_id": box["boxId"], "line": at, "text": text}
                for edition, box in self._boxes() for at, text in enumerate(box_lines(box), start=1)]

    def rare_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition, box in self._boxes():
            rare = box.get("rare") or {}
            certain_from = rare.get("certainFrom")
            for one in rare.get("at", []):
                out.append({"edition": edition["key"], "box_id": box["boxId"],
                            "opened": ordinal(one["count"]) + (" on" if certain_from and one["count"] == certain_from
                                                              else ""),
                            "chance_kind": "certain" if one["chance"] >= 1 else "chance",
                            "certain": "Certain", "chance": one["chance"]})
        return out

    def drop_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition, box in self._boxes():
            for row in box["rows"]:
                share = row["chance"] / len(row["items"]) if row.get("chance") is not None else None
                shape = box_shape(row)
                if row.get("byCount"):
                    shape = {"amount_kind": "bands", "quantity": None, "low": None, "high": None}
                bands = [{"counts": counts(band)} | box_shape(band) for band in row.get("byCount", [])]
                for item in row["items"]:
                    out.append({"edition": edition["key"], "box_id": box["boxId"], "name": item["name"],
                                "note": item.get("note"), "chance": share, "bands": bands} | shape)
        return out

    def spawn_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition, box in self._boxes():
            spawned = box.get("spawned") or {}
            line = (f"The monster has {formula(spawned['hp'])} HP and gives {formula(spawned['exp'])} EXP, the "
                    "level being the opening character's.") if spawned.get("hp") else None
            out += [{"edition": edition["key"], "box_id": box["boxId"], "name": one["name"], "chance": one["chance"],
                     "spawn_line": line} for one in box.get("spawns", [])]
        return out

    def count_rows(self) -> list[dict[str, Any]]:
        return [{"edition": edition["key"], "box_id": box["boxId"], "count": one["count"], "chance": one["chance"]}
                for edition, box in self._boxes() for one in box.get("spawnCounts", [])]

    def module_keys(self) -> dict[str, Any]:
        """The editions as read from their builds, and what was not drawn."""
        return self.events_payload()


