"""Write a captured shape out as a fact's declaration and its test.

The capture view's save calls :func:`write`. It writes two files and refuses to
overwrite either:

- ``idleonwikibot/facts/<place>/<name>.py``: the record's model and the
  :class:`~core.extract.facts.Fact`, read by the shape and declaring its place. A new fact is one file,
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

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.hole_offer import HoleOffer
from idleonwikibot.facts.shapes.values import entries, table
from idleonwikibot.repos._core.places import Place, PlaceError, folder_path, resolve

#: A fact's name: what ``_customblocks.json`` files it under.
NAME = re.compile(r"^[a-z][a-z0-9_]*$")


class SaveRefused(ValueError):
    """What a save would write is not writable: a bad name, a file in the way."""


@dataclass(frozen=True)
class Capture:
    """Everything a save writes from."""

    name: str
    #: The system whose code the fact reads, as ``places.toml`` lists it: ``Sneaking``,
    #: ``The Caverns / The Bell``. The fact goes in its place's folder.
    system: str
    about: str
    kind: str
    anchor: str | None
    pieces: list[str]
    holes: list[HoleOffer]
    record: Json
    matched: list[str]
    #: ``(block, key)`` for a fact declared on a rule's branch.
    branch: tuple[str, str] | None = None
    #: The function, for a fact declared on a whole-function rule.
    block: str | None = None
    #: Whether ``anchor`` is a name the compiler keeps rather than a string.
    anchor_name: bool = False
    #: For a chain anchored on its surroundings: a string one of its arms gives.
    holds: str | None = None
    label: str = ""


def _folder(capture: Capture) -> str:
    """The package folder of the capture's place: ``world_5/the_caverns/the_bell``.

    Raises:
        PlaceError: If ``places.toml`` lists no such place.
    """
    return folder_path(resolve(Place.named(capture.system)).folder)


def paths_for(capture: Capture, root: Path) -> tuple[Path, Path]:
    """Where the declaration and the test go, under the checkout ``root``.

    Raises:
        PlaceError: If ``places.toml`` lists no such place.
    """
    return (
        root / "idleonwikibot" / "facts" / _folder(capture) / f"{capture.name}.py",
        root / "tests" / f"test_fact_{capture.name}.py",
    )


def write(capture: Capture, root: Path, taken: set[str]) -> list[Path]:
    """Write the declaration and the test.

    Args:
        taken: Every fact name already declared.

    Raises:
        SaveRefused: If the name is not a fact name or is taken, the place is
            not in ``places.toml``, the capture read nothing, or a file is in
            the way.
    """
    try:
        declaration, test = paths_for(capture, root)
    except PlaceError as error:
        raise SaveRefused(str(error)) from error
    problems = _problems(capture, declaration, test, taken)
    if problems:
        raise SaveRefused("; ".join(problems))
    declaration.parent.mkdir(parents=True, exist_ok=True)
    declaration.write_text(declaration_source(capture), encoding="utf-8")
    test.write_text(written_test(capture), encoding="utf-8")
    return [declaration, test]


def _problems(capture: Capture, declaration: Path, test: Path, taken: set[str]) -> list[str]:
    problems = []
    if not NAME.match(capture.name) or keyword.iskeyword(capture.name):
        problems.append(f"{capture.name!r} is not a fact name: lower case, digits and _")
    if capture.name in taken:
        problems.append(f"a fact is already named {capture.name!r}")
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


def _annotation(value: Json) -> str:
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
    """The hole's declaration: a bound only where the capture gave one."""
    if one.type in {"Int", "Number"}:
        cast = int if one.type == "Int" else float
        bounds = [repr(None if bound is None else cast(bound)) for bound in (one.low, one.high)]
        return f"{one.type}({', '.join(bounds)})" if one.low is not None or one.high is not None else f"{one.type}()"
    if one.type == "Words":
        return 'Words(" ")'
    return f"{one.type}()"


def declaration_source(capture: Capture) -> str:
    """The module that declares the fact."""
    if capture.kind in {"chain", "keyed"}:
        return _chain_source(capture)
    if capture.kind == "fills":
        return _fills_source(capture)
    holes = [one for one in capture.holes if one.hole]
    types = sorted({one.type for one in holes})
    fields = "\n".join(f"    {one.name}: {_annotation(table(capture.record)[one.name])}" for one in holes)
    typed = "\n".join(f'            "{one.name}": {_hole_type(one)},' for one in holes)
    anchor = f"        anchor=Literal({json.dumps(capture.anchor)}),\n" if capture.anchor else ""
    imports = "from idleonwikibot.facts.shapes.anchors import Literal\n" if capture.anchor else ""
    where, extracted = _where(capture)
    return f'''"""{_sentence(capture.about)}

Captured from {capture.label or "the newest build"}'s code, where the pieces matched::

{_indented(capture.matched)}
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import {extracted}
{imports}from idleonwikibot.facts.shapes.holes import {", ".join(types)}
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class {_model(capture.name)}(Model):
    """The ``{capture.name}`` record."""

{fields}


{_constant(capture.name)} = Fact(
    name="{capture.name}",
    at={where},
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
    place={Place.named(capture.system).spelled()},
)
'''


def _where(capture: Capture) -> tuple[str, str]:
    """``at=`` for the capture, and the names it needs from ``core.extract.facts``."""
    if capture.branch is not None:
        return f"Branch({json.dumps(capture.branch[0])}, {json.dumps(capture.branch[1])})", "Branch, Fact"
    if capture.block is not None:
        return f"Block({json.dumps(capture.block)})", "Block, Fact"
    return "WHOLE_FILE", "WHOLE_FILE, Fact"


def _fills_source(capture: Capture) -> str:
    """A screen's fills: the start pattern, and what each key's ``$`` is."""
    where, extracted = _where(capture)
    anchor_type = "Name" if capture.anchor_name else "Literal"
    anchor = f"anchor={anchor_type}({json.dumps(capture.anchor)}), " if capture.anchor else ""
    imports = (
        f"from idleonwikibot.facts.shapes.anchors import {anchor_type}\n" if capture.anchor else ""
    )
    model = _model(capture.name)
    return f'''"""{_sentence(capture.about)}

Captured from {capture.label or "the newest build"}'s code, a screen's fills read from the tests after its start::

{_indented(capture.matched)}
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import {extracted}
{imports}from idleonwikibot.facts.shapes.fills import Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class {model}(Model):
    """The ``{capture.name}`` record: what each key's ``$`` is, as the bundle writes it."""

    dollar: dict[str, str]


{_constant(capture.name)} = Fact(
    name="{capture.name}",
    at={where},
    about={json.dumps(capture.about)},
    read=Fills({anchor}start={json.dumps(capture.pieces[0])}),
    gives={model},
    place={Place.named(capture.system).spelled()},
)
'''


def _chain_source(capture: Capture) -> str:
    keyed = capture.kind == "keyed"
    reader = "Keyed" if keyed else "Chain"
    values = [*table(capture.record, "keys").values(), table(capture.record)["otherwise"]] if keyed else [
        table(one)["value"] for one in entries(capture.record, "steps")
    ]
    value_type = " | ".join(sorted({_annotation(one) for one in values}))
    if capture.branch is not None:
        where, read = f"Branch({json.dumps(capture.branch[0])}, {json.dumps(capture.branch[1])})", f"{reader}()"
        imports = "from idleonwikibot.core.extract.facts import Branch, Fact\n"
    else:
        holds = f", holds={json.dumps(capture.holds)}" if capture.holds else ""
        where, read = "WHOLE_FILE", f"{reader}(anchor=Literal({json.dumps(capture.anchor)}){holds})"
        imports = (
            "from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact\n"
            "from idleonwikibot.facts.shapes.anchors import Literal\n"
        )
    model = _model(capture.name)
    if keyed:
        how = "a chain of equality tests read as its keys"
        models = f'''class {model}(Model):
    """The ``{capture.name}`` record: the value for each key, and for any other."""

    reads: str
    keys: dict[str, {value_type}]
    otherwise: {value_type}'''
    else:
        how = "a threshold chain read by running it"
        step = model.removesuffix("Record") + "Step"
        models = f'''class {step}(Model):
    """One band of ``{model}.steps``: the value below ``below``; None is the last."""

    below: float | None
    value: {value_type}


class {model}(Model):
    """The ``{capture.name}`` record."""

    reads: str
    steps: list[{step}]'''
    return f'''"""{_sentence(capture.about)}

Captured from {capture.label or "the newest build"}'s code, {how}::

{_indented(capture.matched)}
"""

from __future__ import annotations

{imports}from idleonwikibot.facts.shapes.{"branches" if keyed else "chain"} import {reader}
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


{models}


{_constant(capture.name)} = Fact(
    name="{capture.name}",
    at={where},
    about={json.dumps(capture.about)},
    read={read},
    gives={model},
    place={Place.named(capture.system).spelled()},
)
'''


def written_test(capture: Capture) -> str:
    """The test: the matched code, read, against the values captured from it."""
    module = f"idleonwikibot.facts.{_folder(capture).replace('/', '.')}.{capture.name}"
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
        code = capture.matched[0] if capture.kind in {"chain", "keyed"} else f"({','.join(_kept(capture))})"
        return f'q._customBlock_{block}=function(e,t){{if({json.dumps(key)}==e)return {code}}};'
    if capture.block is not None:
        return f"q._customBlock_{capture.block}=function(e,t){{{';'.join(dict.fromkeys(_kept(capture)))}}};"
    kept = _kept(capture)
    body = ";".join(dict.fromkeys(kept))
    if capture.anchor is not None and not capture.anchor_name and json.dumps(capture.anchor) not in body:
        body += f";{json.dumps(capture.anchor)}"
    return f"function captured(){{{body}}}"


def _kept(capture: Capture) -> list[str]:
    """The matched code, without a match another holds."""
    return [one for one in capture.matched if not any(one != other and one in other for other in capture.matched)]


def _pieces(pieces: list[str]) -> str:
    return "\n".join(f"            {json.dumps(one)}," for one in pieces)


def _python(value: Json) -> str:
    """``value`` as a Python literal, ``None`` for JSON's null."""
    return repr(json.loads(json.dumps(value)))


def _sentence(about: str) -> str:
    text = about.strip() or "A fact captured from the game's code"
    return text[0].upper() + text[1:] + ("" if text.endswith(".") else ".")


def _indented(matched: list[str]) -> str:
    """The matched code for the docstring, its backslashes kept as written."""
    lines = (line.replace("\\", "\\\\") for one in matched for line in one.splitlines()[:12])
    return "\n".join(f"    {line}" for line in lines)
