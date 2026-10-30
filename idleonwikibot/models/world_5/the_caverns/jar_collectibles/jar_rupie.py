"""Which jar gives each rupie, and the rupie a player must hold first."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class JarRupie(Model):
    """A rupie, the jar that gives it, and ``needs``: the rupie held and its count before this one is given;
    None for none."""

    rupie: Count
    jar: Count
    needs: list[Count] | None = None

    class Meta:
        match_on = "rupie"

    def render(self) -> str:
        return f"rupie {self.rupie} from jar {self.jar}"
