"""``Module:CapeVine/data.json``: the capes the Cape Vine takes, and its rules.

- **Capes** (`CapeVineCapeRepo`): each cape the vine takes, in the game's order, the stats and
  bonuses it gives there before the vine's multiplier, and whether the vine takes it on its own.
- **Rules** (`CapeVineRulesView`): one row, the multiplier's terms, the golden vines, the map whose
  portal unlocks the vine and the companion that adds to the count; ``Module:CapeVine``'s
  calculator reads them, and a generated note where the code keeps only the last cape's stats, and the multiplier
  with a golden vine and without, as formulas and in words (`CapeVineMultipliers`).
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.effect_notes import LastOnlyNote
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words
from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.cape_vine.cape_vine_cape_repo import CapeVineCapeRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_page_views import (
    CapeVinePageRules,
    CapeVineRulesView,
)

#: The page input that is 1 once any golden vine is owned, 0 before.
GOLDEN = "cvGolden"


class CapeVineMultipliers(Shown[CapeVinePageRules]):
    """The vine's last-only note (`LastOnlyNote`), and its multiplier with a golden vine owned
    (``golden``) and without (``other``): each a calculator formula and in words, each term by the
    game's name for it."""

    last_only_note: str | None = None
    golden: str
    other: str
    golden_words: str
    other_words: str

    @classmethod
    def of(cls, one: CapeVinePageRules, source: Source, **given: object) -> Self:
        words = {"cvCompanion": one.companion_name}
        golden, other = ({GOLDEN: owned} for owned in (True, False))
        return super().of(
            one, source,
            last_only_note=LastOnlyNote.of(one, source).last_only_note,
            golden=written_formula(one.multiplier, source, golden),
            other=written_formula(one.multiplier, source, other),
            golden_words=rule_in_words(one.multiplier, source, words, "Capes deposited", golden),
            other_words=rule_in_words(one.multiplier, source, words, "Capes deposited", other))


class CapeVine(Subject):
    """``Module:CapeVine/data.json``'s capes table and rules, data only: ``Module:CapeVine`` lays them out."""

    place = Place("Cape Vine")
    table_notes = False

    capes = Table(
        CapeVineCapeRepo, key="item",
        fields=("display_name", "weapon_power", "strength", "agility", "wisdom", "luck", "defence",
                "bonus1_value", "bonus1_words", "bonus2_value", "bonus2_words", "auto_deposit"),
        files={"picture_file": "{display_name}.png"},
    )
    rules = Values(CapeVineRulesView, row=CapeVineMultipliers)
