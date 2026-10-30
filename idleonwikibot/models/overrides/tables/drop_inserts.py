"""The rows of ``overrides/tables/drop_inserts``, typed: drops the engine splices in after the data tables load."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class DropInsert(OverrideRow):
    """One drop the engine splices in after the data tables have loaded.

    Exactly one of :attr:`table` and :attr:`monster` names the destination --
    a drop table for the obols, a monster for the crystals and the DNA guns.
    """

    item: str
    chance: float
    quantity: int
    evidence: str
    #: Drop table to splice into, e.g. ``"SuperDropTable1"``. Empty for a monster insert.
    table: str = ""
    #: Monster to splice onto, e.g. ``"pincermin"``. Empty for a table insert.
    monster: str = ""
    #: What gates the splice, where the engine wraps it in a condition. Goes on
    #: the drop's ``quest_link``, which is the column the game itself uses for
    #: anything a drop depends on.
    condition: str = ""


class DropInsertsFile(OverrideFile):
    """``overrides/tables/drop_inserts``."""

    stem: ClassVar[str] = "drop_inserts"

    bundle: str
    insert: list[DropInsert] = []
