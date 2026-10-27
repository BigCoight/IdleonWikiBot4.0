"""The bodies a collected basic cog can take, per cog tier."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class BasicCogTier(Model):
    """One cog tier: the Construction level it starts at, and its highest body suffix.

    ``from_level`` is None for the first tier, given below every threshold.
    A cog on this tier takes body ``A<k>`` or ``B<k>`` for ``k`` from 0 to
    ``most``, or the broken body.
    """

    tier: Count
    name: str
    from_level: Count | None = None
    most: Count

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.name}: from {self.from_level}, up to {self.most}"


class BasicCogBody(Model):
    """A body: its code (``A00`` broken, ``A<k>`` one stat, ``B<k>`` more) and the cog naming's word for it.

    ``rank`` is its suffix, the number a tier's ``most`` is compared with;
    the broken body has none and is open to every tier.
    """

    code: str
    name: str
    rank: Count | None = None

    class Meta:
        match_on = "code"
        hide = ("code",)

    def render(self) -> str:
        return f"{self.code}: {self.name}"
