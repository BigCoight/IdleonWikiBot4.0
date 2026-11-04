"""One way out of a map, and the kills its portal asks for."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class MapExit(Model):
    """Exit ``exit`` of map ``map``: where it leads and what its portal needs.

    Exits are the map's ``SceneTransitions``, in order; the scene lists each in
    ``_PortalsXY`` at ``x``, ``y``. Its portal is the one the scene makes there
    (within a few pixels, or the same place in the scene's order where the scene
    makes one portal per exit). ``portal_id`` is that portal's ``_PortalID`` and
    ``requirement`` the map's ``MapDetails[map][0][portal_id]`` kills; both None
    where the portal has no requirement (``_PortalID`` -1) or no portal is found.
    ``portal`` is the portal's ``_PortalID`` as the scene gives it, -1 included;
    None where no portal is found.
    """

    map: Count
    exit: Count
    #: The map it leads to, by index; None where the transition names a scene no
    #: map has.
    to_map: Count | None = None
    #: The scene it leads to, as the transition names it.
    to_scene: str
    x: Numeric | None = None
    y: Numeric | None = None
    portal_id: Count | None = None
    requirement: Numeric | None = None
    portal: int | None = None

    class Meta:
        match_on = "exit"
        hide = ("portal_id",)

    def render(self) -> str:
        need = f", {self.requirement:g} kills" if self.requirement is not None else ""
        return f"map {self.map} exit {self.exit} -> {self.to_scene}{need}"
