"""What using a Skeleton Key gives, prize by prize."""

from __future__ import annotations

from idleonwikibot.models.items.skeleton_key_prize import SkeletonKeyPrize
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_use_outcome_repo import ItemUseOutcomeRepo

#: The Skeleton Key's item id, whose use ``item_uses`` reads.
KEY = "Quest120"


class SkeletonKeyPrizeRepo(Repository[SkeletonKeyPrize]):
    """Each prize of the Skeleton Key's use (`ItemUseOutcomeRepo`) in the code's order, keyed by position from 1:
    an account slot and how much it raises it, a stepped amount once per step (`SteppedDraw.amounts`).
    An outcome that raises no slot, or has no chance, is a problem, and so is a build where `KEY` gives none."""

    place = Place("Items", plumbing=True)

    outcomes: ItemUseOutcomeRepo

    def build(self) -> None:
        position = 0
        for one in self.outcomes.as_list:
            if one.used != KEY:
                continue
            if one.account_slot is None or one.chance is None:
                self.version.problem(f"{KEY} outcome {one.index}: not an account slot with a chance")
                continue
            steps = one.quantity_stepped.amounts() if one.quantity_stepped is not None else [(one.quantity or 1, 1.0)]
            for amount, share in steps:
                position += 1
                self.add(str(position), SkeletonKeyPrize(position=position, quantity=amount, chance=one.chance * share,
                                                         account_slot=one.account_slot))
        if position == 0:
            self.version.problem(f"{KEY}: no item use in this build gives a prize; the Skeleton Key's id has moved")
