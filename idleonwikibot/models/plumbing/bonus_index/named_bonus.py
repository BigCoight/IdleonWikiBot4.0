"""A bonus the game computes but names nowhere, with the wiki's name for it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import WordsInText
from idleonwikibot.models.overrides.names.named_bonuses import NamedBonusesBonus


class NamedBonus(Model, WordsInText):
    """One entry of ``overrides/names/named_bonuses.toml``.

    ``key`` is what its ``bonus_terms`` source matches; the name, system, page,
    family and text are the wiki's words, the game having none.
    """

    key: str
    name: str
    system: str
    page: str
    family: str
    text: str

    class Meta:
        match_on = "key"
        title = "name"
        hide = ("key",)

    def render(self) -> str:
        return self.name

    @classmethod
    def entered(cls, entry: NamedBonusesBonus) -> NamedBonus:
        """The bonus an entry of the file names, its evidence left with the file."""
        return cls.model_validate(entry, from_attributes=True)
