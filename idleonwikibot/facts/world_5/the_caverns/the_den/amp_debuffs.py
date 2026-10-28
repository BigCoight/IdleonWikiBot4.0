"""What each Dawg Den amplifier does to the hounds, from ``Holes("AmpDebuff", t)``.

An amplifier's effect text has one mark, ``{``, which the screen fills with
``AmpDebuff`` for that amplifier: a chain of choices on ``t``, each a formula of
the amplifier's level ``Holes[12][t]``::

    0 == t ? (5e3 + 800 * L) * Math.pow(1.25, L) : 1 == t ? ... : L / 10

The record: ``{"<amplifier>": "<formula>"}``, the formula on ``L`` (the
amplifier's level) in plain arithmetic with ``pow(a, b)``:
``"(5000 + 800 * L) * pow(1.25, L)"``. The last choice is the amplifier after
the last ``t ==``.
"""

from __future__ import annotations

from pydantic import RootModel

from idleonwikibot.core.extract.facts import Branch, Fact, Record
from idleonwikibot.facts.shapes.branches import Branches, PerBranch
from idleonwikibot.facts.shapes.written import Formula
from idleonwikibot.repos._core.places import Place


def _record(read: Branches) -> Record:
    """``{amplifier: formula}``, the last for the amplifier after the last test."""
    last = max(int(key) for key in read.keys)
    return {**read.keys, str(last + 1): read.otherwise}


class AmpDebuffsRecord(RootModel[dict[str, str]]):
    """The ``amp_debuffs`` record: each amplifier's formula, by its place."""


AMP_DEBUFFS = Fact(
    name="amp_debuffs",
    at=Branch("Holes", "AmpDebuff"),
    about="what each Dawg Den amplifier does, as a formula of its level",
    read=PerBranch(arm=Formula(names=(("Holes[12][$_]", "L"),)), record=_record),
    gives=AmpDebuffsRecord,
    place=Place("The Caverns", "The Den"),
)
