"""Every bonus the game's stat formulas read, once each, as its row gives it."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import BonusFace, face_of
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.bonus_feeds import feeds_of
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.bonus_index.exported_rows import exported_rows
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    VIALS,
    AlchemyBubbleRepo,
)


class BonusEntryRepo(Repository[BonusEntry]):
    """Each bonus `StatBonusRepo`'s stats read, once, keyed by its row, slot and words (`BonusKey.listed`).

    Each is read from the face its row gives (`face_of`), its Combined's row where it has one (a Lamp
    wish with its ``LampBonuses``, a Fountain upgrade with its screen's ``$``): the game's name, words,
    curves and amounts. The text is the game's, marks and all; a page fills them.
    """

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    stats: StatBonusRepo
    bubbles: AlchemyBubbleRepo | None

    def build(self) -> None:
        feeds = feeds_of(self.stats.as_list)
        _, _, typed = exported_rows(self.version, {one.repository for one in feeds.stats})
        groups = self.bubbles.groups() if self.bubbles is not None else []
        vials = groups[VIALS] if len(groups) > VIALS else None
        for bonus in feeds.stats:
            held = typed.get(bonus.repository, {}).get(bonus.key)
            face = face_of(held, bonus.slot, bonus.text) if held is not None else BonusFace(text=bonus.text)
            vial = self._vial(bonus.key, vials) if bonus.repository == AlchemyBubbleRepo.__name__ else None
            self.add(bonus.listed, BonusEntry.given(bonus, face, worn=bonus in feeds.worn, vial=vial))

    def _vial(self, key: str, vials: str | None) -> ItemId | None:
        """The item a vial holds; None for a bubble of another cauldron (``vials`` is the vials')."""
        bubble = self.bubbles.get(key) if self.bubbles is not None else None
        if vials is None or bubble is None or bubble.cauldron != vials:
            return None
        return next((ItemId(one.item) for one in bubble.requirements if one.kind == ComponentKind.Item), None)
