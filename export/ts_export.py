"""Generate the TypeScript that idleon.info consumes.

Three kinds of file, matching 3.0's layout::

    exported/<version>/ts/model/<name>Model.ts   interfaces
    exported/<version>/ts/enum/<name>Enum.ts     enums
    exported/<version>/ts/data/<RepoName>.ts     the data itself, as TS literals

3.0 built the interfaces by round-tripping each pydantic model through JSON Schema
and walking the result, which meant reconstructing types that had just been thrown
away. Here the model's own field annotations are read directly, so ``list[str]``
stays ``string[]`` without a detour, and an annotation the emitter does not
understand is a loud failure rather than a silent ``any``.
"""

from __future__ import annotations

import types
import typing
from enum import Enum
from pathlib import Path
from typing import Any

from models.base import Model
from repos.base import Repository

SCALARS: dict[Any, str] = {
    str: "string",
    int: "number",
    float: "number",
    bool: "boolean",
}


class UnsupportedType(TypeError):
    """A field annotation the TypeScript emitter has no rule for."""

    def __init__(self, model: str, field: str, annotation: Any) -> None:
        super().__init__(
            f"Cannot express {model}.{field} ({annotation!r}) in TypeScript. "
            f"Add a rule to export/ts_export.py."
        )


def lower_camel(name: str) -> str:
    return name[0].lower() + name[1:]


def _strip_annotated(annotation: Any) -> Any:
    while typing.get_origin(annotation) is typing.Annotated:
        annotation = typing.get_args(annotation)[0]
    return annotation


def _split_optional(annotation: Any) -> tuple[Any, bool]:
    """Return the annotation without ``None``, and whether ``None`` was allowed."""
    annotation = _strip_annotated(annotation)
    origin = typing.get_origin(annotation)
    if origin in (typing.Union, types.UnionType):
        args = [a for a in typing.get_args(annotation) if a is not type(None)]
        optional = len(args) != len(typing.get_args(annotation))
        if len(args) == 1:
            return _strip_annotated(args[0]), optional
        return annotation, optional
    return annotation, False


def ts_type(annotation: Any, imports: set[str], model: str, field: str) -> str:
    """Render one annotation as a TypeScript type, recording any imports needed."""
    annotation = _strip_annotated(annotation)
    inner, _ = _split_optional(annotation)
    annotation = inner

    if annotation in SCALARS:
        return SCALARS[annotation]

    origin = typing.get_origin(annotation)
    if origin in (list, set, tuple):
        (item,) = typing.get_args(annotation)[:1]
        return ts_type(item, imports, model, field) + "[]"
    if origin is dict:
        _, value = typing.get_args(annotation)
        return f"Record<string, {ts_type(value, imports, model, field)}>"
    if origin in (typing.Union, types.UnionType):
        parts = {
            ts_type(a, imports, model, field)
            for a in typing.get_args(annotation)
            if a is not type(None)
        }
        return " | ".join(sorted(parts))

    if isinstance(annotation, type):
        if issubclass(annotation, Enum):
            imports.add(f"enum/{annotation.__name__}Enum")
            return f"{annotation.__name__}Enum"
        if issubclass(annotation, Model):
            imports.add(f"model/{annotation.__name__}Model")
            return f"{annotation.__name__}Model"

    raise UnsupportedType(model, field, annotation)


def _render_imports(imports: set[str], from_dir: str) -> str:
    if not imports:
        return ""
    lines = []
    for spec in sorted(imports):
        kind, name = spec.split("/")
        prefix = "." if kind == from_dir else f"../{kind}"
        lines.append(f"import {{ {name} }} from '{prefix}/{lower_camel(name)}';")
    return "\n".join(lines) + "\n\n"


def interface(model: type[Model]) -> tuple[str, set[str]]:
    """The TypeScript interface for a model."""
    imports: set[str] = set()
    lines = []
    for name, field in model.model_fields.items():
        alias = field.alias or name
        _, optional = _split_optional(field.annotation)
        rendered = ts_type(field.annotation, imports, model.__name__, name)
        marker = "?" if optional or not field.is_required() else ""
        lines.append(f"    {alias}{marker}: {rendered}")
    body = (
        f"export interface {model.__name__}Model "
        + "{\n"
        + ",\n".join(lines)
        + "\n}\n"
    )
    return _render_imports(imports, "model") + body, imports


def enum_source(enum: type[Enum]) -> str:
    """The TypeScript enum for a Python enum."""
    members = ",\n".join(f'    {e.name} = "{e.value}"' for e in enum)
    return f"export enum {enum.__name__}Enum " + "{\n" + members + "\n}\n"


def _literal(value: Any, indent: int, imports: set[str] | None = None) -> str:
    pad = " " * indent
    inner = " " * (indent + 4)

    # TypeScript will not accept a bare string where a string enum is declared,
    # so an enum value has to be written as the member it is.
    if isinstance(value, Enum):
        if imports is not None:
            imports.add(f"enum/{type(value).__name__}Enum")
        return f"{type(value).__name__}Enum.{value.name}"
    if isinstance(value, dict):
        if not value:
            return "{}"
        parts = [
            f'{inner}"{k}": {_literal(v, indent + 4, imports)}'
            for k, v in value.items()
        ]
        return "{\n" + ",\n".join(parts) + "\n" + pad + "}"
    if isinstance(value, list):
        if not value:
            return "[]"
        parts = [f"{inner}{_literal(v, indent + 4, imports)}" for v in value]
        return "[\n" + ",\n".join(parts) + "\n" + pad + "]"
    if value is None:
        return "undefined"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, (int, float)):
        return str(value)
    escaped = str(value).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{escaped}"'


def data_source(repo: Repository[Any]) -> str:
    """The TypeScript data file for a repository.

    Emitted either keyed by name or by position, depending on the repository's
    ``ts_keyed``. 3.0 decided this by whether a repository happened to have
    populated its list as well as its dictionary; here it is stated.
    """
    model = repo.model_class()
    name = model.__name__
    repo_name = type(repo).__name__
    imports = {f"model/{name}Model"}

    entries: list[tuple[str, Any]] = (
        [(f'"{key}"', item) for key, item in repo.items()]
        if repo.ts_keyed
        else [(str(index), item) for index, item in enumerate(repo.as_list)]
    )

    # Dumped in Python mode, not JSON mode, so enum values survive as members and
    # can be written as `TypeGenEnum.bOre` rather than a bare string.
    def payload(item: Any) -> Any:
        return item.model_dump(by_alias=True)

    # Any enum or nested model reachable from the interface must be imported here
    # too, because the literals reference them.
    _, nested = interface(model)
    imports |= nested

    key_type = "string" if repo.ts_keyed else "number"
    key_field = "id" if repo.ts_keyed else "index"

    # Rows are rendered first: writing an enum value adds an import, so the import
    # block cannot be emitted until every row has been seen.
    rows = [
        f"        new {name}Base({key}, "
        f"<{name}Model>{_literal(payload(item), 8, imports)})"
        for key, item in entries
    ]

    body = _render_imports(imports, "data")
    body += (
        f"export class {name}Base "
        + "{ "
        + f"constructor(public {key_field}: {key_type}, public data: {name}Model) "
        + "{ } }\n\n\n\n"
    )
    body += f"export const init{repo_name} = () => " + "{\n    return [    \n"
    body += ",\n".join(rows)
    body += "    \n]\n}\n"
    return body


def export_typescript(repos: list[Repository[Any]], root: Path) -> list[Path]:
    """Write interfaces, enums and data for a set of repositories.

    Returns:
        The paths written.
    """
    written: list[Path] = []
    models: dict[str, type[Model]] = {}
    enums: dict[str, type[Enum]] = {}

    def collect(model: type[Model]) -> None:
        if model.__name__ in models:
            return
        models[model.__name__] = model
        for field in model.model_fields.values():
            for referenced in _referenced_types(field.annotation):
                if issubclass(referenced, Model):
                    collect(referenced)
                elif issubclass(referenced, Enum):
                    enums[referenced.__name__] = referenced

    for repo in repos:
        collect(repo.model_class())

    for name, model in sorted(models.items()):
        source, _ = interface(model)
        written.append(
            _write(root / "ts/model" / f"{lower_camel(name)}Model.ts", source)
        )
    for name, enum in sorted(enums.items()):
        written.append(
            _write(root / "ts/enum" / f"{lower_camel(name)}Enum.ts", enum_source(enum))
        )
    for repo in repos:
        written.append(
            _write(root / "ts/data" / f"{type(repo).__name__}.ts", data_source(repo))
        )
    return written


def _referenced_types(annotation: Any) -> list[type]:
    """Every Model or Enum class mentioned anywhere in an annotation."""
    found: list[type] = []
    stack = [annotation]
    while stack:
        current = _strip_annotated(stack.pop())
        args = typing.get_args(current)
        if args:
            stack.extend(args)
            continue
        if isinstance(current, type) and issubclass(current, (Model, Enum)):
            found.append(current)
    return found


def _write(path: Path, source: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source, encoding="utf-8")
    return path
