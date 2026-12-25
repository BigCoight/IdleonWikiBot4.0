"""Everything that gives a player each Research lens, and the most of it a player can hold."""

from __future__ import annotations

from idleonwikibot.facts.world_7.research.research_lens_sources import (
    RESEARCH_LENS_SOURCES,
)
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.world_7.research.research_lens_count import (
    LensCount,
    LensGiver,
    LensSource,
    LensTerm,
    ResearchLensSources,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.events.event_shop_history_repo import EventShopHistoryRepo
from idleonwikibot.repos.world_7.minehead.minehead_opponent_repo import (
    MineheadOpponentRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)
from idleonwikibot.repos.world_7.research.research_magnifier_repo import (
    ResearchMagnifierRepo,
)
from idleonwikibot.repos.world_7.research.research_posty_note_repo import (
    ResearchPostyNoteRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_repo import SushiRepo


class ResearchLensSourceRepo(Repository[ResearchLensSources]):
    """One row per lens, keyed by its type: what every player holds, each source at its most, and their sum.

    The terms are the counting rules' (``research_lens_sources``); what each gives is its own row's: a
    grid square one a level up to its most, an Event Shop item one once bought, an opponent, a companion
    and a sushi their own bonus, a Research level one once reached.

    **A source a player cannot have yet is a row with** ``reached`` **false, and no part of the total**: a
    companion the game has not released, an Event Shop item no edition has sold, a square, opponent or
    sushi the game has not written, a Research level past the last Posty Note's.
    """

    place = Place("Research")

    lenses: ResearchMagnifierRepo
    grid: ResearchGridBonusRepo
    notes: ResearchPostyNoteRepo
    shop: EventShopUpgradeRepo
    editions: EventShopHistoryRepo
    opponents: MineheadOpponentRepo
    companions: CompanionRepo
    sushi: SushiRepo

    def build(self) -> None:
        found = self.fact(RESEARCH_LENS_SOURCES)
        if found is None:
            return
        for count in found.lenses:
            lens = self.lenses.get(str(count.type))
            if lens is None:
                self.version.problem(f"ResearchLensSourceRepo: no lens of type {count.type}")
                continue
            sources = self._sources(count)
            total = count.base + sum(one.most for one in sources if one.reached)
            if total > found.most:
                self.version.problem(f"ResearchLensSourceRepo: {lens.name} adds to {total}, past the {found.most} the game counts")
            self.add(str(count.type), ResearchLensSources(
                index=count.type, lens=lens.name, base=count.base, total=total, sources=sources))

    def _sources(self, count: LensCount) -> list[LensSource]:
        """The lens's terms, each with its row; a term whose row the build does not hold is a problem."""
        found: list[LensSource] = []
        for term in count.sources:
            source = self._source(term)
            if source is None:
                self.version.problem(f"ResearchLensSourceRepo: no {term.giver} {term.number}, which gives lens {count.type}")
                continue
            found.append(source)
        return found

    def _source(self, term: LensTerm) -> LensSource | None:
        number = term.number
        match term.giver:
            case LensGiver.GRID:
                square = self.grid.get(str(number))
                return None if square is None else self._given(
                    term, str(square.square), str(square.name), 1, int(square.max_level), words=square.bonus)
            case LensGiver.EVENT_SHOP:
                item = next(((key, one) for key, one in self.shop.items() if one.index == number), None)
                return None if item is None else self._given(term, item[0], str(item[1].name), had=str(number) in self.editions.by_key)
            case LensGiver.OPPONENT:
                foe = self.opponents.get(str(number))
                return None if foe is None else self._given(term, str(number), str(foe.name), int(foe.bonus_amount))
            case LensGiver.COMPANION:
                pets = self.companions.as_list
                if number >= len(pets):
                    return None
                pet = pets[number]
                return self._given(term, str(pet.id), str(pet.display_name), int(pet.bonus), had=pet.released)
            case LensGiver.SUSHI:
                sushi = next(((key, one) for key, one in self.sushi.items() if one.index == number), None)
                return None if sushi is None else self._given(term, sushi[0], str(sushi[1].name), int(sushi[1].unlock_bonus))
            case LensGiver.LEVEL:
                last = max((int(one.research_level or 0) for one in self.notes.as_list), default=0)
                return self._given(term, str(number), f"Research level {number}", had=number <= last)

    @staticmethod
    def _given(term: LensTerm, key: str, name: str, each: int = 1, times: int = 1, *, had: bool = True,
               words: DisplayText | None = None) -> LensSource:
        return LensSource(giver=term.giver, key=key, name=name, level=term.number if term.giver is LensGiver.LEVEL else None,
                          each=each, times=times, reached=had and not is_placeholder(name), words=words)
