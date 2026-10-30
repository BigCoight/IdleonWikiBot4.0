"""A value converted for a model field is converted by that field's own type.

`models/_core/plain_values.py` converts a value from a parallel list for a typed field (`number_of`,
`whole_of`, `flag_of`, `numbers_of`, `wholes_of`; `number_or_none`, `whole_or_none` and `maybe_number_of`
where the field allows nothing). A converter stricter than its field drops a row the field would keep
(a blank difficulty, an hour past the list's end); one looser lets a value in the field refuses. Every
keyword a repository fills through a converter is checked against the declared field it fills.
"""

from __future__ import annotations

import ast
import importlib
from pathlib import Path

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import FieldShape, field_shape, marks_of
from idleonwikibot.models._core.types import MaybeNumeric
from idleonwikibot.paths import PACKAGE_ROOT

#: Each converter: whether its field allows nothing, and the field's core type.
CONVERTERS: dict[str, tuple[bool, type]] = {
    "number_of": (False, float), "whole_of": (False, int), "flag_of": (False, bool),
    "numbers_of": (False, list), "wholes_of": (False, list),
    "number_or_none": (True, float), "whole_or_none": (True, int), "maybe_number_of": (True, float),
}
#: What `MaybeNumeric` adds to a field, whose blank words are nothing: only `maybe_number_of` fills it.
MAYBE = marks_of(MaybeNumeric)


def _fits(shape: FieldShape, converter: str) -> bool:
    maybe = all(one in shape.metadata for one in MAYBE)
    return (shape.allows_none, shape.kind) == CONVERTERS[converter] and maybe == (converter == "maybe_number_of")


def _models(root: type[Model]) -> list[type[Model]]:
    return [one for child in root.__subclasses__() for one in (child, *_models(child))]


def _imported(tree: ast.Module) -> dict[str, str]:
    """Each name a module imports from another, to the module it comes from."""
    return {alias.asname or alias.name: node.module for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module for alias in node.names}


def _model(module: str, imported: dict[str, str], name: str) -> type[Model] | None:
    """The model ``name`` reads as in ``module``: imported, or declared there."""
    importlib.import_module(module)
    home = imported.get(name, module)
    return next((one for one in _models(Model) if one.__name__ == name and one.__module__ == home), None)


def _owner(call: ast.Call) -> str | None:
    if isinstance(call.func, ast.Name):
        return call.func.id
    if isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name):
        return call.func.value.id
    return None


def _misfits(file: Path) -> list[str]:
    module = ".".join(file.relative_to(PACKAGE_ROOT.parent).with_suffix("").parts)
    wrong: list[str] = []
    tree = ast.parse(file.read_text(encoding="utf-8"))
    imported = _imported(tree)
    for call in ast.walk(tree):
        if not isinstance(call, ast.Call):
            continue
        for keyword in call.keywords:
            value = keyword.value
            if not (isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in CONVERTERS):
                continue
            owner = _owner(call)
            model = _model(module, imported, owner) if owner else None
            where = f"{file.relative_to(PACKAGE_ROOT).as_posix()}:{value.lineno}"
            if model is None or keyword.arg not in model.model_fields:
                wrong.append(f"{where}: {value.func.id} fills {keyword.arg}, not a field of a model found here")
                continue
            shape = field_shape(model.model_fields[keyword.arg])
            if not _fits(shape, value.func.id):
                wrong.append(f"{where}: {model.__name__}.{keyword.arg} is {shape}, filled by {value.func.id}")
    return wrong


def test_every_converted_value_is_converted_by_its_fields_type() -> None:
    wrong = [one for file in sorted((PACKAGE_ROOT / "repos").rglob("*.py")) for one in _misfits(file)]
    assert not wrong, "a converter that is not its field's type:\n" + "\n".join(wrong)
