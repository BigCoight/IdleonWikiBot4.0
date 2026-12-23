"""One bonus a stat's formula reads, as its row gives it: its face, and the bonus it is."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.field_reads import RowParts
from idleonwikibot.models._core.types import Count, ItemId
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey


class BonusEntry(BonusFace):
    """A bonus as its row gives it (``models/_core/bonus_face.py``), with the row, the effect a stat's
    grant reads of it and the game's words for that effect (``grant_text``). ``worn`` says a stat sums
    one of its fields over what is worn."""

    repository: str
    key: str
    slot: Count | None = None
    grant_text: str = ""
    worn: bool = False
    #: The item a vial holds, drawn inside its bottle.
    vial: ItemId | None = None

    class Meta:
        # The bonus's row in its repository: what the bonus is read from, not what it gives.
        hide: tuple[str, ...] = ("key", "slot")

    @classmethod
    def given(cls, bonus: BonusKey, face: BonusFace, *, worn: bool = False, vial: ItemId | None = None) -> BonusEntry:
        """``bonus`` with the face its row gives."""
        given = {"repository": bonus.repository, "key": bonus.key, "slot": bonus.slot, "grant_text": bonus.text,
                 "worn": worn, "vial": vial}
        return cls.model_validate(RowParts(face, cls.model_fields, _as_held, given), from_attributes=True)

    @property
    def bonus(self) -> BonusKey:
        """The bonus as a stat's grant names it."""
        return BonusKey(self.repository, self.key, self.slot, self.grant_text)

    def derived(self) -> dict[str, object]:
        """How the curve grows (``growth``), where the bonus has one."""
        return {"growth": self.curve.growth} if self.curve is not None and self.curve.growth else {}


def _as_held(name: str, value: object) -> object:
    """A face's value as the entry holds it."""
    return value
