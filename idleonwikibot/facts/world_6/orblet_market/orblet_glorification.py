"""Glorification's texts, the level its purchase sets, and its chance to glorify."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.world_6.royal_screens_reader import OrbletGlorification
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Texts(Model):
    """``OrbletGlorificationRecord.texts``."""

    offer: str
    glorified: str
    no_outpost: str

class OrbletGlorificationRecord(Model):
    """The ``orblet_glorification`` record."""

    upgrade: int
    texts: Texts
    level_set: float
    set_before_paying: bool
    chance: float

ORBLET_GLORIFICATION = Fact(
    name="orblet_glorification",
    at=WHOLE_FILE,
    about="Glorification's texts, the level its purchase sets, and its chance to glorify",
    read=OrbletGlorification(),
    gives=OrbletGlorificationRecord,
    place=Place("Orblet Market"),
)
