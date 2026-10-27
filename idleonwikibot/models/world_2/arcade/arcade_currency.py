"""The Arcade Shop's currencies past its gold balls, as ``overrides/names/arcade_currencies.toml`` keeps them."""

from __future__ import annotations

from idleonwikibot.models._core.override_row import Evidence, OverrideRow


class ArcadeCurrencyItem(OverrideRow):
    """A counter that counts an item: its name is the item's."""

    #: The ``OptionsListAccount`` index, as the ``arcade_level_currencies`` code fact names it.
    counter: int
    #: The item's id.
    item: str


class ArcadeCurrencyNamed(OverrideRow):
    """A counter no item holds: its name as the game's text writes it, with the text that shows it."""

    counter: int
    name: str
    evidence: Evidence


#: A row of the file: one of its two shapes.
ArcadeCurrency = ArcadeCurrencyItem | ArcadeCurrencyNamed
