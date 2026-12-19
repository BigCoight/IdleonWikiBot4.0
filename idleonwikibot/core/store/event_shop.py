"""The event shop edition each capture sells, kept in the capture's own folder.

The event shop sells a dozen of its upgrades at a time, chosen by a list in the
code (``_customblocks.event_screen``'s ``lineup``, or what ``event_shop_rotation`` returns), at the prices that build's
``NinjaInfo[39]`` charges. **A build knows only its own edition**: the next
event replaces the list and may reprice what it keeps. So the history of what
the shop has sold is kept here, **one record per capture**, written once:

- ``archive capture`` writes the record for a build it files, from the build's
  sections;
- :func:`fill` writes it for a capture filed before this record existed, from
  the capture's archived bundle. A capture that already has one is left alone:
  a record is never re-derived.

A record names the edition by what the build says: the server key the event
runs under (``EventActive``), the game's own name for it where the build has
one (``Event_Game_Name``, from 1.09a), and the epochs its status test compares
the clock with. A build with no lineup has no record.

The history across builds is read by
:class:`~repos.misc.event_shop_history_repo.EventShopHistoryRepo`.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.early_output import normalise
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.sections import Extractor
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.facts._core.registry import fact_named
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.events.event_shop_rotation import (
    EVENT_SHOP_ROTATION,
    ROTATION,
    rotated_lineup,
)
from idleonwikibot.facts.events.event_state import EVENT_NAMES, EVENT_STATUS

#: The record's file in a capture's folder.
FILE = "event_shop.json"

#: The section holding the upgrades, and the entry of it that does, two values
#: to an upgrade: ``name_@_description``, then the price.
UPGRADES_SECTION, UPGRADES, WIDTH = "NinjaInfo", 39, 2
SEPARATOR = "_@_"

#: The facts the record is made from, by the names the facts pass files them under.
FACTS = "_customblocks"


def lineup_of(customblocks: dict[str, Json]) -> list[int] | None:
    """The shop's lineup in a build's facts: the screen's own list, or what ``EventShop_Rotation``
    returns where the screen pushes that; None where the build has neither.

    Raises:
        FactNotFound: If the rotation's record does not fit its fact's model.
        RuleRefused: If the rotation reads a term a run without the build cannot answer.
    """
    screen = customblocks.get(EVENT_SCREEN.name)
    if not isinstance(screen, dict):
        return None
    listed = screen.get("lineup")
    if isinstance(listed, list):
        return [int(one) for one in listed if isinstance(one, (int, float, str))]
    rotation = customblocks.get(EVENT_SHOP_ROTATION.name)
    if screen.get("lineup_from") != ROTATION or rotation is None:
        return None
    return rotated_lineup(EVENT_SHOP_ROTATION.validate(rotation).rule(ROTATION))


def edition(customblocks: dict[str, Any], ninja_info: list[Any]) -> dict[str, Any] | None:
    """The record for one build, from its facts and its ``NinjaInfo``; None if it sells nothing.

    Each lineup entry carries the upgrade's name and price in this build, so a
    later rename or reprice leaves this build's record as it was.
    """
    lineup = lineup_of(customblocks)
    if not lineup:
        return None
    status = customblocks.get(EVENT_STATUS.name) or {}
    names = (customblocks.get(EVENT_NAMES.name) or {}).get("names") or {}
    flat = ninja_info[UPGRADES] if len(ninja_info) > UPGRADES else []
    sold = []
    for index in lineup:
        text = str(flat[WIDTH * index]) if WIDTH * index < len(flat) else None
        price = flat[WIDTH * index + 1] if WIDTH * index + 1 < len(flat) else None
        sold.append({
            "index": index,
            "name": text.partition(SEPARATOR)[0] if text is not None else None,
            "price": int(float(price)) if price is not None else None,
        })
    keys = status.get("server_keys") or []
    return {
        "event": keys[0] if len(keys) == 1 else None,
        "name": names.get("Event_Game_Name"),
        "epochs": [one["epoch"] for one in status.get("epochs") or []],
        "lineup": sold,
    }


def edition_of_sections(directory: Path) -> dict[str, Any] | None:
    """The record for a build extracted into ``directory``, or None."""
    facts, ninja = directory / f"{FACTS}.json", directory / f"{UPGRADES_SECTION}.json"
    if not facts.is_file() or not ninja.is_file():
        return None
    return edition(
        json.loads(facts.read_text(encoding="utf-8")),
        json.loads(ninja.read_text(encoding="utf-8")),
    )


def edition_of_bundle(data: bytes) -> dict[str, Any] | None:
    """The record for a build, read from its ``N.js``; None if it sells nothing.

    Reads the three event facts and evaluates the one section, rather than
    extracting the build whole.
    """
    tree = parse(data)
    code = normalise(data)
    records, _refused = read_facts(
        tree if code is data else parse(code), code,
        tuple(fact_named(one.name) for one in (EVENT_SCREEN, EVENT_SHOP_ROTATION, EVENT_STATUS, EVENT_NAMES)),
    )
    extractor = Extractor(tree)
    ninja: Any = next(
        (
            extractor.evaluate(one)
            for one in extractor.candidates()
            if extractor.section_name(one) == UPGRADES_SECTION
        ),
        [],
    )
    return edition(dict(records), ninja)


def write_edition(folder: Path, record: dict[str, Any] | None) -> bool:
    """Write ``record`` into a capture's folder, unless it holds one already.

    Returns:
        True if this call wrote it.
    """
    path = folder / FILE
    if record is None or path.is_file():
        return False
    path.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return True


def read_edition(folder: Path) -> dict[str, Any] | None:
    """The record in a capture's folder, or None."""
    path = folder / FILE
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


@dataclass(frozen=True, slots=True)
class Filled:
    """What :func:`fill` did for one capture."""

    label: str
    #: ``written``, ``kept`` (it had a record), ``none`` (the build sells
    #: nothing), ``no bundle``, or ``failed:`` and why.
    outcome: str


def fill(archive: Archive) -> list[Filled]:
    """Write the record for every capture that has none, from its archived bundle.

    Returns:
        One line per capture, oldest build first.
    """
    done: list[Filled] = []
    for entry in archive.in_build_order():
        folder = archive.root / entry.directory
        if (folder / FILE).is_file():
            done.append(Filled(entry.label, "kept"))
            continue
        if not archive.has_bundle(entry.sha256):
            done.append(Filled(entry.label, "no bundle"))
            continue
        try:
            record = edition_of_bundle(archive.read_bundle(entry.sha256))
        except (ExtractionError, ValueError, TypeError, KeyError, IndexError) as error:
            done.append(Filled(entry.label, f"failed: {type(error).__name__}: {error}"))
            continue
        done.append(Filled(entry.label, "written" if write_edition(folder, record) else "none"))
    return done


@dataclass(frozen=True, slots=True)
class Unfiled:
    """An event server key no edition files: its tables stay empty until one does."""

    key: str
    #: The first build whose event shop runs under it.
    first: str
    #: The game's own name for the event, where the build has one.
    name: str | None
    #: The lines of that build's patch notes that name an event.
    notes: tuple[str, ...] = ()

    def render(self) -> str:
        named = f", the game calls it {self.name}" if self.name else ""
        said = f"  {self.key}: first sold in {self.first}{named}; no edition in event_editions.toml"
        return "\n".join([said, *(f"    patch notes: {line}" for line in self.notes)])


def unfiled(archive: Archive) -> list[Unfiled]:
    """Every event server key a capture's shop runs under that no edition files.

    Read from each capture's record, so a key is listed on the day its build is
    captured, before any page is built or sent.
    """
    from idleonwikibot.repos._core.overrides import load

    filed = {str(one.get("key")) for one in load("event_editions").get("edition", [])}
    found: dict[str, Unfiled] = {}
    for entry in archive.in_build_order():
        folder = archive.root / entry.directory
        record = read_edition(folder)
        key = (record or {}).get("event")
        if not key or key in filed or key in found:
            continue
        notes = folder / f"{entry.label}-patch-notes.md"
        lines = notes.read_text(encoding="utf-8").splitlines() if notes.is_file() else []
        found[key] = Unfiled(
            key, entry.label, record.get("name") if record else None,
            tuple(line.strip() for line in lines if "event" in line.lower()),
        )
    return list(found.values())
