"""``Module:Minigames/data.json``: the Hoops and Darts minigames' upgrades, and how Darts runs.

`HoopsShop` and `DartsShop` hold each minigame's upgrades in the game's order, as its upgrade screen
lists them: the game's text, marks and all. The screen fills ``{`` with the upgrade's level, and Darts'
``}`` with ``1 + level ÷ 100``. Each upgrade's cost is a formula on ``L`` in the calculator gadget's
language (``cost_formula``): the game's ``HoopsUpgCost`` and ``DartsUpgCost``. The names the wiki gives
the upgrades (DMG, COIN, ...) are not the game's and live on ``Data:Minigames Notes``.

Throwy Darts' play, from its code: ``wind``, the speeds and directions a wind can have once a game has
so many scoring hits (`DartsWindFacts`), introduced by how often the wind changes (`DartsPlayRepo`);
``rings``, each ring's points and the hits after which it stops scoring (`DartsRingFacts`), followed by
what bullseyes in a row pay. The rings' colours are the wiki's words, on the notes page.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.darts_words import (
    ring_name,
    straight_or_angle,
    streak_lines,
    wind_intro,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import after_or_never, off_straight
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.account.minigames.minigame_shop_row import MinigameShopRow
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos.account.minigames import index as minigames

#: What one level adds to an upgrade's ``{``: the level itself.
PER_LEVEL = bot_parameter(1, why="the page's per-level notation for a text the screen fills with the level")

#: The wind's direction straight at the board, in the code's degrees.
STRAIGHT = bot_parameter(360, why="the code's angle for a wind straight at the board, by which the page words it")

#: When a ring stops scoring.
STOPS = "A miss after the {nth} scoring hit"

#: The fields of the play's row neither table publishes.
PLAY_FIELDS = ("every", "new_wind_chance", "streaks")

#: An upgrade table's keys on the page, and the fields it leaves out.
UPGRADE_NAMES = {"cost": "cost_formula", "per_level": "per_level"}
UPGRADE_HIDDEN = ("minigame", "index", "level_slot")


class UpgradeShown(d.Shown[MinigameShopRow]):
    """An upgrade numbered from 1, its text as the screen writes it."""

    number: int
    text: str
    per_level: int

    @classmethod
    def of(cls, one: MinigameShopRow, source: Source, **given: object) -> UpgradeShown:
        return super().of(one, source, number=one.index + 1, text=spaced(one.text), per_level=PER_LEVEL)


class RingShown(d.Shown[minigames.DartsRing]):
    """A ring numbered from the edge, named, and when it stops scoring."""

    ring: int
    ring_name: str
    stops: str

    @classmethod
    def of(cls, one: minigames.DartsRing, source: Source, **given: object) -> RingShown:
        return super().of(one, source, ring=one.ring + 1, ring_name=ring_name(one.ring + 1, one.place),
                          stops=after_or_never(one.misses_after_hits, STOPS))


class WindShown(d.Shown[minigames.DartsWind]):
    """A wind's directions as their size off straight and which way."""

    from_off: float | None
    from_way: str
    to_off: float | None
    to_way: str
    to_kind: str

    @classmethod
    def of(cls, one: minigames.DartsWind, source: Source, **given: object) -> WindShown:
        from_off, from_way = off_straight(float(one.direction_low), STRAIGHT)
        to_off, to_way = off_straight(float(one.direction_high), STRAIGHT)
        return super().of(one, source, from_off=from_off, from_way=from_way, to_off=to_off, to_way=to_way,
                          to_kind=straight_or_angle(to_off))


class FooterShown(d.Shown[minigames.DartsPlay]):
    """What bullseyes in a row pay, under the rings."""

    footer: str

    @classmethod
    def of(cls, one: minigames.DartsPlay, source: Source, **given: object) -> FooterShown:
        return super().of(one, source, footer=streak_lines(one.streaks, source.item_name))


class IntroShown(d.Shown[minigames.DartsPlay]):
    """How the wind changes, over the wind table."""

    intro: str

    @classmethod
    def of(cls, one: minigames.DartsPlay, source: Source, **given: object) -> IntroShown:
        return super().of(one, source, intro=wind_intro(one.every, float(one.new_wind_chance)))


class Minigames(d.Subject):
    """The Hoops and Darts minigames' upgrades, and how Darts plays."""

    place = d.Place("Minigames")

    # The screen fills { with the upgrade's level and } with 1 + level / 100.
    hoops = d.Table(minigames.HoopsShop, key="number", row=UpgradeShown, names=UPGRADE_NAMES, hidden=UPGRADE_HIDDEN)
    darts = d.Table(minigames.DartsShop, key="number", row=UpgradeShown, names=UPGRADE_NAMES, hidden=UPGRADE_HIDDEN)
    # The rings' colours are the wiki's: a note's name= on the notes page.
    rings = d.Table(minigames.DartsRingFacts, key="ring", row=RingShown, names={"ring_name": "ring_name"},
                    hidden=("misses_after_hits", "place"))
    footer = d.Values(minigames.DartsPlayRepo, table="rings", one=True, under="", row=FooterShown, hidden=PLAY_FIELDS)
    wind = d.Table(minigames.DartsWindFacts, key="hits", row=WindShown, notes=False,
                   names={"speed_low": "low", "speed_high": "high", "from_off": "from_off", "from_way": "from_way",
                          "to_off": "to_off", "to_way": "to_way", "to_kind": "to_kind"},
                   hidden=("every", "new_wind_chance", "direction_low", "direction_high"))
    intro = d.Values(minigames.DartsPlayRepo, table="wind", one=True, under="", row=IntroShown, hidden=PLAY_FIELDS)
