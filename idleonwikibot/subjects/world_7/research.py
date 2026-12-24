"""``Module:Research/data.json``: Research's observations, Posty Notes and shapes.

- **Observations** (`OccurrenceRepo`, `MapNameRepo`): name, the Research level
  and roll each needs, the game's hint to where it is, and the map it is on.
- **Posty Notes** (`ResearchPostyNoteRepo`): each note's text and, from the game's code,
  the Research level it arrives at.
- **Shapes** (`ResearchShapeRepo`): name, the game's text, and the bonus its
  marks stand for (`{` the bonus, `}` 1 plus the bonus in hundredths).
- **The Grid** (`ResearchGridBonusRepo`, `ResearchGridFillsFacts`): the grid's
  width and rows, and every named square by its number (column
  ``square % width``, row ``square // width``), its max
  level, its value per level, its text with the game's marks (see
  :func:`grid_text`) and the curves the board fills them with, and
  lines saying what the text leaves out: the Legend Talents a Fever square
  raises, and the sentence a companion changes.
- **Lenses** (`ResearchMagnifierRepo`, `ResearchLensFillRepo`): each lens's name
  and text, and ``lens_fill``, the figure the screen writes for its ``{`` where
  it has one (the Kaleidoscope's, with other systems' shares held at none).
- **max_levels** (`ResearchLensSourceRepo`): what gives each lens, the most each gives and the most
  a player can hold, by the lens's name, as ``Module:Max Level`` draws it.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.lens_words import LensShown
from idleonwikibot.core.wiki.readouts import without_phrases
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.research.research_grid_bonus import ResearchGridBonus
from idleonwikibot.models.world_7.research.research_grid_fills import ResearchGridFills
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.world_5.the_caverns.occurrence_repo import OccurrenceRepo
from idleonwikibot.repos.world_7.legend_talents.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world_7.research.observation_colour_repo import (
    ObservationColourRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_fills_facts import (
    ResearchGridFillsFacts,
)
from idleonwikibot.repos.world_7.research.research_lens_fill_repo import (
    ResearchLensFillRepo,
)
from idleonwikibot.repos.world_7.research.research_lens_source_repo import (
    ResearchLensSourceRepo,
)
from idleonwikibot.repos.world_7.research.research_magnifier_repo import (
    ResearchMagnifierRepo,
)
from idleonwikibot.repos.world_7.research.research_posty_note_repo import (
    ResearchPostyNoteRepo,
)
from idleonwikibot.repos.world_7.research.research_shape_repo import ResearchShapeRepo
from idleonwikibot.subjects.world_7.observation_colour_row import (
    ObservationColourRow,
)

#: What the grid screen fills from a save: cut to the end of the line.
GRID_SAVED = ("Total Bonus", "Total Boost", "Total Reduction")

#: A square the game has not filled in: its name is this placeholder.
UNUSED_SQUARE = "Name"


def grid_text(square: ResearchGridBonus, fills: ResearchGridFills) -> str:
    """A square's text with the marks the grid screen fills per level kept.

    ``{`` is the square's curve, ``}`` one plus it in hundredths, ``|`` the
    level, and ``$`` the square's own number per level where the game has one
    (:func:`grid` gives the curves). ``<`` is the sentence drawn without the
    companion, filled here. A phrase reporting a save's total is cut.

    Raises:
        ValueError: If a ``$`` is left that the game fills from no level.
    """
    number = int(square.square)
    text = without_phrases(spaced(square.bonus), GRID_SAVED)
    if "$" in text and str(number) not in fills.dollar_scales:
        raise ValueError(f"grid square {number} fills $ from no level")
    if number == fills.arctis.square:
        text = text.replace("<", fills.arctis.other)
    return text


def grid(source: Source) -> dict[str, Any]:
    """The grid's shape and every named square, with its filled text and what it
    leaves out. Empty on a build extracted before the grid's fills were read."""
    found = source.repo(ResearchGridFillsFacts).row()
    if found is None:
        return {}
    talents = source.repo(LegendTalentRepo).as_list
    companions = source.repo(CompanionRepo).as_list
    rows: list[dict[str, Any]] = []
    for _key, one in source.repo(ResearchGridBonusRepo).items():
        if spaced(one.name) == UNUSED_SQUARE:
            continue
        number = int(one.square)
        explain = []
        raised = found.legend_talents.get(str(number))
        if raised:
            explain.append("Talents raised: " + ", ".join(spaced(talents[at].name) for at in raised) + ".")
        if number == found.arctis.square:
            companion = companions[found.arctis.companion].display_name
            explain.append(f"With {companion} owned: {found.arctis.owned}")
        text = grid_text(one, found)
        drawn = fitted_curve(one.bonus_curve) if one.bonus_curve is not None else None
        scale = found.dollar_scales.get(str(number)) if "$" in text else None
        rows.append({
            "square": number, "name": spaced(one.name), "maxLevel": int(float(one.max_level)),
            "perLevel": one.bonus_per_level, "text": text,
            **({"curve": drawn} if drawn is not None else {}),
            **({"dollar": curve("add", per=scale)} if scale is not None else {}),
            **({"explain": explain} if explain else {}),
        })
    return {"width": found.width, "rows": found.size // found.width, "squares": rows}


#: Column letters of the grid's coordinates (A is the leftmost column).
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


class Research(Subject):
    """Research's observations, Posty Notes, shapes, the Grid and the lenses."""

    place = Place("Research")

    observations = Table(
        OccurrenceRepo,
        key="name",
        fields=("study_level_requirement", "roll_requirement", "description", "found_on"),
        files={"name_file": "Research Observation {position}.png"},
    )
    postyNotes = Table(
        ResearchPostyNoteRepo,
        key="number",
        fields=("description", "research_level"),
        files={"image_file": "Research Posty Note {number}.png"},
    )
    shapes = Table(
        ResearchShapeRepo,
        key="name",
        fields=("description", "screen_text", "bonus", "multiplier"),
        files={"image_file": "Research Shape {name}.png"},
    )
    # Each observation level's tint, up to the level it stops changing at.
    observationColours = Table(ObservationColourRepo, key="level", row=ObservationColourRow, notes=False)  # noqa: N815 - the module's name for the table
    grid = Table("grid_squares", key="square", notes=False)
    lenses = Table(
        ResearchMagnifierRepo,
        key="name",
        fields=("description", "lens_fill"),
        files={"lens_file": "Research Lens {name}.png"},
    )
    max_levels = d.Values(ResearchLensSourceRepo, table="max_levels", key="lens", row=LensShown, hidden=("index", "total"))

    def found_on(self, one: Any) -> str | None:
        """The map an observation is found on."""
        maps = self.source.repo(MapNameRepo).as_list
        return spaced(maps[int(one.found_on_map)].name) if int(one.found_on_map) < len(maps) else None

    def number(self, one: Any) -> int:
        """A Posty Note's number, from 1, as its picture is named."""
        return int(one.index) + 1

    def multiplier(self, one: Any) -> float:
        """A shape's ``}``: one plus its bonus in hundredths."""
        return 1 + float(one.bonus) / 100

    def lens_fill(self, one: Any) -> float | None:
        """The figure the screen writes for a lens's ``{``, where it has one."""
        found = self.source.repo(ResearchLensFillRepo).get(str(one.index))
        return None if found is None else found.value

    def grid_squares(self) -> list[dict[str, Any]]:
        """Every named square, placed on the board cut to the columns and rows holding one."""
        shape = grid(self.source)
        squares = shape.get("squares", [])
        if not squares:
            return []
        width, rows = shape["width"], shape["rows"]
        left = min(one["square"] % width for one in squares)
        top = min(one["square"] // width for one in squares)
        out = []
        for one in sorted(squares, key=lambda square: square["square"]):
            column, row = one["square"] % width, one["square"] // width
            out.append({"curve": None, "dollar": None, "explain": []} | one | {
                              "grid_row": row - top, "grid_column": column - left,
                              "grid_label": LETTERS[column] + str(rows - row),
                              "grid_box": f"grid{one['square']}", "one_per_level": 1})
        return out

