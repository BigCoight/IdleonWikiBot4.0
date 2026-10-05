"""``Module:Research/data.json``: Research's observations, Posty Notes and shapes.

- **Observations** (`OccurrenceRepo`, `MapNameRepo`): name, the Research level
  and roll each needs, the game's hint to where it is, and the map it is on.
- **Posty Notes** (`ResearchPostyNoteRepo`): each note's text and, from the game's code,
  the Research level it arrives at.
- **Shapes** (`ResearchShapeRepo`): name, the game's text, and the bonus its
  marks stand for (`{` the bonus, `}` 1 plus the bonus in hundredths).
- **The Grid** (`ResearchGridBonusRepo`, `ResearchGridFillsRepo`): the grid's
  width and rows, and every named square by its number (column
  ``square % width``, row ``square // width``), its max
  level, its value per level, its text with the game's marks (see
  :func:`grid_text`) and the curves ``Module:Research`` fills them with, and
  lines saying what the text leaves out: the Legend Talents a Fever square
  raises, and the sentence a companion changes.
- **Lenses** (`ResearchMagnifierRepo`, `ResearchLensFillRepo`): each lens's name
  and text, and ``fill``, the figure the screen writes for its ``{`` where it
  has one (the Kaleidoscope's, with other systems' shares held at none).
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Board, LevelBox, Subject, Table
from idleonwikibot.core.wiki.subjects.shared import (
    curve,
    fitted_curve,
    without_phrases,
)
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.research_grid_bonus import ResearchGridBonus
from idleonwikibot.models.world7.research_grid_fills import ResearchGridFills
from idleonwikibot.repos.misc.companion_repo import CompanionRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.world5.occurrence_repo import OccurrenceRepo
from idleonwikibot.repos.world7.legend_talent_repo import LegendTalentRepo
from idleonwikibot.repos.world7.research_grid_bonus_repo import ResearchGridBonusRepo
from idleonwikibot.repos.world7.research_grid_fills_repo import (
    ONLY,
    ResearchGridFillsRepo,
)
from idleonwikibot.repos.world7.research_lens_fill_repo import ResearchLensFillRepo
from idleonwikibot.repos.world7.research_magnifier_repo import ResearchMagnifierRepo
from idleonwikibot.repos.world7.research_posty_note_repo import ResearchPostyNoteRepo
from idleonwikibot.repos.world7.research_shape_repo import ResearchShapeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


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
    text = without_phrases(said(square.bonus), GRID_SAVED)
    if "$" in text and str(number) not in fills.dollar_scales:
        raise ValueError(f"grid square {number} fills $ from no level")
    if number == fills.arctis.square:
        text = text.replace("<", fills.arctis.other)
    return text


def grid(source: Source) -> dict[str, Any]:
    """The grid's shape and every named square, with its filled text and what it
    leaves out. Empty on a build extracted before the grid's fills were read."""
    found = source.repo(ResearchGridFillsRepo).by_key.get(ONLY)
    if found is None:
        return {}
    talents = source.repo(LegendTalentRepo).as_list
    companions = source.repo(CompanionRepo).as_list
    rows: list[dict[str, Any]] = []
    for _key, one in source.repo(ResearchGridBonusRepo).items():
        if said(one.name) == UNUSED_SQUARE:
            continue
        number = int(one.square)
        explain = []
        raised = found.legend_talents.get(str(number))
        if raised:
            explain.append("Talents raised: " + ", ".join(said(talents[at].name) for at in raised) + ".")
        if number == found.arctis.square:
            companion = companions[found.arctis.companion].display_name
            explain.append(f"With {companion} owned: {found.arctis.owned}")
        text = grid_text(one, found)
        drawn = fitted_curve(one.bonus_curve) if one.bonus_curve is not None else None
        scale = found.dollar_scales.get(str(number)) if "$" in text else None
        rows.append({
            "square": number, "name": said(one.name), "maxLevel": int(float(one.max_level)),
            "perLevel": one.bonus_per_level, "text": text,
            **({"curve": drawn} if drawn is not None else {}),
            **({"dollar": curve("add", per=scale)} if scale is not None else {}),
            **({"explain": explain} if explain else {}),
        })
    return {"width": found.width, "rows": found.size // found.width, "squares": rows}


def _lenses(source: Source) -> list[dict[str, Any]]:
    """Every lens's name and text, with the figure for its ``{`` where the screen fills one."""
    fills = source.repo(ResearchLensFillRepo)
    out = []
    for one in source.repo(ResearchMagnifierRepo).as_list:
        fill = fills.get(str(one.index))
        out.append({"name": said(one.name), "text": said(one.description),
                    **({"fill": fill.value} if fill is not None else {})})
    return out


def legacy(source: Source) -> dict[str, Any]:
    """The keys ``Module:Research`` reads until its tables are drawn from ``_tables``."""
    maps = source.repo(MapNameRepo).as_list
    return {
        "observations": [
            {"name": said(one.name), "level": one.study_level_requirement,
             "roll": one.roll_requirement, "hint": said(one.description),
             "found": said(maps[int(one.found_on_map)].name) if int(one.found_on_map) < len(maps) else None}
            for _key, one in source.repo(OccurrenceRepo).items()
        ],
        "postyNotes": [
            {"index": one.index, "text": said(one.description), "level": one.research_level}
            for _key, one in source.repo(ResearchPostyNoteRepo).items()
        ],
        "shapes": [
            {"name": said(one.name), "text": said(one.description), "bonus": one.bonus}
            for _key, one in source.repo(ResearchShapeRepo).items()
        ],
        "grid": grid(source),
        "lenses": _lenses(source),
    }


#: Column letters of the grid's coordinates (A is the leftmost column).
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


class Research(Subject):
    """Research's observations, Posty Notes, shapes, the Grid and the lenses."""

    observations = Table(
        OccurrenceRepo, key="name", caption="List of Observations",
        columns=[
            col.picture("Observation", file="Research Observation {position}.png", size=40, id="name",
                        name="name"),
            col.amount("Research level required", "study_level_requirement", id="level"),
            col.amount("Roll required", "roll_requirement", id="roll"),
            col.text("Location Hint", "description", id="hint"),
            col.area("Location Found", "found_on", id="found"),
        ],
    )
    postyNotes = Table(  # noqa: N815 -- the table's name on the wiki
        ResearchPostyNoteRepo, key="number", caption="Posty Notes",
        columns=[
            col.picture("Posty Note", file="Research Posty Note {number}.png", size=80, id="image"),
            col.text("Description", "description"),
            col.amount("Level unlocked", "research_level", id="level", empty=""),
        ],
    )
    shapes = Table(
        ResearchShapeRepo, key="name", caption="Shapes",
        columns=[
            col.picture("Image", file="Research Shape {name}.png", size=40, id="image"),
            col.plain("Shape", "name"),
            col.text("Effect", "description", id="effect", fill={
                "{": col.number(field="bonus", format="%.10g"),
                "}": col.number(field="multiplier", format="%.10g"),
            }),
        ],
    )
    grid = Board(
        "grid_squares", key="square", row="grid_row", column="grid_column", label="grid_label",
        id="research-grid", caption="The Grid", compact=True,
        level_box=LevelBox("grid_box", "maxLevel", parts=2),
        body=[
            col.plain(field="name", before="'''", after="''' "),
            col.text(field="text", italic=True, bold_fills=True, marks="|", fill={
                "{": col.per_level(field="curve"),
                "}": col.per_level(field="curve", form="multi"),
                "|": col.per_level(field="one_per_level"),
                "$": col.per_level(field="dollar"),
            }),
            col.list_of("", "explain", col.plain(small=True)),
            col.amount(field="maxLevel", before="'''Max LV:''' ", small=True),
        ],
    )
    lenses = Table(
        ResearchMagnifierRepo, key="name", caption="Lenses",
        columns=[
            col.picture("Lens", file="Research Lens {name}.png", size=40, link=False, name="name", sep=""),
            col.text("Effect", "description", id="effect",
                     fill={"{": col.number(field="lens_fill", format="%.10g")}),
        ],
    )

    def found_on(self, one: Any) -> str | None:
        """The map an observation is found on."""
        maps = self.source.repo(MapNameRepo).as_list
        return said(maps[int(one.found_on_map)].name) if int(one.found_on_map) < len(maps) else None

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

    def legacy(self) -> dict[str, Any]:
        return legacy(self.source)
