"""Packaged game assets."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.asset_kind import AssetKind, NamedBy


class Asset(Model):
    """One file the game ships, and the name of whatever it depicts.

    The manifest gives the path and nothing else. The interesting field is
    :attr:`display_name`, which is filled in only where something in the data
    actually accounts for the filename -- an item whose internal name matches it,
    or a recorded binding saying which table the trailing number indexes. Where
    neither applies the asset is still listed, with :attr:`named_by` set to
    ``Unnamed``: a complete catalogue with honest gaps is more use than a partial
    one that looks finished.
    """

    #: Path as the game refers to it, e.g. ``assets/data/Ccards27.png``.
    path: str
    #: The bare filename, which is the handle the game's own code uses.
    name: str
    kind: AssetKind
    size: int
    preload: bool

    #: What the asset depicts, where that could be established.
    display_name: str | None = None
    named_by: NamedBy = NamedBy.Unnamed

    #: For a name of the form ``Ccards27``: the ``Ccards`` part and the ``27``.
    family: str | None = None
    index: int | None = None

    class Meta:
        match_on = "path"

    def render(self) -> str:
        return self.display_name or self.name
