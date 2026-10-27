"""A bonus the game computes but names nowhere, with the wiki's name for it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class NamedBonus(Model):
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
