"""The ``build()`` a shape generates, and the shape a generated ``build()`` has.

Every preset of :mod:`.shapes` has one ``build()``, written here: the loops read
the rows :func:`.shapes.rows` reads, ``from_row`` makes each one, and ``add``
keys it by its place (``"0:3"``) or by a column. Numbers the layout depends on
are module constants, as in every hand-written repository: ``ELEMENT`` (the
section's element the rows sit in), ``GROUP`` (values per row) and ``COLUMNS``
(the elements read as columns).

**Reopening finds the shape by writing it again.** :func:`recover` reads the
candidate shape and key off the method's loops and calls, writes that shape's
``build()``, and keeps the candidate only where the two parse to the same
tree. A hand-written ``build()`` that merely looks similar is never edited.
"""

from __future__ import annotations

import ast
import json
from dataclasses import dataclass, field, replace
from typing import TYPE_CHECKING

from idleonwikibot.core.tools.labelling.shapes import Shape

if TYPE_CHECKING:
    from idleonwikibot.core.tools.labelling.labels import TableLabels

#: The import ``parallel`` builds read their columns through.
IN_STEP_IMPORT = "from idleonwikibot.repos._core.entries import in_step"


@dataclass(slots=True)
class Build:
    """What a shape adds to the repository module, part by part."""

    imports: list[str] = field(default_factory=list)
    #: Module-level constants, e.g. ``GROUP = 4``.
    constants: list[str] = field(default_factory=list)
    #: Class attributes beside ``sections``, e.g. ``row_path``.
    attributes: list[str] = field(default_factory=list)
    #: ``def build(self) -> None:`` and its body, indented as a method.
    method: list[str] = field(default_factory=list)


def build(labels: TableLabels) -> Build:
    """The parts of the repository module that read ``labels.shape``."""
    shape = labels.shape
    made = Build()
    source = "self.section()"
    if shape.element is not None:
        made.constants.append(f"ELEMENT = {shape.element}")
        source = "self.section()[ELEMENT]"
        if shape.preset == "flat":
            made.attributes.append(f"    row_path = (ELEMENT, {json.dumps(shape.separator)})")
    head = ["    def build(self) -> None:"]
    if shape.preset == "nested":
        made.method = head + _nested(labels, source)
    elif shape.preset == "dict":
        made.method = head + _dict(labels, source)
    elif shape.preset == "groups":
        made.constants.append(f"GROUP = {shape.group}")
        made.method = head + _groups(labels, source)
    elif shape.preset == "parallel":
        made.imports.append(IN_STEP_IMPORT)
        made.constants.append(f"COLUMNS = ({', '.join(map(str, shape.columns))},)")
        made.method = head + _parallel(labels)
    else:
        made.method = head + _flat(labels, source)
    return made


def _cells(shape: Shape) -> str:
    """The expression that makes a row of ``raw``."""
    if shape.separator:
        return f"str(raw).split({json.dumps(shape.separator)})"
    return "[raw]" if shape.single else "raw"


def _row(labels: TableLabels, indent: str, where: str, place_key: str, cells: str = "") -> list[str]:
    """The ``try``/``from_row``/``add`` block every shape ends in."""
    extra = "".join(f", {one}={one}" for one in labels.shape.levels)
    key = f"str(row.{labels.key})" if labels.key else place_key
    return [
        f"{indent}try:",
        f"{indent}    row = {labels.name}.from_row({cells or _cells(labels.shape)}{extra})",
        f"{indent}except ValueError as error:",
        f'{indent}    self.version.problem(f"{where}: {{error}}")',
        f"{indent}    continue",
        f"{indent}self.add({key}, row)",
    ]


def _flat(labels: TableLabels, source: str) -> list[str]:
    return [
        f"        for index, raw in enumerate({source}):",
        *_row(labels, " " * 12, f"{labels.section} row {{index}}", "str(index)"),
    ]


def _nested(labels: TableLabels, source: str) -> list[str]:
    levels = labels.shape.levels
    lines = []
    above = source
    for depth, name in enumerate(levels):
        held = "raw" if depth == len(levels) - 1 else f"in_{name}"
        lines.append(f"{'    ' * (depth + 2)}for {name}, {held} in enumerate({above}):")
        above = held
    outer = "".join(f"[{{{one}}}]" for one in levels[:-1])
    where = f"{labels.section}{outer} row {{{levels[-1]}}}"
    key = 'f"' + ":".join(f"{{{one}}}" for one in levels) + '"'
    return lines + _row(labels, "    " * (len(levels) + 2), where, key)


def _dict(labels: TableLabels, source: str) -> list[str]:
    name = labels.shape.levels[0]
    return [
        f"        for {name}, raw in {source}.items():",
        *_row(labels, " " * 12, f"{labels.section}[{{{name}!r}}]", f"str({name})"),
    ]


def _groups(labels: TableLabels, source: str) -> list[str]:
    return [
        f"        values = {source}",
        "        if len(values) % GROUP:",
        "            self.version.problem(",
        f'                f"{labels.section} holds {{len(values)}} values, '
        'not a whole number of rows of {GROUP}"',
        "            )",
        "        for index in range(len(values) // GROUP):",
        "            raw = values[GROUP * index : GROUP * (index + 1)]",
        *_row(labels, " " * 12, f"{labels.section} row {{index}}", "str(index)"),
    ]


def _parallel(labels: TableLabels) -> list[str]:
    return [
        f'        found = in_step(self, "{labels.section}", *COLUMNS)',
        "        if found is None:",
        "            return",
        "        for index, raw in enumerate(zip(*found, strict=True)):",
        *_row(labels, " " * 12, f"{labels.section} row {{index}}", "str(index)", "list(raw)"),
    ]


def recover(module: ast.Module, method: ast.FunctionDef, labels: TableLabels) -> TableLabels | None:
    """``labels`` with the shape and key ``method`` was generated from; None if hand-written."""
    constants = _constants(module)
    candidate = _candidate(method, constants)
    if candidate is None:
        return None
    shape, key = candidate
    wanted = replace(labels, shape=shape, key=key)
    written = ast.parse("class _:\n" + "\n".join(build(wanted).method)).body[0]
    assert isinstance(written, ast.ClassDef)
    same = ast.dump(written.body[0], include_attributes=False) == ast.dump(
        _bare(method), include_attributes=False
    )
    return wanted if same else None


def _bare(method: ast.FunctionDef) -> ast.FunctionDef:
    """The method with its docstring dropped, which the writer never emits."""
    body = method.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
        body = body[1:]
    return ast.FunctionDef(
        name=method.name,
        args=method.args,
        body=body,
        decorator_list=method.decorator_list,
        returns=method.returns,
        type_comment=None,
        type_params=[],
    )


def _constants(module: ast.Module) -> dict[str, object]:
    found: dict[str, object] = {}
    for node in module.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                found[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                continue
    return found


def _candidate(method: ast.FunctionDef, constants: dict[str, object]) -> tuple[Shape, str] | None:
    """The shape and key the method's loops and calls suggest, unchecked."""
    body = _bare(method).body
    if not body:
        return None
    element = constants.get("ELEMENT") if "ELEMENT" in ast.unparse(body[0]) else None
    shape = Shape(element=element if isinstance(element, int) else None)
    first = ast.unparse(body[0])
    if first.startswith("found = in_step("):
        columns = constants.get("COLUMNS")
        if not isinstance(columns, tuple):
            return None
        shape.preset, shape.columns = "parallel", [int(one) for one in columns]
    elif first.startswith("values = "):
        group = constants.get("GROUP")
        if not isinstance(group, int):
            return None
        shape.preset, shape.group = "groups", group
    elif isinstance(body[0], ast.For):
        shape.preset, shape.levels = _loops(body[0])
    else:
        return None
    call = next(
        (node for node in ast.walk(method) if isinstance(node, ast.Call) and ast.unparse(node.func).endswith(".from_row")),
        None,
    )
    if call is None or not call.args:
        return None
    cells = ast.unparse(call.args[0])
    shape.single = cells == "[raw]"
    if cells.startswith("str(raw).split("):
        separator = ast.literal_eval(call.args[0].args[0]) if isinstance(call.args[0], ast.Call) else ""
        shape.separator = str(separator)
    return shape, _key(method)


def _loops(loop: ast.For) -> tuple[str, list[str]]:
    """The preset and level names of a ``for`` nest."""
    if ast.unparse(loop.iter).endswith(".items()"):
        target = loop.target
        name = target.elts[0] if isinstance(target, ast.Tuple) else target
        return "dict", [ast.unparse(name)]
    names = []
    node: ast.stmt = loop
    while isinstance(node, ast.For) and isinstance(node.target, ast.Tuple):
        names.append(ast.unparse(node.target.elts[0]))
        node = node.body[0]
    if len(names) > 1:
        return "nested", names
    return "flat", []


def _key(method: ast.FunctionDef) -> str:
    """The column ``add`` keys on; empty for the row's place."""
    for node in ast.walk(method):
        if isinstance(node, ast.Call) and ast.unparse(node.func) == "self.add" and node.args:
            text = ast.unparse(node.args[0])
            if text.startswith("str(row.") and text.endswith(")"):
                return text.removeprefix("str(row.").removesuffix(")")
    return ""


__all__ = ["IN_STEP_IMPORT", "Build", "build", "recover"]
