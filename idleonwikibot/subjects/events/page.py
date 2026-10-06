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
``notDrawn`` so it is visible rather than lost.

Each edition's prizes, shop, item uses and boxes are declared tables, chosen
by ``edition=``; a box's call draws what it states and each of its tables.
"""

from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Group, Highlight, Subject, Table
from idleonwikibot.repos.misc.event_minigame_prize_facts import EventMinigamePrizeFacts
from idleonwikibot.repos.misc.event_shop_lineup_repo import EventShopLineupRepo
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo
from idleonwikibot.repos.misc.running_event_facts import RunningEventFacts
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.events.boxes import box_table
from idleonwikibot.subjects.events.uses import use_table
from idleonwikibot.subjects.shared import chance_text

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


def _payload(source: Source) -> dict[str, Any]:
    """Every edition, from its own build; names from ``source``."""
    shown = currencies()
    not_drawn: list[str] = []
    rows: list[dict[str, Any]] = []
    for entry in editions():
        edition = Source.for_version(Version(entry["build"], source.version.sections_root))
        rows.append(_edition(entry, edition, source, shown, not_drawn))
    return {
        "builds": {row["key"]: row["build"] for row in rows},
        "notDrawn": not_drawn,
        "currencies": [{"slot": slot, **fields} for slot, fields in shown.items()],
        "editions": rows,
    }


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


def _item(name: str) -> str:
    return "{{ItemDisplay|" + name + "}}"


def _figure(value: float) -> str:
    """A number as Lua writes it."""
    return f"{value:.14g}"


def _amount_text(value: float) -> str:
    """An amount in running text, as {{Numdisplay}} draws it."""
    return "{{Numdisplay|" + f"{value:.10f}".rstrip("0").rstrip(".") + "}}"


def exact(value: float) -> str:
    """An exact figure in full, with separators: a price the reader pays."""
    return f"{int(value):,}" if float(value).is_integer() else f"{value:,}"


def ordinal(number: int) -> str:
    """``1st``, ``2nd``, ``11th``, ``23rd``."""
    if 11 <= number % 100 <= 13:
        return f"{number}th"
    return f"{number}" + {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")


def _listed(items: list[str], conjunction: str) -> str:
    """``a``, ``a or b``, ``a, b or c``."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + f" {conjunction} " + items[-1]


def _shape(entry: dict[str, Any]) -> dict[str, Any]:
    """An amount's fields for ``AMOUNT``."""
    if entry.get("computed"):
        return {"amount_kind": "varies", "quantity": None, "low": None, "high": None}
    if entry.get("low") is not None:
        return {"amount_kind": "range", "quantity": None, "low": entry["low"], "high": entry["high"]}
    return {"amount_kind": "one", "quantity": entry.get("quantity"), "low": None, "high": None}


def _shape_text(entry: dict[str, Any]) -> str:
    if entry.get("computed"):
        return "Varies"
    if entry.get("low") is not None:
        return f"{_amount_text(entry['low'])}&ndash;{_amount_text(entry['high'])}"
    return _amount_text(entry["quantity"])


def counts(band: dict[str, Any]) -> str:
    """A band of box counts: "Boxes 1st&ndash;150th", "After the 400th"."""
    parts = []
    for span in band["counts"]:
        if span.get("after") is not None:
            parts.append(f"after the {ordinal(span['after'])}")
        elif span.get("to") is None:
            parts.append(f"{ordinal(span['from'])} on")
        elif span["to"] == span["from"]:
            parts.append(ordinal(span["from"]))
        else:
            parts.append(f"{ordinal(span['from'])}&ndash;{ordinal(span['to'])}")
    text = ", ".join(parts)
    return text[:1].upper() + text[1:]


def _formula(stat: dict[str, Any]) -> str:
    """``floor(add + mul x level^power)`` as a page writes it, the level being the character's."""
    text = f"level<sup>{_figure(stat['power'])}</sup>"
    if stat.get("mul") and stat["mul"] != 1:
        text = f"{_figure(stat['mul'])} &times; {text}"
    if stat.get("add") and stat["add"] != 0:
        text = f"{_amount_text(stat['add'])} + {text}"
    return f"&lfloor;{text}&rfloor;"


def box_lines(box: dict[str, Any]) -> list[str]:
    """What a box states beside its tables: each milestone prize, where it cannot
    be opened, a once-per-account prize, an override roll, and a replacing prize."""
    out = []
    for milestone in box["milestones"]:
        given = ", ".join(_item(one["name"]) for one in milestone["items"])
        at = (ordinal(milestone["from"]) if milestone["to"] == milestone["from"] else
              ordinal(milestone["from"]) + ("" if milestone["once"] else f"&ndash;{ordinal(milestone['to'])}"))
        out.append(f"The {at} {_item(box['box'])} opened gives {given} in place of the roll"
                   + (", once." if milestone["once"] else "."))
    if box.get("notOpened"):
        out.append(f"Can't be opened {_listed(box['notOpened'], 'or')}.")
    for once in box.get("oncePerAccount", []):
        items = [_item(one["name"]) for one in once["items"]]
        out.append(f"The first {_item(box['box'])} opened" + (" while the event runs" if box.get("onceWhileEvent") else "")
                   + f" gives {_shape_text(once)} of " + ("one of " + ", ".join(items) if len(items) > 1 else items[0])
                   + " instead, once per account.")
    if box.get("override"):
        override = box["override"]
        out.append(f"1 in {exact(override['oneIn'])} opened becomes a {_item(override['name'])} instead.")
    rare = box.get("rare")
    if rare:
        out.append(f"{_item(rare['name'])} replaces the roll on every {ordinal(rare['every'])} {_item(box['box'])} "
                   f"opened while fewer than {exact(rare['below'])} have been, and on 1 in {exact(rare['oneIn'])} of "
                   f"the others, with the chance below. Winning it adds {exact(rare['adds'])} to the count, after "
                   f"which it comes with a chance of {chance_text(rare['afterWon'])} per box.")
    return out


class Events(Subject):
    """An event edition's prizes, shop, item uses and boxes (edition=, as the data names it).

    Built on request: each edition is read from its own archived build, which a
    checkout holds only once extracted."""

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
            self._events = _payload(self.source)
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
            return _item(shown["item"]) + ("s" if plural else "")
        return f"{{{{Icons|{shown['icon']}|link={shown.get('link') or ''}|text={shown['name']}}}}}"

    def prize_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition in self.events_payload()["editions"]:
            minigame = edition.get("minigame")
            if not minigame:
                continue
            for tier in minigame["tiers"]:
                prizes = [{"kind": "ribbon", "quantity": None,
                           "label": f"1x {{{{Icons|Ribbon Rank {rank}|text=Ribbon Rank {rank}}}}}"}
                          for rank in tier["ribbons"]]
                prizes += [{"kind": "amount", "quantity": one["quantity"], "label": self._currency(one["slot"], True)}
                           for one in tier["currencies"]]
                prizes += [{"kind": "amount", "quantity": one["quantity"], "label": _item(one["name"])}
                           for one in tier["items"]]
                out.append({"edition": edition["key"], "tier": tier["tier"], "prizes": prizes,
                            "chance": tier["chance"], "prize_caption": minigame.get("name") or "Prizes"})
        return out

    def shop_rows(self) -> list[dict[str, Any]]:
        return [
            {"edition": edition["key"], "page": one["page"], "name": one["name"], "price": one["price"],
             "description": one["description"],
             "divider": f"\'\'\'{SHOP_DIVIDERS[one['page']]}\'\'\'" if one["page"] in SHOP_DIVIDERS else None}
            for edition in self.events_payload()["editions"] for one in edition.get("shop", [])
        ]

    def use_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition in self.events_payload()["editions"]:
            for use in edition["uses"]:
                for at, row in enumerate(use["rows"], start=1):
                    what = self._currency(row["slot"], False) if row.get("slot") else _item(row["name"])
                    if row.get("times") is not None:
                        times = "exact"
                    elif row.get("timesLow") is not None:
                        times = "range"
                    else:
                        times = "none"
                    out.append({"edition": edition["key"], "item_id": use["itemId"], "number": at, "what": what,
                                "chance": row["chance"], "times_kind": times, "times": row.get("times"),
                                "times_low": row.get("timesLow"), "times_high": row.get("timesHigh")}
                               | _shape(row))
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
                shape = _shape(row)
                if row.get("byCount"):
                    shape = {"amount_kind": "bands", "quantity": None, "low": None, "high": None}
                bands = [{"counts": counts(band)} | _shape(band) for band in row.get("byCount", [])]
                for item in row["items"]:
                    out.append({"edition": edition["key"], "box_id": box["boxId"], "name": item["name"],
                                "note": item.get("note"), "chance": share, "bands": bands} | shape)
        return out

    def spawn_rows(self) -> list[dict[str, Any]]:
        out = []
        for edition, box in self._boxes():
            spawned = box.get("spawned") or {}
            line = (f"The monster has {_formula(spawned['hp'])} HP and gives {_formula(spawned['exp'])} EXP, the "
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
