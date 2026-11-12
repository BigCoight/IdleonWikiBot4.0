"""Readers of ``names/save_indexes/`` and ``names/save_containers.toml``: what each save slot holds."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any

from idleonwikibot.repos._core.overrides.loader import CONFIRMED, SOURCES, VERDICTS, load


@dataclass(frozen=True, slots=True)
class SaveVerdict:
    """Whether a `save.<container>` attribute is real save state or a cache.

    Recorded by hand once the developer has said so
    (`reports/questions-for-the-developer.md`), so the generated question list
    never asks about the same container twice.
    """

    name: str
    #: `save` -- the player's own persisted state. `cache` -- a scratch value
    #: the developer recomputes rather than saves, as `DNSM` is.
    verdict: str
    evidence: str


@lru_cache(maxsize=1)
def save_verdicts() -> dict[str, SaveVerdict]:
    """Confirmed `save.<container>` verdicts, keyed by container name.

    Raises:
        ValueError: If an entry is missing a field. A half-recorded verdict
            would silently drop a container from the question list without
            anyone having actually answered for it.
    """
    verdicts: dict[str, SaveVerdict] = {}
    for entry in load("save_containers").get("container", []):
        try:
            verdict = SaveVerdict(
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                evidence=str(entry["evidence"]),
            )
        except KeyError as missing:
            raise ValueError(
                f"A save-container verdict has no {missing} field: {entry}"
            ) from None
        if verdict.verdict not in ("save", "cache"):
            raise ValueError(
                f"{verdict.name!r} has verdict {verdict.verdict!r}, not save/cache."
            )
        verdicts[verdict.name] = verdict
    return verdicts


@dataclass(frozen=True, slots=True)
class SaveIndex:
    """What one numbered slot, or one run of them, of a `save.<attribute>` holds.

    The player's save is not a shipped table, so nothing in the extracted data
    can say what slot 369 of `OptionsListAccount` is for. These are worked out
    from what the game writes there and from a second project that reads real
    saves, and every one names which.

    **A span's name and its members' names are different claims.** "Exotic
    Market levels" says what `FarmUpg[20..99]` is as a group and says nothing
    about what slot 44 holds; naming slot 44 says nothing about the group. So a
    span is one entry here rather than eighty, and it neither implies nor is
    implied by an entry for any slot inside it.
    """

    container: str
    #: The literal slot numbers, outermost first. ``(369,)`` is
    #: ``save.OptionsListAccount[369]``; ``(11, 37)`` is ``save.Holes[11][37]``.
    #: A path rather than one number because the save is not flat: 1,051 of the
    #: corpus's reads go two brackets deep, 35 go three and 7 go four, and a
    #: single number can write none of them down.
    #:
    #: For a span this is the first slot alone -- ``(20,)`` for
    #: ``FarmUpg[20..99]`` -- and :attr:`last` carries the other end.
    path: tuple[int, ...]
    name: str
    #: `confirmed` -- checked by a person, and printed in the logic.
    #: `proposed` -- has evidence, has nobody's word for it, and stays out.
    verdict: str
    #: `write`, `idleon-efficiency`, or `developer`. Never blended: a name taken
    #: from another project is a different kind of claim from one read off the
    #: game's own code, and a reader has to be able to tell which they have.
    source: str
    evidence: str
    #: The *other* route, where it independently reached this same slot. The
    #: name still comes from :attr:`source` alone; this says who else got here.
    #: Two routes agreeing is the strongest evidence this atlas has, so it is
    #: written down rather than recomputed on every report run and discarded.
    corroborated_by: str = ""
    #: What that other route found, in its own words, so a reader can weigh it.
    write_evidence: str = ""
    #: True when the corroborating route's evidence shares no word with
    #: :attr:`name`. Deliberately a weak test: most of what it raises is
    #: compatible, because the container a value came from is
    #: often the *system* a slot belongs to rather than the slot's own meaning.
    #: It is a prompt to look, never a contradiction, and neither side of one is
    #: quietly preferred.
    unmatched: bool = False
    #: How sure the route that produced the name was, on the scale
    #: `naming.verdicts` defines and derives. Written down beside a proposal
    #: rather than recomputed, because a proposal is reviewed months after the
    #: run that made it and "how sure was this" is half of what a reviewer is
    #: weighing. ``0.0`` on an entry a person typed: a hand-written name has a
    #: person behind it and no band, and giving it one would invent a number.
    confidence: float = 0.0
    #: The last slot of a span, where this entry names a run rather than one
    #: slot. ``FarmUpg`` with ``path = (20,)`` and ``last = 99`` is
    #: ``save.FarmUpg[20..99]``. ``None`` is a single slot, which is all but a
    #: handful of entries.
    #:
    #: A span is only ever one bracket deep. The renderer writes one onto a loop
    #: header, and a loop walks a range of one dimension; there is no read in the
    #: corpus that walks a range of rows and a range of columns at once, so a
    #: shape for it would be a guess about a thing that does not exist.
    last: int | None = None

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED

    @property
    def is_span(self) -> bool:
        return self.last is not None

    @property
    def slot(self) -> str:
        """``Holes[11][37]`` or ``FarmUpg[20..99]``, as the deciphered logic writes it."""
        if self.last is not None:
            return f"{self.container}[{self.path[0]}..{self.last}]"
        return self.container + "".join(f"[{index}]" for index in self.path)


def _slot_path(entry: dict[str, Any]) -> tuple[tuple[int, ...], int | None]:
    """Which slots an entry names, and where a span ends, written any of three ways.

    ``index = 11``, ``path = [11]`` and ``span = [11, 14]`` are the three
    spellings. The first two mean the same thing and are both kept: the flat
    case is the overwhelming majority and is shorter to hand-write, and 135
    entries are written that way. The third names a run of slots as one
    subject.

    Giving more than one is refused rather than resolved -- an entry that says
    two things about which slots it names is a mistake to be shown, not a
    precedence rule to invent.

    Returns:
        The path, and the span's last slot or ``None`` for a single slot.

    Raises:
        ValueError: If more than one spelling is given, or a span is not two
            ascending numbers. A span written backwards names no slots at all
            and would silently record nothing.
        KeyError: If none of the three is given.
    """
    given = [key for key in ("index", "path", "span") if key in entry]
    if len(given) > 1:
        raise ValueError(
            f"A save-index entry gives {' and '.join(given)}: {entry}. "
            "One of the three -- `index = 11` is `path = [11]`, and "
            "`span = [11, 14]` is the four slots 11 to 14."
        )
    if not given:
        raise KeyError("path")
    if "index" in entry:
        return (int(entry["index"]),), None
    if "span" in entry:
        edges = entry["span"]
        if not isinstance(edges, list) or len(edges) != 2:
            raise ValueError(
                f"A save-index entry's span is not a first and a last: {entry}."
            )
        first, last = int(edges[0]), int(edges[1])
        if last <= first:
            raise ValueError(
                f"A save-index entry's span ends at or before it starts: {entry}. "
                f"`span = [{first}, {last}]` names no slots."
            )
        return (first,), last
    steps = entry["path"]
    if not isinstance(steps, list) or not steps:
        raise ValueError(f"A save-index entry's path is not a list of numbers: {entry}")
    return tuple(int(step) for step in steps), None


@lru_cache(maxsize=1)
def _recorded_save_entries() -> tuple[SaveIndex, ...]:
    """Every entry in ``names/save_indexes/``, slots and spans alike, in file order.

    Read once and split into the two views below. They are separate because the
    claims are: a slot entry says what one numbered slot holds, a span entry
    says what a run of them is as a group, and neither implies the other.
    Handing both to a caller that wanted one would put a span's name on the
    slot at its first index, which names that slot after a group of eighty.

    Raises:
        ValueError: If an entry is missing a field or carries an unknown
            verdict. A half-recorded name is worse than none: it would either
            reach the logic without anybody having agreed to it, or sit in the
            file looking answered while naming nothing.
    """
    found: list[SaveIndex] = []
    for entry in load("save_indexes").get("entry", []):
        try:
            path, last = _slot_path(entry)
            recorded = SaveIndex(
                container=str(entry["container"]),
                path=path,
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                source=str(entry["source"]),
                evidence=str(entry["evidence"]),
                corroborated_by=str(entry.get("corroborated_by", "")),
                write_evidence=str(entry.get("write_evidence", "")),
                unmatched=bool(entry.get("unmatched", False)),
                confidence=float(entry.get("confidence", 0.0)),
                last=last,
            )
        except KeyError as missing:
            raise ValueError(
                f"A save-index entry has no {missing} field: {entry}"
            ) from None
        if recorded.verdict not in VERDICTS:
            raise ValueError(
                f"{recorded.slot} has verdict {recorded.verdict!r}, "
                f"not one of {'/'.join(VERDICTS)}."
            )
        if recorded.source not in SOURCES:
            raise ValueError(
                f"{recorded.slot} says its name came from {recorded.source!r}, "
                f"which is not one of {'/'.join(SOURCES)}. A route arriving is a "
                "decision: add it to `SOURCES` with what it claims, so a reader "
                "meeting the word knows what kind of claim they have."
            )
        found.append(recorded)
    return tuple(found)


@lru_cache(maxsize=1)
def save_indexes() -> dict[tuple[str, tuple[int, ...]], SaveIndex]:
    """Every recorded name for a *single* save slot, keyed by container and path.

    Spans are not here. ``FarmUpg[20..99]`` named "Exotic Market levels" says
    nothing about what slot 44 holds, so returning it under the key ``("FarmUpg",
    (20,))`` would print a group's name on one slot of it.
    """
    return {
        (entry.container, entry.path): entry
        for entry in _recorded_save_entries()
        if not entry.is_span
    }


def confirmed_name(container: str, path: tuple[int, ...]) -> str | None:
    """The name the save indexes give one save slot, where its verdict is confirmed; None otherwise."""
    found = save_indexes().get((container, path))
    return found.name if found is not None and found.verdict == "confirmed" else None


@lru_cache(maxsize=1)
def save_spans() -> dict[tuple[str, int, int], SaveIndex]:
    """Every recorded name for a *run* of save slots, keyed by container and ends.

    A span exists because a loop walks it: the deciphered logic writes
    ``# walks save.FarmUpg[20..99]`` onto the loop's header, and the group of
    eighty is the subject a name can be attached to. The members are reached
    only in bulk, which is why no naming route that keys on a slot being read
    individually ever reaches one.
    """
    return {
        (entry.container, entry.path[0], entry.last): entry
        for entry in _recorded_save_entries()
        if entry.last is not None
    }


def named_slot(name: str) -> tuple[str, tuple[int, ...]]:
    """The container and path of the one save slot the save indexes name ``name``.

    Raises:
        KeyError: If no single slot has that name.
    """
    found = [entry for entry in save_indexes().values() if entry.name == name]
    if len(found) != 1:
        raise KeyError(f"save slot {name!r}: {len(found)} slots are named so, not one")
    return found[0].container, found[0].path
