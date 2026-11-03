"""One prize of using a Skeleton Key: an amount of an account slot, and its chance per use."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class SkeletonKeyPrize(Model):
    """One amount a Skeleton Key's use can raise an account slot by, and its chance per use: a stepped
    amount gives a row per step, its chance the step's share of the outcome's."""

    position: Count
    quantity: Numeric
    chance: Numeric
    account_slot: Count = Field(exclude=True)

    class Meta:
        match_on = "position"
        show = ("position", "account_slot")
