"""Bonuses the game computes but names nowhere."""

from __future__ import annotations

from idleonwikibot.models.plumbing.bonus_index.named_bonus import NamedBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place


class NamedBonusRepo(Repository[NamedBonus]):
    """``overrides/names/named_bonuses.toml``, keyed by the key its ``bonus_terms`` source matches.

    The rows a stat's term reads where no table of the game holds them: a Gem
    Shop bundle known only by its code, a count kept in the save, a numbered
    check. Each entry is the wiki's name for one, with the code that reads it.
    """

    sections = ()
    place = Place("Bonus Index")
    source = "hand"

    def build(self) -> None:
        for entry in load("named_bonuses").get("bonus", []):
            if not entry.get("evidence"):
                self.version.problem(f"named_bonuses {entry.get('key')}: needs evidence")
                continue
            try:
                one = NamedBonus(**{field: entry[field] for field in
                                    ("key", "name", "system", "page", "family", "text")})
            except (KeyError, ValueError) as error:
                self.version.problem(f"named_bonuses {entry.get('key')}: {error}")
                continue
            self.add(one.key, one)
