"""What four real saves can say about a numbered slot, and what they cannot.

Write-inference stops at 849 slots the game reads and never writes at an index
the bundle spells. **Only 199 of those are a real ceiling** -- their container is
never written at any index at all, so the value arrived from the server and no
amount of reading code will name it. 115 are written inside a loop and 535 are in
a container written at some other index. A save has the values for all of them,
which is why this module still runs over the whole 849 rather than the 199.

**A value refutes on its own. It supports only beside something the code already
said.** That is the rule this module is built around and it is not a style
preference: a number looks like proof, and a wrong name backed by a real number
is more convincing and worse than a wrong name backed by nothing.
So the strongest thing produced here is a *refutation* -- the code says this slot
is a flag, and the save holds 45 -- and the weakest is a correlation nobody
should bind on.

**One account.** Every save is the same player. A slot that is 0 in all four may
simply be content nobody here has reached, so a zero is counted and never
proposed, and :class:`SlotEvidence` keeps "could not reach" apart from "reached
and found nothing" for exactly that reason.

**Four saves, four builds.** The oldest was served ``GameVERSION`` 111 and the
newest 136, so a slot may not have meant the same thing in both. Change over time
is therefore reported as change, never as meaning, and the value a shape is read
off is always the newest save's.

Measured, and it is why one key table is used for all four: loading the oldest
save with build 1.00's table and with 1.20b's places the *same* 711 keys
identically. A newer table places more keys, never different ones.

**A number is printed in full and a string never is.** ``OptionsListAccount[476]``
holds a leaderboard record carrying five other players' account names. A name
cannot be read off a string value anyway, so printing its shape costs nothing and
cannot leak a name nobody knew to look for.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.save.dating import served_version, taken_at
from idleonwikibot.core.save.state import SaveState, load_save
from idleonwikibot.repos._core.version import Version

#: A word shorter than this matches by accident. Shared with
#: ``tools/save_slots``, which uses the same length for the same reason.
MIN_WORD = 4

#: Words that appear in so many names that sharing one says nothing. ``BugInfo``
#: and ``RefineryInfo`` are not related by both being information.
GENERIC = frozenset({"info", "list", "data", "stuff", "bonus", "bonuses"})

#: How many subscripts deep to look for a list inside a save container. Deeper
#: than this is a row of a row of a row, which the game's own reads reach rarely
#: enough not to pay for.
WALK_DEPTH = 2


@dataclass(frozen=True, slots=True)
class Reading:
    """What one save says about one slot."""

    #: When the save was written, from its own clock.
    taken: dt.datetime | None
    #: The ``GameVERSION`` the server was serving, which dates the build.
    served: int | None
    reached: bool
    value: Any
    #: Why nothing was read, when nothing was. Four reasons, kept apart.
    why: str = ""


@dataclass(frozen=True, slots=True)
class SlotEvidence:
    """Everything four saves can say about one slot."""

    container: str
    path: tuple[int, ...]
    #: One per save, oldest first.
    readings: tuple[Reading, ...]
    #: ``""`` when the container is not per-character; otherwise whether the
    #: account's characters agree. This corroborates the serialiser rather than
    #: establishing anything -- ``_savekeys.json`` already states which
    #: attributes are written once per character.
    per_character: str = ""
    #: Shipped sections whose row count equals this slot's list length *and*
    #: which share a word with the container's name. The length alone is a
    #: coincidence 33 times in 34; the name is what makes it worth printing.
    matches: tuple[str, ...] = ()

    @property
    def newest(self) -> Reading:
        """The most recent save's reading. Shapes are read off this one."""
        return self.readings[-1]

    @property
    def reached(self) -> int:
        return sum(1 for one in self.readings if one.reached)

    @property
    def moved(self) -> bool:
        """True when the value differs between two saves that both reached it."""
        seen = [repr(one.value) for one in self.readings if one.reached]
        return len(set(seen)) > 1

    @property
    def always_zero(self) -> bool:
        """True when every save that reached it found 0.

        Not evidence of a flag. One account that has not reached the content
        behind a slot reads 0 there for the same reason.
        """
        found = [one.value for one in self.readings if one.reached]
        return bool(found) and all(one == 0 for one in found)

    @property
    def shape(self) -> str:
        """What the newest save holds there, as a kind rather than a value."""
        return shape_of(self.newest.value) if self.newest.reached else "unreadable"


def shape_of(value: Any) -> str:
    """The kind of a save value: what a name could possibly be read off."""
    if isinstance(value, bool):
        return "flag"
    if isinstance(value, (int, float)):
        if value in (0, 1):
            return "0 or 1"
        return "number"
    if isinstance(value, str):
        return "text"
    if isinstance(value, list):
        return "list"
    if isinstance(value, dict):
        return "map"
    return "nothing"


def describe(value: Any) -> str:
    """A value as a report may print it.

    Numbers in full: they are what a shape argument turns on, and no number in
    this data identifies anybody. Strings by shape only, because some of them
    carry other players' account names and nothing tells them apart from the
    rest by looking.
    """
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return f"{value:g}"
    if isinstance(value, str):
        return f"text, {len(value)} characters"
    if isinstance(value, list):
        return f"list, {len(value)} entries"
    if isinstance(value, dict):
        return f"map, {len(value)} keys"
    return "nothing"


def words(text: str) -> set[str]:
    """Lower-case words of a name, splitting camel case, minus the generic ones."""
    found = {
        part.lower()
        for part in re.findall(r"[A-Z]+(?![a-z])|[A-Z][a-z]+|[a-z]+", text)
        if len(part) >= MIN_WORD
    }
    return found - GENERIC


class Corpus:
    """The saves, oldest first, and the shipped tables to size a list against.

    Args:
        saves: Loaded saves paired with the moment and version they carry. The
            order given is the order kept; :func:`load_corpus` sorts them.
        row_counts: Section name -> how many rows it ships, for the length
            correlation.
    """

    def __init__(
        self,
        saves: list[tuple[SaveState, Reading]],
        row_counts: dict[str, int],
    ) -> None:
        self.saves = saves
        self.row_counts = row_counts
        self._by_length: dict[int, list[str]] = {}
        for name, count in row_counts.items():
            self._by_length.setdefault(count, []).append(name)
        self._lists: list[tuple[int, str, str]] | None = None

    def evidence(self, container: str, path: tuple[int, ...]) -> SlotEvidence:
        """Everything the corpus says about one slot."""
        readings = tuple(
            _reading(state, stamp, container, path) for state, stamp in self.saves
        )
        newest = self.saves[-1][0]
        return SlotEvidence(
            container=container,
            path=path,
            readings=readings,
            per_character=_agreement(newest, container, path),
            matches=self._matches(container, readings[-1]),
        )

    def _matches(self, container: str, newest: Reading) -> tuple[str, ...]:
        if not newest.reached or not isinstance(newest.value, list):
            return ()
        shared = words(container)
        return tuple(
            sorted(
                name
                for name in self._by_length.get(len(newest.value), ())
                if shared & words(name)
            )
        )

    def sections_of_length(self, count: int) -> tuple[str, ...]:
        """Every shipped section with this many rows, for a report's own use."""
        return tuple(sorted(self._by_length.get(count, ())))

    def slots_of_length(self, count: int, sharing: str) -> tuple[str, ...]:
        """Save slots holding a list of this size, inside a similarly named container.

        The other direction of the same correlation: ``reports/unknown-indexes.md``
        asks what a *shipped* row is indexed by, and a save row of the same
        length inside a container of the same name is a candidate answer.

        The name test is what makes it printable at all. Without it 20 of the 34
        unknown indexes match twenty or more save slots apiece and the column
        says "many"; with it three rows match anything.
        """
        wanted = words(sharing)
        if not wanted:
            return ()
        return tuple(
            slot
            for length, slot, container in self._save_lists()
            if length == count and wanted & words(container)
        )

    def _save_lists(self) -> list[tuple[int, str, str]]:
        """(length, spelled slot, container) for every list in the newest save.

        Two subscripts deep. Deeper than that is a row of a row of a row, and
        the game's own reads do not go there often enough to pay for the walk.
        """
        if self._lists is None:
            self._lists = []
            newest = self.saves[-1][0]
            for attribute, fragments in newest.account.items():
                for one in fragments:
                    self._walk(attribute, one.steps, one.value)
            for attribute, per_character in newest.characters.items():
                for one in per_character.get(0, []):
                    self._walk(attribute, one.steps, one.value)
        return self._lists

    def _walk(
        self, container: str, steps: tuple[int | str, ...], value: Any, depth: int = 0
    ) -> None:
        found = self._lists
        if found is None:  # pragma: no cover -- only reached through _save_lists
            return
        spelled = f"{container}" + "".join(f"[{one}]" for one in steps)
        if isinstance(value, list):
            found.append((len(value), spelled, container))
        if depth >= WALK_DEPTH:
            return
        if isinstance(value, list):
            for index, inside in enumerate(value):
                self._walk(container, (*steps, index), inside, depth + 1)
        elif isinstance(value, dict):
            for key, inside in value.items():
                self._walk(container, (*steps, key), inside, depth + 1)


def load_corpus(saves_root: Path, version: Version) -> Corpus:
    """Every save in a directory, oldest first, with one build's tables.

    One key table for all four, and the reason is measured rather than assumed:
    loading the oldest save with build 1.00's table and with the newest build's
    places the same 711 keys identically. A newer table places *more* keys than
    an older one and never different ones, so the newest is strictly the better
    choice.

    Raises:
        FileNotFoundError: If the directory holds no saves. Silently producing an
            empty corpus would report every slot as unreachable, which reads as a
            finding and is a missing file.
    """
    found: list[tuple[SaveState, Reading]] = []
    for path in sorted(saves_root.glob("*.json")):
        state = load_save(path, version)
        found.append(
            (
                state,
                Reading(
                    taken_at(state.raw), served_version(state.raw), True, None
                ),
            )
        )
    if not found:
        raise FileNotFoundError(f"No saves in {saves_root}")
    found.sort(key=lambda pair: pair[1].taken or dt.datetime.min.replace(tzinfo=dt.UTC))
    return Corpus(found, _row_counts(version))


def newest_save(saves_root: Path, version: Version) -> SaveState | None:
    """The most recently taken save in a directory, or ``None`` if there is none.

    By the save's own clock, never by its filename. Sorted by name,
    ``latest.json`` comes *first* and a dated one last, so
    taking the last file gives the oldest-but-one -- which is exactly the sort
    of wrong answer that looks right, since it is still a real save with real
    numbers in it.
    """
    found = [
        (taken_at(state.raw), state)
        for state in (
            load_save(path, version) for path in sorted(saves_root.glob("*.json"))
        )
    ]
    if not found:
        return None
    found.sort(key=lambda pair: pair[0] or dt.datetime.min.replace(tzinfo=dt.UTC))
    return found[-1][1]


def _row_counts(version: Version) -> dict[str, int]:
    """How many rows each shipped section has, for the length correlation.

    The underscored sections are left out: ``_assets`` and ``_savekeys`` are this
    project's own inventories rather than the game's tables, and a save list
    matching their size means nothing at all.
    """
    counts: dict[str, int] = {}
    for path in sorted(version.directory.glob("*.json")):
        if path.name.startswith("_"):
            continue
        rows = version.section(path.stem)
        if isinstance(rows, (list, dict)):
            counts[path.stem] = len(rows)
    return counts


def _reading(
    state: SaveState, stamp: Reading, container: str, path: tuple[int, ...]
) -> Reading:
    found = state.reach(container, path)
    return Reading(stamp.taken, stamp.served, found.reached, found.value, found.why)


def _agreement(state: SaveState, container: str, path: tuple[int, ...]) -> str:
    """Whether the account's characters hold the same thing in a per-character slot."""
    per_character = state.characters.get(container)
    if not per_character:
        return ""
    seen = set()
    for who in per_character:
        found = state.reach(container, path, who)
        if found.reached:
            seen.add(repr(found.value))
    if not seen:
        return ""
    return "same in every character" if len(seen) == 1 else "differs between characters"
