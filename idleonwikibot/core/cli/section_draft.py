"""The first draft of a model, a repository and a test for one section, by the declaration that fits it.

The kind is read from the section's shape (:func:`~idleonwikibot.repos._core.section_kinds.fit_of`), never
guessed. A row-shaped section (``Section``, ``GroupedSection``, ``KeyedSection``) gets a model with one field
per column or key of its first row, that row's value beside each as a comment; a whole-section value
(``Value`` of ``Texts``, ``Figures``, ``TextsByKey``, ``FiguresByKey``, ``Document``, ``Single``) gets a
model of one value and its position or key. **Types are left as a marked decision**: every text field is
``DisplayText`` with a ``TODO`` naming what the game had there.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.text import snake
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.section_kinds import Fit

#: How many characters of a cell to show in the comment beside its field, and what marks a cut one.
CELL_LIMIT = bot_parameter(40, why="a cell's comment stays one readable line")
ELLIPSIS = "…"
#: How much of the section a drafted test writes: one row of a row-shaped section, a few values of a whole one.
SAMPLE_ROWS = bot_parameter(1, why="a drafted test reads one row of a row-shaped section")
SAMPLE_VALUES = bot_parameter(3, why="a drafted test reads a few values of a whole-section value")
#: The kinds whose rows become the model, and the kinds that read the section whole.
ROW_KINDS = ("Section", "GroupedSection", "KeyedSection")
#: A whole-section value's type in the drafted model, by the plain model that reads it.
VALUE_TYPES = {"Texts": "DisplayText", "TextsByKey": "DisplayText", "Figures": "float",
               "FiguresByKey": "float", "Document": "Json", "Single": "Plain"}
#: How each kind's build walks what it read, as the drafted repository writes it.
BUILDS = {
    "Section": "        for index, row in self.rows.items():\n            self.add(str(index), row)",
    "KeyedSection": "        for key, row in self.rows.items():\n            self.add(key, row)",
    "GroupedSection": "        for group in self.rows:\n            for index, row in group.rows.items():\n"
                      "                self.add(f\"{group.position}:{index}\", row)",
}


@dataclass(frozen=True, slots=True)
class Draft:
    """What one section's model, repository and test say."""

    model: str
    repo: str
    test: str


def _cell(value: Json) -> str:
    """One value of the first row, short enough to sit in a comment."""
    text = str(value).replace("\n", " ")
    return text if len(text) <= CELL_LIMIT else text[: CELL_LIMIT - len(ELLIPSIS)] + ELLIPSIS


def sample(fit: Fit, data: Json) -> Json:
    """The trimmed section a drafted test writes: the first row, group or entry, or the value itself."""
    if isinstance(data, list):
        group = data[0][:SAMPLE_ROWS] if isinstance(data[0], list) else data[0]
        first = [group] if fit.kind == "GroupedSection" else data[:SAMPLE_ROWS]
        return first if fit.kind in ROW_KINDS else data[:SAMPLE_VALUES]
    if isinstance(data, dict):
        return dict(list(data.items())[: SAMPLE_ROWS if fit.kind in ROW_KINDS else SAMPLE_VALUES])
    return data


def first_row(fit: Fit, data: Json) -> Json:
    """The first row of a row-shaped section, as the model reads it."""
    if isinstance(data, dict):
        return next(iter(data.values()))
    if isinstance(data, list):
        return data[0][0] if fit.kind == "GroupedSection" and isinstance(data[0], list) else data[0]
    return data


def _fields(row: Json) -> tuple[list[str], str]:
    """One field per column or key of ``row``, and the imports the fields need."""
    if isinstance(row, dict):
        fields = [f"    #: TODO name me. Row 0 has: {_cell(value)!r}\n"
                  f"    {snake(key)}: DisplayText = Field(alias={key!r})" for key, value in row.items()]
        return fields, "from pydantic import Field\n\n"
    cells = row if isinstance(row, list) else [row]
    fields = [f"    #: TODO name me. Row 0 has: {_cell(value)!r}\n"
              f"    column_{index}: DisplayText = column({index})" for index, value in enumerate(cells)]
    return fields, ""


def model(name: str, section: str, fit: Fit, data: Json) -> str:
    """The model's draft: the row's fields, or one whole-section value with its position or key."""
    if fit.kind in ROW_KINDS:
        fields, imports = _fields(first_row(fit, data))
        width = f"\n\n    class Meta:\n        width = {len(fields)}" if "column(" in fields[0] else ""
    else:
        where = "key: str" if fit.model.endswith("ByKey") or fit.model == "Document" else "index: Count"
        fields, imports = [f"    {where}" if fit.model != "Single" else "", f"    value: {VALUE_TYPES[fit.model]}"], ""
        width = ""
    body = "\n".join(one for one in fields if one)
    return f'''"""One row of `{section}`.

TODO: say what this is, and why it is worth a model of its own.
"""

from __future__ import annotations

{imports}from idleonwikibot.core.extract.game_values import Json  # noqa: F401
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column  # noqa: F401
from idleonwikibot.models._core.plain_values import Plain  # noqa: F401
from idleonwikibot.models._core.types import Count, DisplayText, Flag, Numeric  # noqa: F401


class {name}(Model):
    """One entry of `{section}`."""

{body}{width}
'''


def _value_build(name: str, fit: Fit) -> str:
    if fit.model == "Single":
        return f'        self.add("value", {name}(value=self.rows.values))'
    if fit.model.endswith("ByKey") or fit.model == "Document":
        return f"        for key, value in self.rows.values.items():\n            self.add(key, {name}(key=key, value=value))"
    return f"        for index, value in enumerate(self.rows.values):\n            self.add(str(index), {name}(index=index, value=value))"


def repo(name: str, area: str, section: str, place: str, fit: Fit) -> str:
    """The repository's draft: the declaration that fits, and a build that adds what it read."""
    module = snake(name)
    rows = fit.kind in ROW_KINDS
    declared = Fit(fit.kind, name if rows else fit.model).declaration(section)
    plain = "" if rows else f"from idleonwikibot.models._core.plain_values import {fit.model}\n"
    build = BUILDS[fit.kind] if rows else _value_build(name, fit)
    return f'''"""Every row of `{section}`."""

from __future__ import annotations

{plain}from idleonwikibot.models.{area}.{module} import {name}
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import {fit.kind}
from idleonwikibot.repos._core.places import Place


class {name}Repo(Repository[{name}]):
    rows = {declared}
    place = Place("{place}")

    def build(self) -> None:
        # TODO: key each row on the field that names it, not on its position.
{build}
'''


def test(name: str, area: str, section: str, fit: Fit, data: Json) -> str:
    """The test's draft: the trimmed section, verbatim, read back through the repository."""
    module = snake(name)
    return f'''"""What `{section}` means.

TODO: replace the generated assertion with one that says something. A test that
only checks the section parsed is a test that passes when every field is misnamed.
"""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos.{area}.{module}_repo import {name}Repo
from idleonwikibot.repos._core.version import Version

#: The real section, trimmed to its first entry: a literal rather than the bundle.
SECTION = {json.dumps(sample(fit, data), ensure_ascii=False)}


def test_reads_the_section(tmp_path: Path) -> None:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "{section}.json").write_text(json.dumps(SECTION), encoding="utf-8")

    assert {name}Repo.load(Version("1.00", tmp_path)).as_list
'''


def draft(name: str, area: str, section: str, place: str, fit: Fit, data: Json) -> Draft:
    """The three drafts for ``section``, read by ``fit``."""
    return Draft(model(name, section, fit, data), repo(name, area, section, place, fit), test(name, area, section, fit, data))
