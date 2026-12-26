"""The generated notes a page shows where the game's text and the game's effect disagree.

A page shows the effect the code applies, keeps the game's words, and carries
one of these notes: what the text says, what the code does, and the rule. Each
is written from data, never by hand, so it follows the game from build to build.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any, Self

from pydantic import BaseModel

from idleonwikibot.core.bonuses.code_checks import (
    NEVER_ROLLED,
    OTHER_INDEX,
    SHORT_GROUP,
    WRITTEN,
    WRONG_STEP,
)
from idleonwikibot.core.bonuses.text_effect import (
    ALL_CHARACTERS,
    ALL_STATS,
    CAPPED,
    EXTRA,
    LOST,
    MISROUTED,
    MULTIPLIER,
    PART,
    SCALED,
    SUMMED,
    UNREAD,
    Mismatch,
    armory_reads,
    judgements,
)
from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_pricing import CHECKED_INPUTS
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models._core.last_only import LastOnlyStats
from idleonwikibot.models._core.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.plumbing.bonus_index.mismatch_row import MismatchRow
from idleonwikibot.models.world_4.breeding.kill_time import KillTime
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.views.plumbing.bonus_index.bonus_notes import LastOnly


def mismatch_note(found: Mismatch | MismatchRow) -> str:
    """The note for a row :mod:`core.bonuses.text_effect` reports."""
    if found.kind == MULTIPLIER:
        return ("The game shows this value as a multiplier, but its code applies it as a percentage: "
                "×(1 + value/100).")
    if found.kind == ALL_STATS:
        reached = listed(found.reaches) or "none of them"
        return f"The game's text says All Stats; its code adds it to {reached} of STR, AGI, WIS and LUK."
    if found.kind == ALL_CHARACTERS:
        return ("The game's text says it works on all characters; its code reads only the playing character's "
                "own level of it, so only a character with the talent gets it.")
    if found.kind == CAPPED:
        (cap,) = found.values
        return (f"The game's code adds at most {cap:g} from this artifact: a form that multiplies the bonus past "
                f"{cap:g} still adds {cap:g}.")
    if found.kind == SCALED:
        per, low, high = found.values
        return (f"The game's table holds {per:g} a level; its code scales it by {low:g} to {high:g} by the "
                f"character's own skill efficiency, lower as efficiency grows. Shown at {low:g}, the factor "
                "once efficiency is high.")
    if found.kind == SUMMED:
        return (f"The game shows this as a multiplier of its own; its code adds it to one percentage sum with "
                f"{_others(found.reaches)}, so it raises that sum rather than multiplying on its own.")
    if found.kind == UNREAD:
        return "Nothing in the game's code reads this bonus: it has no effect."
    if found.kind == PART:
        (part,) = found.values
        return f"The game's code adds {part:g} × this bonus where it reads it: {part * 100:g}% of the value shown."
    if found.kind == EXTRA:
        steps = [f"{more:g} more a level past level {past:g}" for more, past in zip(found.values[::2], found.values[1::2],
                                                                                   strict=True)]
        return f"The game's text gives one amount a level; its code also adds {listed(steps)}."
    if found.kind == WRITTEN:
        return (f"The game's text gives this as a multiplier of its own; its code adds it to one percentage sum with "
                f"{_others(found.reaches)}.")
    if found.kind == NEVER_ROLLED:
        return "The game's code never rolls this chance: it does nothing until the chance is 100%, then it always works."
    if found.kind == WRONG_STEP:
        said, applied = found.values
        return f"The game's text pays for every {said:g}; its code pays for every {applied:g}."
    if found.kind == SHORT_GROUP:
        return f"The game's code does not apply this to {listed(found.reaches)}."
    if found.kind == OTHER_INDEX:
        return f"Nothing in the game's code reads this bonus: it reads {listed(found.reaches)} in its place."
    if found.kind == MISROUTED:
        at, length = found.values
        return (f"The game's code never applies this upgrade: it reads the Spelunking shop's upgrade {at:g} in its "
                f"place, and the shop has only {length:g}, so the read is always 0.")
    if found.kind == LOST:
        owned, upgraded = found.values
        return (f"The game's text for this companion upgraded says {found.text.replace('{', '+')!r}; its code applies the "
                f"bonus only while the companion's value is {owned:g}, and upgrading makes it {upgraded:g}, so upgraded "
                "it gives no bonus.")
    raise ValueError(f"no note for a {found.kind!r} mismatch")


def _others(names: tuple[str, ...]) -> str:
    """The bonuses a row is summed with: those named, then a count of the rest."""
    named = [one for one in names if one]
    rest = len(names) - len(named)
    if len(named) > 2:  # a note names two; the rest are counted
        rest += len(named) - 2
        named = named[:2]
    if rest:
        named.append(f"{rest} other bonus{'es' if rest > 1 else ''}")
    return listed(named)


def _names(kind: str) -> list[dict[str, Any]]:
    return list(load("kill_time").get(kind, []))


def kill_time_notes(fact: KillTime, texts: Mapping[int, str]) -> dict[int, str]:
    """Each talent of ``fact`` whose text names fewer places than its time reaches, with its note.

    ``texts`` is each talent's enhancement text by id. The places are named in
    ``overrides/names/kill_time.toml``.

    Raises:
        ValueError: If the fact reads a place or caller the overrides do not name, or the
            overrides name one the fact no longer reads.
    """
    spends = {(str(one["afk"]), str(one["code"])): one for one in _names("spend")}
    callers = {str(one["code"]): str(one["name"]) for one in _names("caller")}
    read = {(afk, code) for afk, codes in fact.spends.items() for code in codes}
    unnamed = sorted(read - set(spends)) + sorted(set(fact.callers) - set(callers))
    stale = sorted(set(spends) - read) + sorted(set(callers) - set(fact.callers))
    if unnamed or stale:
        raise ValueError(f"kill_time.toml: name {unnamed} and drop {stale}")
    notes: dict[int, str] = {}
    for skip in fact.skips:
        text = texts.get(skip.talent, "").lower()
        places = [spends[(skip.afk, code)] for code in fact.spends[skip.afk]]
        named = [str(one["name"]) for one in places if one.get("word") and str(one["word"]) in text]
        if len(named) == len(places):
            continue
        said = f"the text names only {listed(named)}" if named else "the text names none of them"
        notes[skip.talent] = (
            f"In the game's code these {skip.seconds:g} sec advance {listed(str(one['name']) for one in places)};"
            f" {said}. Only {listed(callers[one] for one in fact.callers)} counts, not AFK kills."
        )
    return notes


def last_only_note(stats: Sequence[str]) -> str:
    """The note for a store whose code sets each entry's ``stats`` in turn where the game's text adds them."""
    return (f"The game's code counts only the last one's {listed(spaced(stat) for stat in stats)}: each sets "
            "them anew rather than adding to the one before. The other bonuses add up.")


class LastOnlyNote(Shown):
    """A `LastOnlyStats` row's :func:`last_only_note`; none where its stats add up."""

    last_only_note: str | None = None

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> Self:
        if not isinstance(one, LastOnlyStats):
            raise TypeError(f"LastOnlyNote reads a LastOnlyStats row, not {type(one).__name__}")
        return super().of(one, source, last_only_note=last_only_note(one.last_only) if one.last_only else None)


def readout_note(shows: str) -> str:
    """The note for a screen's ``$`` that is the player's own figure, not a curve of the level."""
    return f"The game shows {shows} here."


def doubled_note(doubler: str) -> str:
    """The note for an upgrade whose bonus the game doubles while a Menagerie doubler is on it."""
    return f"The game doubles this upgrade's bonus while one of the Menagerie's {doubler} is on it."


def fill_note(shows: str | None, doubled_by: str | None = None) -> str | None:
    """A screen fill's generated note: the doubling, or what the screen shows in place of a number."""
    if doubled_by:
        return doubled_note(doubled_by)
    return readout_note(shows) if shows else None


def noted(row: dict[str, Any], fill: Any) -> dict[str, Any]:
    """``row`` with the fill's generated note (:func:`fill_note`) as ``dollarNote`` where it has one."""
    note = fill_note(getattr(fill, "shows", None), getattr(fill, "doubled_by", None))
    return {**row, "dollarNote": note} if note else row


def vault_note(found: Sequence[MismatchRow]) -> str | None:
    """A vault upgrade's generated note: what its text says against where the code reads it, from its mismatches
    (:func:`core.bonuses.text_effect.vault_mismatches`); None where there are none."""
    return " ".join(mismatch_note(one) for one in found) or None


def summed_note(found: Mismatch | None) -> str | None:
    """A listed bonus's note where its text shows its own multiplier and the code adds it to one percentage
    sum (`BonusNote.summed`); None where it has none."""
    return mismatch_note(found) if found is not None else None


def total_note(multiplies: str | None, last_only: LastOnly | None) -> str | None:
    """A listed bonus's note on the worn total it is summed into (`BonusNote`): that the game counts only
    the last row of a total it sets anew, else what the factor read through it multiplies alone; None where
    neither holds."""
    if last_only is not None:
        return (f"The game's code counts only the last one deposited: it sets {listed(spaced(one) for one in last_only.stats)} "
                f"to the {last_only.starts_from}'s total plus that one's own, rather than adding them up.")
    return f"Multiplies only what {multiplies} add to a stat, not the whole stat." if multiplies else None


def armory_notes(upgrades: Sequence[object]) -> list[str | None]:
    """Each Armory upgrade's generated note, in the table's order, where the code reads it only through another list
    (:func:`core.bonuses.text_effect.armory_reads`); None on a build without the reads, or where a
    person judged the text to agree (``overrides/names/text_effect.toml``)."""
    armory = {at: one for at, one in enumerate(upgrades) if isinstance(one, ArmoryUpgrade)}
    agreed = [one for one in judgements() if one.kind == "agrees"]
    notes: list[str | None] = [None for _ in upgrades]
    for found in armory_reads(armory):
        if not any(one.covers(found) for one in agreed):
            notes[int(found.key)] = mismatch_note(found)
    return notes


def shown_more_note(shown: str, applied: str, inputs: Sequence[str]) -> str | None:
    """The note where a screen's figure (``shown``) is the factor the code applies (``applied``) plus
    one constant, both formulas over the page's ``inputs``; None where they agree or differ otherwise."""
    gaps = {at(shown, 0, {name: start + place for place, name in enumerate(inputs)})
            - at(applied, 0, {name: start + place for place, name in enumerate(inputs)}) for start in CHECKED_INPUTS}
    if len(gaps) != 1 or (gap := gaps.pop()) == 0:
        return None
    return f"The game's screen shows {figure(gap)} more than the factor its code applies, which is the one used."


def other_god_note(given: Mapping[str, str]) -> str | None:
    """A link source's note where choosing one god gives another's minor link bonus (``given``, the other by
    the chosen); None where each choice gives its own or none."""
    return " ".join(f"Choosing {chosen} gives {other}'s Minor Link Bonus, which choosing {other} does not: the "
                    "game's code compares the wrong god." for chosen, other in given.items()) or None


def palette_note(read: bool | None) -> str | None:
    """A palette colour's generated note where no read of the code names it; None where one does, or
    the build has no record of the reads (``read`` None)."""
    if read is False:
        return mismatch_note(Mismatch(kind=UNREAD, repository="GamingPalette", key="", name="", text="", stats=()))
    return None
