"""``Module:Arcade/data.json``: the arcade's gold ball shop, its buckets, the odds per ball and the
levels past the gold balls, each table over its repository."""

from __future__ import annotations

from typing import Self

from pydantic import BaseModel

from idleonwikibot.core.bonuses.text_effect import lost_on_upgrade
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.text_marks import Unit
from idleonwikibot.models.overrides.wiki.arcade_rotations import ArcadeRotationsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.world_2.arcade import index as arcade
from idleonwikibot.repos.world_2.arcade.arcade_companions import ArcadeCompanionRepoRow


class Rewording(d.Shown):
    """An earlier wording, with the last rotation that showed it where ``arcade_rotations`` dates the
    build that reworded it: ``{{ArcadeShop|rotation=N}}`` draws the wording held at rotation N."""

    effect: str
    bonus: str | None = None
    unit: Unit | None = None
    build: str

    through: int | None = None

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> Self:
        held = super().of(one, source)
        return super().of(one, source, through=override_file(ArcadeRotationsFile).through(held.build), **given)


class ShopBonus(d.Shown):
    """A shop bonus's earlier wordings, each dated by rotation."""

    history: list[Rewording] = []


class CompanionRow(d.Shown[ArcadeCompanionRepoRow]):
    """A companion the bonus rule reads, with the generated note where its upgraded text promises what the code never
    applies (`lost_on_upgrade`)."""

    note: str | None = None

    @classmethod
    def of(cls, one: ArcadeCompanionRepoRow, source: Source, **given: object) -> CompanionRow:
        notes = [mismatch_note(found) for found in lost_on_upgrade(one)]
        return super().of(one, source, note=next(iter(notes), None), **given)


class Arcade(d.Subject):
    """``Module:Arcade/data.json``'s tables, data only: ``Module:Arcade`` draws them itself."""

    place = d.Place("Arcade")
    table_notes = False

    bonuses = d.Table(arcade.ArcadeShop, key="order", row=ShopBonus)
    buckets = d.Table(arcade.ArcadeBucketRepo, key="tier")
    odds = d.Table(arcade.ArcadeOddsTotalRepo, key="id", order="-per_launch", names={"reward": "id"})
    beyond = d.Table(arcade.ArcadeLevelStepRepo, key="level")
    companions = d.Table(arcade.ArcadeCompanionRepo, key="input", row=CompanionRow,
                         hidden=("order", "key", "level", "companion", "alone", "owned_value", "upgraded_value"))
