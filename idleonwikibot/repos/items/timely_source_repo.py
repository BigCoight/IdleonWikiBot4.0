"""Every time-limited way to get an item, across every event edition and every
Limited Specials period."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, ClassVar

from idleonwikibot.core.store import generated_files, history
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.events.event_box_table import EventBoxTable
from idleonwikibot.models.items.timely_source import TimelySource
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.limited_specials_history_repo import (
    LimitedSpecialsHistoryRepo,
)
from idleonwikibot.repos.events.event_box_table_repo import EventBoxTableRepo
from idleonwikibot.repos.events.event_minigame_prize_facts import EventMinigamePrizeFacts
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

#: How a Limited Special that sells one of a family at random begins its name:
#: `RANDOM WING EQUIP` names one wing, and the purchase can give any.
RANDOM = "RANDOM "

#: One row's identity: its kind, its reference and the item.
type Key = tuple[SourceKind, str, str]


@dataclass
class _Found:
    """What one row has gathered so far."""

    when: list[str] = field(default_factory=list)
    chance: float | None = None
    quantity: float | None = None
    name: str = ""
    runtime: bool = False


class TimelySourceRepo(Repository[TimelySource]):
    """One row per item and time-limited source, keyed ``kind:reference:item``.

    **An event edition is read from the build that ran it**, as
    ``overrides/wiki/event_editions.toml`` names it, out of the committed history
    (``exported/history/event_prizes.json``, :mod:`core.store.history`): the
    boxes the edition lists and, where it ran one, its minigame's prizes. The
    current build's own boxes and minigame are added whether or not an edition
    lists them yet. The Limited Specials are every period
    `LimitedSpecialsHistoryRepo` holds.

    **A row is available where the current build still hands the item out that
    way**: the box still gives it, the minigame still pays it, the current
    lineup still sells it. An edition's history is the records before this
    build and this build's own, so an old build's rows stop at it.

    Only items are kept: a Limited Special that sells a service, not an item,
    has no row.
    """

    sections = ()
    place = Place("Items", plumbing=True)

    tables: EventBoxTableRepo
    prizes: EventMinigamePrizeFacts
    specials: LimitedSpecialsHistoryRepo
    details: ItemDetailRepo

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    def build(self) -> None:
        found: dict[Key, _Found] = {}
        current: set[Key] = set()
        records, recorded = self._records()
        for entry in load("event_editions").get("edition", []):
            name = f"{entry['event']} {entry['year']}"
            value = records.get(str(entry["build"]))
            if value is None:
                # An edition after this build is not yet; one the history does
                # not hold at all is a build named wrong.
                if str(entry["build"]) not in recorded:
                    self.version.problem(
                        f"timely sources: {name}'s build {entry['build']} is not in the history"
                    )
                continue
            boxes = {one.box: one for one in value[0]}
            for box in entry.get("boxes", []):
                table = boxes.get(str(box))
                if table is None or table.refused is not None:
                    continue
                for item, chance, quantity in _given(table):
                    _add(found, (SourceKind.EventBox, table.box, item), name, chance, quantity)
            if entry.get("minigame"):
                for item, chance, quantity in _paid(value[1]):
                    _add(found, (SourceKind.EventMinigame, "", item), name, chance, quantity)
        for table in self.tables.as_list:
            if table.refused is not None:
                continue
            for item, chance, quantity in _given(table):
                key = (SourceKind.EventBox, table.box, item)
                current.add(key)
                _add(found, key, None, chance, quantity)
        for item, chance, quantity in _paid(self._live()):
            key = (SourceKind.EventMinigame, "", item)
            current.add(key)
            _add(found, key, None, chance, quantity)
        periods = self.specials.as_list
        for period in periods:
            for offer in period.offers:
                key = (SourceKind.LimitedSpecial, "", offer.item)
                if period is periods[-1] and self.version.own_label() in period.builds:
                    current.add(key)
                # The shop writes 0 for one of a thing it does not stack.
                _add(
                    found,
                    key,
                    period.started or period.first,
                    None,
                    float(offer.quantity) or None,
                )
                found[key].name = str(offer.name)
                found[key].runtime = str(offer.name).upper().startswith(RANDOM)
        for (kind, reference, item), row in found.items():
            if self.details.get(item) is None:
                continue
            self.add(
                f"{kind}:{reference}:{item}",
                TimelySource(
                    item=item,
                    kind=kind,
                    reference=reference,
                    when=row.when,
                    chance=row.chance,
                    quantity=row.quantity,
                    name=row.name,
                    available=(kind, reference, item) in current,
                    runtime=row.runtime,
                ),
            )

    def _records(
        self,
    ) -> tuple[dict[str, tuple[list[EventBoxTable], list[dict[str, Any]]]], set[str]]:
        """Each build's boxes and live tiers, by label, in the history before this
        build and this build's own; and every label the history holds."""
        sha256 = str(self.version.manifest().get("sha256") or "")
        root = self.history_root or generated_files.place(history.folder(EXPORTED_ROOT))
        records = history.read(root / history.EVENT_PRIZES[0])
        out: dict[str, tuple[list[EventBoxTable], list[dict[str, Any]]]] = {}
        for one in records:
            if one["sha256"] == sha256:
                break
            value = one[history.EVENT_PRIZES[1]]
            out[str(one["build"])] = (
                [EventBoxTable.from_entry(box) for box in value.get("boxes", [])],
                list(value.get("minigame", [])),
            )
        out[self.version.own_label()] = (self.tables.as_list, self._live())
        return out, {str(one["build"]) for one in records} | {self.version.own_label()}

    def _live(self) -> list[dict[str, Any]]:
        """This build's live minigame tiers, as a history record holds them."""
        return [
            {
                "tier": one.tier,
                "chance": float(one.chance) if one.chance is not None else None,
                "items": [{"item": item.item, "quantity": float(item.quantity)} for item in one.items],
            }
            for one in sorted(self.prizes.as_list, key=lambda one: one.tier)
            if one.live
        ]


def _given(table: EventBoxTable) -> list[tuple[str, float | None, float | None]]:
    """``(item, chance, quantity)`` for everything a box gives, each item once.

    A row's chance is its draw range's, shared among a family's members; a
    milestone, a once-per-account bonus, an override and a replacing prize come
    at a count or a roll of their own and carry no chance.
    """
    out: dict[str, tuple[float | None, float | None]] = {}
    for row in table.rows:
        share = float(row.chance) / len(row.items) if row.chance is not None and row.items else None
        for item in row.items:
            out.setdefault(item, (share, _fixed(row.amount)))
    for items, amount in [
        *((one.items, one.amount) for one in table.milestones),
        *((one.items, one.amount) for one in table.once),
    ]:
        for item in items:
            out.setdefault(item, (None, _fixed(amount)))
    for item in [table.override.item] if table.override else []:
        out.setdefault(item, (None, None))
    for item in [table.rare.item] if table.rare else []:
        out.setdefault(item, (None, None))
    return [(item, chance, quantity) for item, (chance, quantity) in out.items()]


def _paid(tiers: list[dict[str, Any]]) -> list[tuple[str, float | None, float | None]]:
    """``(item, chance, quantity)`` for every item a minigame's tiers pay, each once."""
    out: dict[str, tuple[float | None, float | None]] = {}
    for tier in tiers:
        for one in tier.get("items", []):
            out.setdefault(str(one["item"]), (tier.get("chance"), float(one["quantity"])))
    return [(item, chance, quantity) for item, (chance, quantity) in out.items()]


def _fixed(amount: Any) -> float | None:
    """A box amount as one number, or None for a range."""
    if amount.quantity is not None:
        return float(amount.quantity)
    return None


def _add(
    found: dict[Key, _Found],
    key: Key,
    when: str | None,
    chance: float | None,
    quantity: float | None,
) -> None:
    """Gather one sighting: the edition or period it was in, and the latest figures."""
    row = found.setdefault(key, _Found())
    if when is not None and when not in row.when:
        row.when.append(when)
    row.chance, row.quantity = chance, quantity
