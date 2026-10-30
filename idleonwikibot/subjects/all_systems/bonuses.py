"""``Module:Bonuses/data.json``: every bonus the game's stat formulas read, by name, and each named
stat's list of them, so ``{{BonusModifiers|bonuses=Iron Ore Card, Golden Peanut}}`` and
``{{BonusModifiers|stat=Mining Efficiency}}`` draw from the same rows."""

from __future__ import annotations

from pydantic import BaseModel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.blocks import Keyed
from idleonwikibot.core.wiki.bonus_grants import (
    bonus_icon,
    bonus_picture,
    group_rows,
    named,
    shown_places,
    shown_text,
    vial_sprites,
)
from idleonwikibot.core.wiki.row import Shown, row_as
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList
from idleonwikibot.repos._core.places import ALL_SYSTEMS, Place
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_list_repo import StatListRepo
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    HIDDEN,
    listed,
    listed_stacks,
    stat_aim,
    stat_only,
    target_words,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows, BonusVials


class BonusShown(Shown):
    """The name a bonus is listed by, its system, family, words, page and picture."""

    name: str
    system: str
    family: str = ""
    text: str = ""
    item: str = ""
    page: str = ""
    icon: str = ""
    picture: str = ""

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> BonusShown:
        entry = row_as(one, BonusEntry)
        held = named(source, entry)
        picture = bonus_picture(source, entry)
        return super().of(held, source, text=shown_text(source.repo(BonusRows), entry),
                          item=held.base if held.base != held.name else "", icon=bonus_icon(picture, entry),
                          picture=picture.file)


class StatShown(Shown):
    """A list's bonuses by name, its places with their pictures, and its words for what its rows count against."""

    bonuses: list[str]
    stacks: list[str] | None = None
    percent: list[str] = []
    groups: list[dict[str, Json]] = []
    places: list[dict[str, Json]] = []
    aim: str = ""
    targets: dict[str, str] = {}
    only: str = ""

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> StatShown:
        stat = row_as(one, StatList)
        rows = source.repo(BonusRows)
        return cls(bonuses=listed(rows, stat.bonuses), stacks=listed_stacks(rows, stat),
                   percent=listed(rows, stat.percent, stat.bonuses), groups=group_rows(rows, stat),
                   places=shown_places(source, stat), aim=stat_aim(stat), targets=target_words(rows, stat),
                   only=stat_only(stat))


class VialShown(Shown):
    """The wiki's files of the vial's bottle and overlay."""

    bottle: str
    overlay: str

    @classmethod
    def of(cls, one: BaseModel, source: Source, **given: object) -> VialShown:
        bottle, overlay = vial_sprites()
        return cls(bottle=bottle, overlay=overlay)


class Bonuses(Subject):
    """``Module:Bonuses/data.json``'s keys: Module:Bonuses reads them by name, and the page has no tables."""

    place = Place(ALL_SYSTEMS)

    bonuses = Keyed(BonusEntryRepo, key="name", row=BonusShown, hidden=HIDDEN)
    stats = Keyed(StatListRepo, key="name", row=StatShown, hidden=("place_rows", "target_codes", "raises", "only_target"))
    vial = Keyed(BonusVials, key=None, row=VialShown, hidden=("bottle_sprite", "overlay_sprite"))
