"""``Module:Bonuses/data.json``: every bonus the game's stat formulas read, by name, and each named
stat's list of them, so ``{{BonusModifiers|bonuses=Iron Ore Card, Golden Peanut}}`` and
``{{BonusModifiers|stat=Mining Efficiency}}`` draw from the same rows."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.blocks import Keyed
from idleonwikibot.core.wiki.bonus_grants import (
    JOINED,
    bonus_words,
    group_rows,
    shown_places,
    vial_sprites,
)
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.models.plumbing.bonus_index.bonus_vial import BonusVial
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList
from idleonwikibot.repos._core.places import ALL_SYSTEMS, Place
from idleonwikibot.repos.plumbing.bonus_index.stat_list_repo import StatListRepo
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    HIDDEN,
    listed,
    listed_stacks,
    stat_aim,
    stat_only,
    target_words,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing,
    BonusListingRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows, BonusVials


class BonusShown(Shown[BonusListingRow]):
    """The name a bonus is listed by, its system, family, words, page and picture."""

    name: str
    system: str
    family: str = ""
    text: str = ""
    page: str = ""
    picture: str | None = None

    @classmethod
    def of(cls, one: BonusListingRow, source: Source, **given: object) -> BonusShown:
        return super().of(one, source, name=one.listed_name, text=bonus_words(one))


class StatShown(Shown[StatList]):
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
    def of(cls, one: StatList, source: Source, **given: object) -> StatShown:
        rows = source.repo(BonusRows)
        return cls(bonuses=listed(rows, one.bonuses), stacks=listed_stacks(rows, one),
                   percent=listed(rows, one.percent, one.bonuses), groups=group_rows(source, one),
                   places=shown_places(source, one), aim=stat_aim(one), targets=target_words(rows, one),
                   only=stat_only(one))


class VialShown(Shown[BonusVial]):
    """The wiki's files of the vial's bottle and overlay."""

    bottle: str
    overlay: str

    @classmethod
    def of(cls, one: BonusVial, source: Source, **given: object) -> VialShown:
        bottle, overlay = vial_sprites()
        return cls(bottle=bottle, overlay=overlay)


class Bonuses(Subject):
    """``Module:Bonuses/data.json``'s keys: Module:Bonuses reads them by name, and the page has no tables."""

    place = Place(ALL_SYSTEMS)

    bonuses = Keyed(BonusListing, key="name", row=BonusShown, hidden=(*HIDDEN, *JOINED))
    stats = Keyed(StatListRepo, key="name", row=StatShown, hidden=("place_rows", "target_codes", "raises", "only_target"))
    vial = Keyed(BonusVials, key=None, row=VialShown, hidden=("bottle_sprite", "overlay_sprite"))
