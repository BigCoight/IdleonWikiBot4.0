"""One cloud save, placed back onto the engine attributes it came off.

The save does not use the engine's names, and it does not hold the engine's
shapes either. ``OptLacc`` is ``OptionsListAccount``; ``CardEquip_3`` is
character 3's ``Cards[2]``; ``FamValMinigameHiscores`` is one member of the
account's ``FamilyValuesMap``. Reading ``save.Cards[2][5]`` off the file means
undoing all three, and the only trustworthy description of how is the game's own
serialiser, extracted as ``_savekeys.json``.

**Nothing here guesses a mapping.** Every placement comes from an
``addSaveEntry*`` call the game makes, so a key that moves in a patch moves in
the extracted table and moves here, rather than being wrong quietly.

Three things the table says, and each one is a shape a naive slice gets wrong:

- **``kind`` says how the value is encoded.** ``addSaveEntryJsonList``,
  ``addSaveEntryMap`` and ``addSaveEntrySparseList`` all arrive as a JSON string
  and have to be decoded; ``addSaveEntryList`` arrives as an array already.
  ``save.Tower`` is a 93-entry list only after decoding, and indexing the string
  returns characters.
- **``path`` says which part of the attribute the key holds.** ``EMm0`` is
  ``EquipmentMap[0]``, ``EMmLENGTH0`` is ``EquipmentMap[0].length``, and neither
  is ``EquipmentMap``. An attribute is therefore held as *fragments* rather than
  one value, and a read finds the fragment its path falls inside.
- **``suffix`` says what the game appends to the key.** A character index
  (``OptL`` -> ``OptL_3``), a member name (``FamVal`` -> ``FamValWorldSelected``,
  where ``path`` is ``[""+r]``), or an index into the attribute (``CauldronJobs``
  -> ``CauldronJobs0``, where ``path`` is ``[r]``). Which of the three it is
  reads off ``path``: a template mentioning ``r`` consumes the appended token,
  and one that does not means the token names the character.

What is left over is worth as much as what is placed. On the newest save, 775 of
797 keys are placed by the table. Of the 22 that are not, 11 are the
``CharSAVED_n`` marker, which the game writes as a bare ``5`` -- there is no
attribute behind it, so the extractor recorded no entry for it. The other 11 --
``servervars``, ``playerNames``, ``companions``, ``CSver``, ``ServerGems`` and
six ``bun_*`` -- appear nowhere in the bundle at all. Those eleven are written by
the server, which is the file-level form of the same fact that makes 199 slots
unnameable from code -- the ones whose container the bundle never writes at any
index.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.models._core.save_key import SaveKey, SaveKeys
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.version import Version

#: Serialisers whose value arrives as a JSON string rather than as JSON. The
#: other three (``addSaveEntryList``, ``addSaveEntry``, ``addSaveEntryString``)
#: put an array or a scalar in the file directly.
ENCODED = frozenset(
    {"addSaveEntryJsonList", "addSaveEntryMap", "addSaveEntrySparseList"}
)

#: The two spellings of "the appended token goes here" in a serialiser's path.
#: ``[""+r]`` appends a member name, ``[r]`` an index; both consume the token,
#: which is what distinguishes them from a path that leaves it naming a character.
_MEMBER = '[""+r]'
_INDEX = "[r]"

#: One step of a path: ``[3]``, ``[StatList]`` or ``.Player``. The bracket takes
#: a name as well as a number because a member-expanded key puts the member
#: there -- ``PV`` plus ``StatList`` is ``PersonalValuesMap[StatList]``.
_STEP = re.compile(r"\[([^\]]+)\]|\.(\w+)")

#: Character keys are the prefix, an underscore, and the character's number. The
#: underscore is not the serialiser's -- ``DummyText3`` holds ``_3`` -- but it is
#: in every key the game writes. It is optional here only because two prefixes
#: (``CardPreset_``, ``LockedSlots_``) already carry it.
_CHARACTER = re.compile(r"_?(\d+)$")

#: A member name appended to a prefix. Letters only, so ``OptL2`` cannot be read
#: as ``OptL`` plus a member called ``2``.
_MEMBER_NAME = re.compile(r"[A-Za-z]\w*$")


@dataclass(frozen=True, slots=True)
class Fragment:
    """One save key's value, and where in its attribute it belongs.

    ``CardEquip_3`` is ``Fragment(steps=(2,), value=[...])`` on ``Cards`` for
    character 3, because the serialiser wrote ``Cards[2]`` into that key.
    """

    #: The path within the attribute this key holds. Empty when the key is the
    #: whole attribute.
    steps: tuple[int | str, ...]
    value: Any
    #: The save key it came from, so a report can say where a value was read.
    key: str


def _steps(template: str) -> tuple[int | str, ...]:
    """``[0].length`` -> ``(0, "length")``; ``[StatList]`` -> ``("StatList",)``."""
    return tuple(
        int(inside) if inside.isdigit() else (inside or name)
        for inside, name in _STEP.findall(template)
    )


def _readings(rest: str, takes_token: bool) -> list[tuple[str, int | None]]:
    """The ways one appended string could split into a token and a character.

    Ordered, and the order is the point. ``CauldronJobs0`` is one index and no
    character; ``PVStatList_3`` is a member and a character; and both end in a
    number, so a rule that always strips a trailing ``_N`` gets the first wrong
    and a rule that never strips one gets the second wrong. Both readings are
    offered and the caller keeps the first its path can use.
    """
    found = _CHARACTER.search(rest)
    split: list[tuple[str, int | None]] = (
        [(rest[: found.start()], int(found.group(1)))] if found is not None else []
    )
    return [*split, (rest, None)] if takes_token else split


def _usable(wants: str, token: str) -> bool:
    """Whether a reading's token fits the slot the path leaves for it."""
    if wants == _MEMBER:
        return bool(_MEMBER_NAME.fullmatch(token))
    if wants == _INDEX:
        return token.isdigit()
    return not token


def _decode(kind: str, raw: Any) -> Any:
    """The value as the game holds it, not as the file spells it.

    Raises:
        ValueError: If a serialiser that writes JSON wrote something that is not
            JSON. That means the extracted table and the file disagree about a
            key, which is a finding rather than a value to shrug at.
    """
    if kind not in ENCODED or not isinstance(raw, str):
        return raw
    try:
        return json.loads(raw)
    except json.JSONDecodeError as problem:
        raise ValueError(f"{kind} value is not JSON: {problem}") from problem


class SaveState:
    """One save file, indexed by engine attribute.

    Args:
        raw: The save as it arrived, key by key.
        entries: ``_savekeys.json`` for the build this save belongs to.
    """

    def __init__(self, raw: dict[str, Any], entries: list[SaveKey]) -> None:
        self.raw = raw
        #: attribute -> the fragments of it the save carries.
        self.account: dict[str, list[Fragment]] = {}
        #: attribute -> character -> the fragments of it that character carries.
        self.characters: dict[str, dict[int, list[Fragment]]] = {}
        used: set[str] = set()
        # Longest prefix first, so the most specific entry claims a key. `PV`
        # and `PVt` are both prefixes of `PVtStarSign_3`, and letting the short
        # one win would invent a `PersonalValuesMap` member called `tStarSign`.
        # One consequence is deliberate: `PldTraps` is listed twice, under two
        # attribute names for the same data, and only the first placement stands.
        for entry in sorted(entries, key=lambda one: -len(one.key)):
            self._place(entry, used)
        #: Keys the game's own table does not account for. Twelve of them are
        #: written by the server and by nothing in the bundle.
        self.unplaced = tuple(sorted(set(raw) - used))

    # -- placing ------------------------------------------------------

    def _place(self, entry: SaveKey, used: set[str]) -> None:
        key, path, suffix = entry.key, entry.path, entry.suffix
        if not suffix:
            if key in self.raw:
                self._account(entry, key, _steps(path), used)
            return
        for candidate in sorted(self.raw):
            if candidate in used or not candidate.startswith(key):
                continue
            self._templated(entry, candidate, candidate[len(key) :], used)

    def _templated(
        self, entry: SaveKey, key: str, rest: str, used: set[str]
    ) -> None:
        """One key built by appending something to a prefix.

        Three shapes, told apart by whether the path has a slot for the appended
        token. ``OptL`` -> ``OptL_3`` appends a character. ``FamVal`` ->
        ``FamValWorldSelected`` appends a member name into ``[""+r]``.
        ``CauldronJobs`` -> ``CauldronJobs0`` appends an index into ``[r]``.
        ``PV`` -> ``PVStatList_3`` does both at once, which is why the character
        is looked for after a token has been taken rather than instead of one.
        """
        path = entry.path
        wants = _MEMBER if _MEMBER in path else (_INDEX if _INDEX in path else "")
        reading = next(
            (
                one
                for one in _readings(rest, bool(wants))
                if _usable(wants, one[0])
            ),
            None,
        )
        if reading is None:
            return
        token, who = reading
        spot = path.replace(wants, f"[{token}]") if wants else path
        if who is None:
            self._account(entry, key, _steps(spot), used)
        else:
            fragments = self.characters.setdefault(entry.attribute, {}).setdefault(
                who, []
            )
            fragments.append(Fragment(_steps(spot), _decode(entry.kind, self.raw[key]), key))
            used.add(key)

    def _account(
        self, entry: SaveKey, key: str, steps: tuple[int | str, ...], used: set[str]
    ) -> None:
        value = _decode(entry.kind, self.raw[key])
        self.account.setdefault(entry.attribute, []).append(Fragment(steps, value, key))
        used.add(key)

    # -- reading ------------------------------------------------------

    def read(self, container: str, path: tuple[int, ...], who: int = 0) -> Any:
        """What this save holds at ``save.<container>[...path]``, or ``None``.

        ``None`` is returned for a slot this save cannot answer for -- an
        attribute it does not carry, an index past the end of a list, a path
        through something that is not indexable. Those are four different facts
        and :meth:`reach` separates them; this returns a value or nothing,
        because most callers only want the value.
        """
        found = self.reach(container, path, who)
        return found.value if found.reached else None

    def reach(self, container: str, path: tuple[int, ...], who: int = 0) -> Reach:
        """What this save holds at a slot, and why it holds nothing if it does not."""
        # Both sources, not one or the other: `Cards[0]` and `[1]` are
        # account-wide keys while `[2]` and `[3]` are per-character ones, so an
        # attribute can be half in each and a read has to look in both.
        fragments = list(self.account.get(container, ()))
        fragments += self.characters.get(container, {}).get(who, [])
        if not fragments:
            return Reach(False, None, "no such attribute in this save")
        # Longest first: `Cards[2]` and `Cards[3]` are separate keys, and a
        # fragment for the whole attribute (if one existed) must not win over
        # the fragment that actually holds the slot.
        for fragment in sorted(fragments, key=lambda one: -len(one.steps)):
            if tuple(path[: len(fragment.steps)]) != fragment.steps:
                continue
            return _walk(fragment.value, path[len(fragment.steps) :])
        return Reach(False, None, "no key holds that part of the attribute")

    @property
    def character_count(self) -> int:
        """How many characters this account had when the save was taken."""
        return 1 + max(
            (who for found in self.characters.values() for who in found), default=-1
        )


@dataclass(frozen=True, slots=True)
class Reach:
    """Whether a slot could be read, and what stopped it if not."""

    reached: bool
    value: Any
    #: Empty when :attr:`reached`. One of four reasons otherwise, kept apart
    #: because "this account has not got that far" and "this attribute is not in
    #: the save at all" are different evidence and get counted separately.
    why: str = ""


def _walk(value: Any, path: tuple[int, ...]) -> Reach:
    current = value
    for step in path:
        if isinstance(current, list):
            # Negative as well as too large. Python would read `[-3]` from the
            # end of the list and hand back a real value for a slot the game
            # would have found empty, which is the invented value that costs
            # more than an error.
            if not 0 <= step < len(current):
                return Reach(False, None, "index past the end of the list")
            current = current[step]
        elif isinstance(current, dict):
            if str(step) not in current:
                return Reach(False, None, "no such key in the map")
            current = current[str(step)]
        else:
            return Reach(False, None, f"not indexable: {type(current).__name__}")
    return Reach(True, current)


def load_save(path: Path, version: Version) -> SaveState:
    """Read one save file, placed by one build's key table.

    Args:
        path: The save, outside or inside the tree. Never assumed -- a caller
            passes it.
        version: The build whose ``_savekeys.json`` says where each key belongs.
            Pairing a save to a build is :mod:`save.dating`'s job, not this one's.
    """
    raw = json.loads(path.read_text(encoding="utf-8"))
    return SaveState(raw, value_of(version, SaveKeys, "_savekeys").values)
