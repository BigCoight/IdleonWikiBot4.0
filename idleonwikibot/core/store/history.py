"""What each build held of the game's time-limited content, kept in git across every build.

Some of what the game sells lasts one build: the gem shop's Limited Specials, the
event shop's lineup. The next build writes over the same slots, so **a past
lineup is known only from a build that sold it**, and a history of them has to be
kept rather than re-derived from the newest build.

The history lives in ``exported/history/``, **one file per subject**, committed
beside ``exported/latest/``:

- ``limited_specials.json`` -- the Limited Specials panel's slots
  (:mod:`core.store.limited_specials`);
- ``event_shop.json`` -- the event shop's edition (:mod:`core.store.event_shop`);
- ``event_prizes.json`` -- each box's table and the live minigame's prizes
  (:mod:`core.store.event_prizes`);
- ``friend_bonuses.json`` -- the friend bonuses, their curve and which the code
  offers (the ``friend_bonuses`` fact);
- ``event_pets.json`` -- the event pet gambles (the ``event_pet_gambles`` fact);
- ``gift_codes.json`` -- the codes the Daily Gifts screen accepts (:mod:`core.store.gift_codes`).

Each file is ``{"builds": [...]}``, **one record per capture, oldest build
first**, every capture included: one that sold nothing records an empty value
rather than being left out, so the history says where a lineup stopped. A record
carries the capture's label, its bundle's `sha256`, the Steam manifest it came
from and when that was published (:mod:`core.store.published`), so the history
stands without either archive's register.

**A box in ``event_prizes.json`` that the record before it holds unchanged is
written** ``{"box": id, "same": true}``, and so is a minigame: a box changes a
few times a year and a build's boxes are some tens of kilobytes. :func:`read`
gives every record its whole value.

**A record is written once and never re-derived.** :func:`fill` adds the captures
a history lacks, reading each capture's archived bundle once for every subject,
and inserts each in build order; ``archive capture`` adds the build it files.
Both archives are read: `archive-old/` is never committed, so this folder is the
only copy of its history that git holds.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Iterable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.early_output import normalise
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.facts import FACTS_SECTION, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.sections import Extractor
from idleonwikibot.core.store import (
    event_prizes,
    event_shop,
    gift_codes,
    limited_specials,
)
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.published import published
from idleonwikibot.facts._core.registry import fact_named
from idleonwikibot.facts.account.friends.friend_bonuses import FRIEND_BONUSES
from idleonwikibot.facts.events.event_boxes import EVENT_BOXES
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.events.event_pet_gambles import EVENT_PET_GAMBLES
from idleonwikibot.facts.events.event_shop_rotation import EVENT_SHOP_ROTATION
from idleonwikibot.facts.events.event_state import EVENT_NAMES, EVENT_STATUS
from idleonwikibot.repos._core.read_inputs import note_file

#: The folder under ``exported/``.
FOLDER = "history"

#: Each subject: its file, and the key its value is filed under in a record.
LIMITED_SPECIALS = ("limited_specials.json", "lineup")
EVENT_SHOP = ("event_shop.json", "edition")
EVENT_PRIZES = ("event_prizes.json", "prizes")
FRIEND_BONUSES_FILE = ("friend_bonuses.json", "bonuses")
EVENT_PETS = ("event_pets.json", "gambles")
GIFT_CODES = ("gift_codes.json", "codes")
SUBJECTS = (LIMITED_SPECIALS, EVENT_SHOP, EVENT_PRIZES, FRIEND_BONUSES_FILE, EVENT_PETS, GIFT_CODES)

#: The facts read as a subject's value whole, by file: None where the build has
#: no record of it.
WHOLE_FACTS = {FRIEND_BONUSES_FILE[0]: FRIEND_BONUSES, EVENT_PETS[0]: EVENT_PET_GAMBLES}

#: The subjects whose boxes are written ``{"box": id, "same": true}`` where
#: the record before holds them unchanged, by file, with their value's key.
COMPACT = {EVENT_PRIZES[0]: EVENT_PRIZES[1]}

#: A part of a record that repeats the record before it.
SAME = "same"

#: The sections a record is read from, by subject.
_SECTIONS = (limited_specials.SECTION, event_shop.UPGRADES_SECTION, event_prizes.MONSTERS, gift_codes.SECTION)


def folder(exported_root: Path) -> Path:
    """Where the history files are, under an ``exported/`` tree."""
    return exported_root / FOLDER


def read(path: Path) -> list[dict[str, Any]]:
    """Every record in one history file, oldest build first, each with its value;
    empty if there is none."""
    note_file(path)
    if not path.is_file():
        return []
    records = list(json.loads(path.read_text(encoding="utf-8"))["builds"])
    key = COMPACT.get(path.name)
    if key is not None:
        before: dict[str, Any] = {}
        for one in records:
            one[key] = _expanded(before, one[key])
            before = one[key]
    return records


def write(path: Path, records: list[dict[str, Any]]) -> None:
    """Write ``records``, each with its value; a compact subject's repeats are marked."""
    key = COMPACT.get(path.name)
    if key is not None:
        records = [
            {**one, key: _compacted(records[at - 1][key] if at else {}, one[key])}
            for at, one in enumerate(records)
        ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"builds": records}, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _compacted(before: dict[str, Any], value: dict[str, Any]) -> dict[str, Any]:
    """``value`` with each box ``before`` holds unchanged, and an unchanged
    minigame, written as the same."""
    held = {one["box"]: one for one in before.get("boxes", [])}
    boxes = [
        {"box": one["box"], SAME: True} if held.get(one["box"]) == one else one
        for one in value.get("boxes", [])
    ]
    minigame: Any = value.get("minigame", [])
    if minigame and minigame == before.get("minigame"):
        minigame = {SAME: True}
    return {"boxes": boxes, "minigame": minigame}


def _expanded(before: dict[str, Any], value: dict[str, Any]) -> dict[str, Any]:
    """A compacted value whole again, ``before`` being the record before's."""
    held = {one["box"]: one for one in before.get("boxes", [])}
    boxes = [held[one["box"]] if one.get(SAME) else one for one in value.get("boxes", [])]
    minigame = value.get("minigame", [])
    if isinstance(minigame, dict) and minigame.get(SAME):
        minigame = before.get("minigame", [])
    return {"boxes": boxes, "minigame": minigame}


def named(entry: VersionEntry) -> bool:
    """Whether a capture has a version name, not only its hash.

    A record filed under a hash belongs to no build, and every history read by build
    skips it: an unnamed capture files nothing until it is named, when :func:`fill` files it.
    """
    return bool(entry.label) and entry.label not in (entry.sha256, entry.sha256[:12])


def record(entry: VersionEntry, key: str, value: Any) -> dict[str, Any]:
    """One capture's record: who it is, when it was published, and its value.

    Raises:
        ValueError: If the capture is not :func:`named`.
    """
    if not named(entry):
        raise ValueError(f"capture {entry.sha256[:12]} has no version name; it files no history until named")
    when = published(entry)
    return {
        "build": entry.label,
        "sha256": entry.sha256,
        "manifest": entry.manifest,
        "published": when.strftime("%Y-%m-%dT%H:%M:%SZ") if when else None,
        key: value,
    }


def values_of_sections(directory: Path) -> dict[str, Any]:
    """Each subject's value for a build extracted into ``directory``, by file."""
    facts_file = directory / f"{FACTS_SECTION}.json"
    facts = json.loads(facts_file.read_text(encoding="utf-8")) if facts_file.is_file() else {}
    return {
        LIMITED_SPECIALS[0]: limited_specials.recorded(limited_specials.lineup_of_sections(directory)),
        EVENT_SHOP[0]: event_shop.edition_of_sections(directory),
        EVENT_PRIZES[0]: event_prizes.of_sections(directory),
        GIFT_CODES[0]: gift_codes.of_sections(directory),
        **{name: facts.get(fact.name) for name, fact in WHOLE_FACTS.items()},
    }


def values_of_bundle(data: bytes) -> dict[str, Any]:
    """Each subject's value for a build, read from its ``N.js`` parsed once."""
    tree = parse(data)
    code = normalise(data)
    wanted = tuple(fact_named(one.name) for one in (EVENT_SCREEN, EVENT_SHOP_ROTATION, EVENT_STATUS, EVENT_NAMES, EVENT_BOXES, *WHOLE_FACTS.values()))
    facts, _refused = read_facts(tree if code is data else parse(code), code, wanted)
    extractor = Extractor(tree)
    sections = {
        extractor.section_name(one): one
        for one in extractor.candidates()
        if extractor.section_name(one) in _SECTIONS
    }
    def evaluated[T](name: str, empty: T) -> T:
        """A section's value in this bundle, read as the type of ``empty``, which it is where the build has none."""
        return extractor.evaluate(sections[name]) if name in sections else empty

    monsters = (
        set(extractor.evaluate(sections[event_prizes.MONSTERS]))
        if event_prizes.MONSTERS in sections
        else set()
    )
    return {
        LIMITED_SPECIALS[0]: limited_specials.recorded(limited_specials.lineup(evaluated(limited_specials.SECTION, []))),
        EVENT_SHOP[0]: event_shop.edition(dict(facts), evaluated(event_shop.UPGRADES_SECTION, [])),
        EVENT_PRIZES[0]: event_prizes.value(dict(facts), monsters),
        GIFT_CODES[0]: gift_codes.recorded(evaluated(gift_codes.SECTION, [])),
        **{name: facts.get(fact.name) for name, fact in WHOLE_FACTS.items()},
    }


def add(root: Path, entry: VersionEntry, values: dict[str, Any]) -> list[str]:
    """File one capture's values at the end of each history that lacks it.

    For ``archive capture``, whose build is ordinarily the newest. A build filed
    out of order -- a recovered old one -- lands at the end until :func:`fill`
    next rewrites the histories in build order. A history that already holds the
    capture keeps its record.

    Returns:
        The files that gained a record.
    """
    added: list[str] = []
    if not named(entry):
        return added
    for name, key in SUBJECTS:
        path = root / name
        records = read(path)
        if any(one["sha256"] == entry.sha256 for one in records):
            continue
        write(path, [*records, record(entry, key, values[name])])
        added.append(name)
    return added


@dataclass(frozen=True, slots=True)
class Filled:
    """What :func:`fill` did for one capture."""

    label: str
    #: ``written``, ``kept`` (every history had it), ``no bundle``, or
    #: ``failed:`` and why.
    outcome: str


def _read_bundle(job: tuple[str, str]) -> dict[str, Any] | str:
    root, sha256 = job
    try:
        return values_of_bundle(Archive(Path(root)).read_bundle(sha256))
    except (ExtractionError, ValueError, TypeError, KeyError, IndexError) as error:
        return f"failed: {type(error).__name__}: {error}"


def fill(
    root: Path,
    archives: Iterable[Archive],
    workers: int = 1,
    each: Callable[[Filled], None] | None = None,
) -> list[Filled]:
    """Add every capture the histories lack, read from its archived bundle.

    ``archives`` are given oldest first; their captures are taken in that order,
    each archive in its own build order, and every history is rewritten in it.
    A record already held keeps its value and takes its capture's current label. A bundle takes fifteen seconds or
    more to read, so ``workers`` reads that many at once and ``each`` is told of
    every capture as it is done.

    Returns:
        One line per capture, oldest build first.
    """
    histories = {name: read(root / name) for name, _key in SUBJECTS}
    held = {
        name: {one["sha256"]: one for one in records}
        for name, records in histories.items()
    }
    order: list[tuple[Archive, VersionEntry]] = [
        (archive, entry) for archive in archives for entry in archive.in_build_order()
    ]
    todo = [
        (archive, entry)
        for archive, entry in order
        if named(entry) and any(entry.sha256 not in held[name] for name in held)
        and archive.has_bundle(entry.sha256)
    ]
    jobs = [(str(archive.root), entry.sha256) for archive, entry in todo]
    done: dict[str, Filled] = {}
    with ProcessPoolExecutor(max_workers=max(1, workers)) as pool:
        for (_archive, entry), values in zip(
            todo, pool.map(_read_bundle, jobs), strict=True
        ):
            if isinstance(values, str):
                done[entry.sha256] = Filled(entry.label, values)
            else:
                for name, key in SUBJECTS:
                    held[name].setdefault(entry.sha256, record(entry, key, values[name]))
                done[entry.sha256] = Filled(entry.label, "written")
            if each is not None:
                each(done[entry.sha256])
    for name, _key in SUBJECTS:
        # A record held takes its capture's label as the archive gives it now: a relabelled
        # capture is found by its new name.
        ranked = [
            {**held[name][entry.sha256], "build": entry.label} for _a, entry in order if entry.sha256 in held[name]
        ]
        known = {entry.sha256 for _a, entry in order}
        # A record of a capture neither archive lists stays, after the rest.
        ranked += [one for one in histories[name] if one["sha256"] not in known]
        write(root / name, ranked)
    out = []
    for archive, entry in order:
        if entry.sha256 in done:
            out.append(done[entry.sha256])
        elif not archive.has_bundle(entry.sha256) and any(
            entry.sha256 not in held[n] for n in held
        ):
            out.append(Filled(entry.label, "no bundle"))
        else:
            out.append(Filled(entry.label, "kept"))
    return out
