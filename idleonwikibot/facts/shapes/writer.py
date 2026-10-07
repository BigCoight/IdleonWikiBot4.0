"""Write a captured shape out as a fact's declaration and its test.

The capture view's save calls :func:`write`. It writes two files and refuses to
overwrite either:

- ``idleonwikibot/facts/<system>/<name>.py``: the record's model and the
  :class:`~core.extract.facts.Fact`, read by the shape. A new fact is one file,
  found by the registry with nothing else to edit;
- ``tests/test_fact_<name>.py``: the code each piece matched, as the bundle
  wrote it, and the values captured from it. The test reads the fact from
  that code alone, so it needs no archive and fails where the shape stops
  reading what it was captured to read.

**The record's fields are the holes' names**, typed from the values captured.
A record that wants another shape -- a derived field, a renamed one -- is an
edit to the written file, made by a person, not a setting here.
"""

from __future__ import annotations

import json
import keyword
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.facts.shapes.offer import HoleOffer

#: A fact's name: what ``_customblocks.json`` files it under.
NAME = re.compile(r"^[a-z][a-z0-9_]*$")


class SaveRefused(ValueError):
    """What a save would write is not writable: a bad name, a file in the way."""


@dataclass(frozen=True)
class Capture:
    """Everything a save writes from."""

    name: str
    #: The subpackage of :mod:`facts` it goes in: ``world3``, ``misc``.
    system: str
    about: str
    kind: str
    anchor: str | None
    pieces: list[str]
    holes: list[HoleOffer]
    record: Any
    matched: list[str]
    #: ``(block, key)`` for a chain declared on a rule's branch.
    branch: tuple[str, str] | None = None
    #: For a chain anchored on its surroundings: a string one of its arms gives.
    holds: str | None = None
    label: str = ""


def paths_for(capture: Capture, root: Path) -> tuple[Path, Path]:
    """Where the declaration and the test go, under the checkout ``root``."""
    return (
        root / "idleonwikibot" / "facts" / capture.system / f"{capture.name}.py",
        root / "tests" / f"test_fact_{capture.name}.py",
    )


def write(capture: Capture, root: Path, taken: set[str]) -> list[Path]:
    """Write the declaration and the test.

    Args:
        taken: Every fact name already declared.

    Raises:
        SaveRefused: If the name is not a fact name or is taken, the system is
            not a package of :mod:`facts`, the capture read nothing, or a file
            is in the way.
    """
    declaration, test = paths_for(capture, root)
    problems = _problems(capture, declaration, test, taken)
    if problems:
        raise SaveRefused("; ".join(problems))
    declaration.write_text(declaration_source(capture), encoding="utf-8")
    test.write_text(written_test(capture), encoding="utf-8")
    return [declaration, test]


def _problems(capture: Capture, declaration: Path, test: Path, taken: set[str]) -> list[str]:
    problems = []
    if not NAME.match(capture.name) or keyword.iskeyword(capture.name):
        problems.append(f"{capture.name!r} is not a fact name: lower case, digits and _")
    if capture.name in taken:
        problems.append(f"a fact is already named {capture.name!r}")
    if not (declaration.parent / "__init__.py").is_file():
        problems.append(f"facts/{capture.system} is not a package of facts")
    if capture.record is None:
        problems.append("the shape reads nothing on this build, so there is nothing to save")
    problems.extend(f"{one} exists" for one in (declaration, test) if one.exists())
    holes = [one.name for one in capture.holes if one.hole]
    if any(not NAME.match(one) or keyword.iskeyword(one) for one in holes):
        problems.append(f"a hole name is not a field name: {holes}")
    return problems


def _constant(name: str) -> str:
    return name.upper()


def _model(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("_")) + "Record"


def _annotation(value: Any) -> str:
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if isinstance(value, list):
        inner = sorted({_annotation(one) for one in value}) or ["str"]
        return f"list[{' | '.join(inner)}]"
    return "str"


def _hole_type(one: HoleOffer) -> str:
    if one.type == "Int":
        return f"Int({int(one.low or 0)}, {int(one.high or 0)})"
    if one.type == "Number":
        return f"Number({float(one.low or 0)!r}, {float(one.high or 0)!r})"
    if one.type == "Words":
        return 'Words(" ")'
    return f"{one.type}()"


def declaration_source(capture: Capture) -> str:
    """The module that declares the fact."""
    if capture.kind == "chain":
        return _chain_source(capture)
    holes = [one for one in capture.holes if one.hole]
    types = sorted({one.type for one in holes})
    fields = "\n".join(f"    {one.name}: {_annotation(capture.record[one.name])}" for one in holes)
    typed = "\n".join(f'            "{one.name}": {_hole_type(one)},' for one in holes)
    anchor = f"        anchor=Literal({json.dumps(capture.anchor)}),\n" if capture.anchor else ""
    imports = "from idleonwikibot.facts.shapes.anchors import Literal\n" if capture.anchor else ""
    return f'''"""{_sentence(capture.about)}

Captured from {capture.label or "the newest build"}'s code, where the pieces matched::

{_indented(capture.matched)}
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
{imports}from idleonwikibot.facts.shapes.holes import {", ".join(types)}
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.base import Model


class {_model(capture.name)}(Model):
    """The ``{capture.name}`` record."""

{fields}


{_constant(capture.name)} = Fact(
    name="{capture.name}",
    at=WHOLE_FILE,
    about={json.dumps(capture.about)},
    read=Pieces(
{anchor}        pieces=(
{_pieces(capture.pieces)}
        ),
        holes={{
{typed}
        }},
    ),
    gives={_model(capture.name)},
)
'''


def _chain_source(capture: Capture) -> str:
    values = [one["value"] for one in capture.record["steps"]]
    value_type = " | ".join(sorted({_annotation(one) for one in values}))
    if capture.branch is not None:
        where, read = f"Branch({json.dumps(capture.branch[0])}, {json.dumps(capture.branch[1])})", "Chain()"
        imports = "from idleonwikibot.core.extract.facts import Branch, Fact\n"
    else:
        holds = f", holds={json.dumps(capture.holds)}" if capture.holds else ""
        where, read = "WHOLE_FILE", f"Chain(anchor=Literal({json.dumps(capture.anchor)}){holds})"
        imports = (
            "from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact\n"
            "from idleonwikibot.facts.shapes.anchors import Literal\n"
        )
    model = _model(capture.name)
    return f'''"""{_sentence(capture.about)}

Captured from {capture.label or "the newest build"}'s code, a threshold chain read by running it::

{_indented(capture.matched)}
"""

from __future__ import annotations

{imports}from idleonwikibot.facts.shapes.chain import Chain
from idleonwikibot.models.base import Model


class {model.removesuffix("Record")}Step(Model):
    """One band of ``{model}.steps``: the value below ``below``; None is the last."""

    below: float | None
    value: {value_type}


class {model}(Model):
    """The ``{capture.name}`` record."""

    reads: str
    steps: list[{model.removesuffix("Record")}Step]


{_constant(capture.name)} = Fact(
    name="{capture.name}",
    at={where},
    about={json.dumps(capture.about)},
    read={read},
    gives={model},
)
'''


def written_test(capture: Capture) -> str:
    """The test: the matched code, read, against the values captured from it."""
    module = f"idleonwikibot.facts.{capture.system}.{capture.name}"
    return f'''"""The ``{capture.name}`` fact reads the code it was captured from."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from {module} import {_constant(capture.name)}

#: The code the fact matched on {capture.label or "the newest build"}, as the bundle writes it.
SOURCE = {json.dumps(_test_bundle(capture), ensure_ascii=False)}


def test_{capture.name}_reads_the_values_it_was_captured_with() -> None:
    raw = SOURCE.encode()
    records, refused = read_facts(parse(raw), raw, ({_constant(capture.name)},))
    assert refused == {{}}
    assert records["{capture.name}"] == {_python(capture.record)}
'''


def _test_bundle(capture: Capture) -> str:
    """The smallest bundle the fact reads: each match once, in a function."""
    if capture.branch is not None:
        block, key = capture.branch
        return f'q._customBlock_{block}=function(e,t){{if({json.dumps(key)}==e)return {capture.matched[0]}}};'
    kept = [one for one in capture.matched if not any(one != other and one in other for other in capture.matched)]
    body = ";".join(dict.fromkeys(kept))
    if capture.anchor is not None and json.dumps(capture.anchor) not in body:
        body += f";{json.dumps(capture.anchor)}"
    return f"function captured(){{{body}}}"


def _pieces(pieces: list[str]) -> str:
    return "\n".join(f"            {json.dumps(one)}," for one in pieces)


def _python(value: Any) -> str:
    """``value`` as a Python literal, ``None`` for JSON's null."""
    return repr(json.loads(json.dumps(value)))


def _sentence(about: str) -> str:
    text = about.strip() or "A fact captured from the game's code"
    return text[0].upper() + text[1:] + ("" if text.endswith(".") else ".")


def _indented(matched: list[str]) -> str:
    """The matched code for the docstring, its backslashes kept as written."""
    lines = (line.replace("\\", "\\\\") for one in matched for line in one.splitlines()[:12])
    return "\n".join(f"    {line}" for line in lines)
