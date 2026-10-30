"""Gaming imports."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, whole_of
from idleonwikibot.models.world_5.gaming.gaming_import import GamingImport
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

#: The four `RandoListo2` entries, by the names
#: `overrides/tables/randolisto2.toml` gives them and verifies on every load.
NAMES = "gaming_import_names"
FLAVOURS = "gaming_import_flavour"
EFFECTS = "gaming_import_effect"
BONUSES = "gaming_import_bonus_desc"

#: Columns of a `GamingBoxes` row that price the import.
COST_MANTISSA = section_column(1)
COST_EXPONENT = section_column(2)

#: The name the game gives the unfinished tenth import, whose box is
#: `Empty_Box`. Kept in the ordered view, where the game indexes by position.
PLACEHOLDER = "idk"


class GamingImportRepo(Repository[GamingImport]):
    """`RandoListo2[1]`, `[2]`, `[4]`, `[5]` and `GamingBoxes`, keyed by name.

    The five lists share one index. **A list shorter than the names is a
    problem, not a blank**: an import whose effect is missing is reported and
    left out rather than published with an empty cell that reads as "no
    effect".
    """

    boxes = Section(Texts, "GamingBoxes")
    place = Place("Gaming")

    rando: RandoListo2Repo

    def build(self) -> None:
        texts = [self._list(name) for name in (NAMES, FLAVOURS, EFFECTS, BONUSES)]
        boxes = self.boxes
        names = texts[0]
        for index, name in enumerate(names):
            parts = [entries[index] for entries in texts if index < len(entries)]
            if len(parts) < len(texts) or index not in boxes:
                self.version.problem(
                    f"Gaming import {index} ({name!r}) is missing from one of the "
                    f"RandoListo2 text lists or from GamingBoxes"
                )
                continue
            box = boxes[index].values
            try:
                row = GamingImport(
                    index=index,
                    name=parts[0],
                    flavour=parts[1],
                    effect=parts[2],
                    bonus=parts[3],
                    cost_mantissa=number_of(box[COST_MANTISSA]),
                    cost_exponent=whole_of(box[COST_EXPONENT]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Gaming import {index}: {error}")
                continue
            self.add(str(row.name), row)

    def _list(self, name: str) -> list[str]:
        try:
            return [str(entry) for entry in self.rando.elements(name)]
        except KeyError:
            self.version.problem(
                f"RandoListo2 has no entry named {name!r}, so no gaming import "
                f"can be read"
            )
            return []

    def is_placeholder(self, key: str, value: GamingImport) -> bool:
        """The unfinished tenth import, named `idk`."""
        return key == PLACEHOLDER
