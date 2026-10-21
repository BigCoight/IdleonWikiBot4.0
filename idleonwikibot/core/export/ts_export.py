"""Generate the TypeScript that idleon.info consumes.

Three kinds of file, matching 3.0's layout::

    exported/<version>/ts/model/<name>Model.ts   interfaces
    exported/<version>/ts/enum/<name>Enum.ts     enums
    exported/<version>/ts/data/<RepoName>.ts     the data itself, as TS literals

**The model's own field annotations are read directly**, so ``list[str]`` stays
``string[]`` without a detour, and an annotation the emitter does not understand
is a loud failure rather than a silent ``any``. Round-tripping each pydantic model
through JSON Schema and walking the result reconstructs types that were just
thrown away.
"""

from __future__ import annotations

import types
import typing
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Annotated, Any

from pydantic import SerializeAsAny
from pydantic.fields import FieldInfo

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import GameText, TwoForms, writes_as_integer
from idleonwikibot.repos.base import Repository

#: The class the export ships so a consumer gets both forms of the game's text
#: and the rule that turns one into the other.
TEXT_CLASS = "GameText"

SCALARS: dict[Any, str] = {
    str: "string",
    int: "number",
    float: "number",
    bool: "boolean",
}


#: The `GameText` class, shipped with every export. It carries the rule that
#: turns the game's text into readable text, so a consumer derives the readable
#: form the same way this project does rather than being handed two strings
#: that can drift.
#:
#: It extends `String`, so `${text}`, `text.split(...)` and `text.length` all
#: work on the readable form. **`text === "..."` does not**, because the value
#: is an object; `text == "..."`, `text.text` and `String(text)` do.
TEXT_SOURCE = """
export class GameText extends String {
    /** The text as the game ships it, underscores and all. */
    readonly raw: string;

    constructor(raw: string) {
        super(GameText.shown(raw));
        this.raw = raw;
    }

    /** The readable form: underscores become spaces, and so does a `|` that
     *  is not the first character, which some descriptions use as a line
     *  break. */
    static shown(raw: string): string {
        let result = raw.split("_").join(" ");
        if (result.slice(0, 1) !== "|") {
            result = result.split("|").join(" ");
        }
        return result.trim();
    }

    /** The readable form, for a caller who would rather ask than coerce. */
    get text(): string {
        return this.valueOf();
    }

    toJSON(): string {
        return this.valueOf();
    }
}
"""


class UnsupportedType(TypeError):
    """A field annotation the TypeScript emitter has no rule for."""

    def __init__(self, model: str, field: str, annotation: Any) -> None:
        super().__init__(
            f"Cannot express {model}.{field} ({annotation!r}) in TypeScript. "
            f"Add a rule to export/ts_export.py."
        )


def lower_camel(name: str) -> str:
    return name[0].lower() + name[1:]


def union_name(model: type[Model]) -> str:
    """What the union of a model and its subclasses is called.

    ``AnyBaseItemModel``. It lives beside ``BaseItemModel`` rather than
    replacing it, because some rows really are plain base items and the base
    still needs an interface of its own.
    """
    return f"Any{model.__name__}Model"


def row_models(repo: Repository[Any]) -> list[type[Model]]:
    """The distinct model classes a repository actually produced, base first.

    Usually one. `SpecificItemRepo` builds twenty, chosen per row by
    ``typeGen``, and every one of them has fields the base does not -- so the
    export has to describe all twenty rather than assert them all as the base
    and hand `tsc` excess properties.
    """
    declared = repo.model_class()
    seen = {type(item) for item in repo.as_list}
    seen.add(declared)
    return [declared, *sorted(seen - {declared}, key=lambda m: m.__name__)]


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
    """Render one annotation as a TypeScript type, recording any imports needed.

    Raises:
        UnsupportedType: If nothing here maps the annotation. Deliberately not
            ``any``: a generated ``any`` compiles, looks like an answer, and is
            not one -- so an unmapped field stops the export instead.
    """
    # Asked of the annotation as written, because the marker is metadata that
    # stripping is about to throw away -- and what it marks is a `str`, so the
    # scalar table would answer `string` and quietly publish half the value.
    if _two_formed(annotation):
        imports.add(f"model/{TEXT_CLASS}")
        return TEXT_CLASS

    # Asked before stripping, for the same reason: the marker is metadata and
    # what it marks is the union's *root*, so the table below would answer with
    # the base and quietly publish a type narrower than the data.
    held = _any_shaped(annotation)
    if held is not None:
        imports.add(f"model/{held.__name__}Model|{union_name(held)}")
        return union_name(held)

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


def _with_metadata(field: FieldInfo) -> Any:
    """A field's annotation with its markers put back on.

    pydantic keeps the two apart, so a renderer asking only the annotation sees
    a bare `str` where the field is marked as something more particular.
    """
    if not field.metadata:
        return field.annotation
    return Annotated[(field.annotation, *field.metadata)]


#: What pydantic puts in a field's metadata for ``SerializeAsAny``. Taken from
#: the marker rather than named, because the public name is a parameterised
#: alias and an instance check cannot be written against one.
_ANY_MARKER = type(typing.get_args(SerializeAsAny[Model])[1])


def _descendants(model: type[Model]) -> list[type[Model]]:
    """Every model that inherits from this one, in name order.

    The fallback for a union's arms where the repository that builds them is
    not in the run -- ``export --only ItemRepo`` writes an item whose `specific`
    may be any of the twenty, and none of the twenty is in that export.
    """
    found: dict[str, type[Model]] = {}
    stack = list(model.__subclasses__())
    while stack:
        one = stack.pop()
        if one.__name__ in found:
            continue
        found[one.__name__] = one
        stack.extend(one.__subclasses__())
    return [found[name] for name in sorted(found)]


def _any_shaped(annotation: Any) -> type[Model] | None:
    """The model of a field the serialiser writes as whatever it actually holds.

    ``SerializeAsAny`` says the value may be any subclass of what is annotated,
    and the JSON then carries that subclass's fields. TypeScript has to say the
    same or it understates what it ships, so the field is typed as the union the
    base already declares -- `AnyBaseItemModel` rather than `BaseItemModel`.

    Looked for inside an optional as well as at the top, because the marker
    sits on the arm rather than on the union.
    """
    inside = typing.get_args(annotation) or ()
    for one in (annotation, *inside):
        if typing.get_origin(one) is not typing.Annotated:
            continue
        args = typing.get_args(one)
        if not any(isinstance(x, _ANY_MARKER) for x in args[1:]):
            continue
        if isinstance(args[0], type) and issubclass(args[0], Model):
            return args[0]
    return None


def _two_formed(annotation: Any) -> bool:
    """Whether this annotation is text the export carries in both forms."""
    return typing.get_origin(annotation) is typing.Annotated and any(
        isinstance(one, TwoForms) for one in typing.get_args(annotation)[1:]
    )


def _render_imports(imports: set[str], from_dir: str) -> str:
    """The import block, one line per file.

    A spec is ``kind/File`` where the symbol is the file's own name, or
    ``kind/File|Symbol`` where it is not -- which is how a union declared beside
    a base interface is asked for, since `AnyBaseItemModel` lives in
    ``baseItemModel.ts``. Grouped by file, so asking for both the interface and
    its union is one import line rather than two from the same module.
    """
    if not imports:
        return ""
    wanted: dict[tuple[str, str], set[str]] = {}
    for spec in imports:
        kind, _, rest = spec.partition("/")
        file, _, symbol = rest.partition("|")
        wanted.setdefault((kind, file), set()).add(symbol or file)
    lines = []
    for (kind, file), symbols in sorted(wanted.items()):
        prefix = "." if kind == from_dir else f"../{kind}"
        names = ", ".join(sorted(symbols))
        lines.append(f"import {{ {names} }} from '{prefix}/{lower_camel(file)}';")
    return "\n".join(lines) + "\n\n"


def _interface_body(model: type[Model], imports: set[str]) -> str:
    """The interface declaration, recording the imports it needs as it goes."""
    lines = []
    for name, field in model.model_fields.items():
        alias = field.alias or name
        _, optional = _split_optional(field.annotation)
        # pydantic keeps a field's annotation and its metadata apart, so the
        # markers that say how to render a type have to be put back before the
        # renderer is asked. Nested annotations -- `list[DisplayText]` -- arrive
        # with theirs intact and go through the same rule.
        rendered = ts_type(
            _with_metadata(field), imports, model.__name__, name
        )
        marker = "?" if optional or not field.is_required() else ""
        lines.append(f"    {alias}{marker}: {rendered}")
    return (
        f"export interface {model.__name__}Model "
        + "{\n"
        + ",\n".join(lines)
        + "\n}\n"
    )


def interface(model: type[Model]) -> tuple[str, set[str]]:
    """The TypeScript interface for a model, and the imports it needs."""
    imports: set[str] = set()
    body = _interface_body(model, imports)
    return _render_imports(imports, "model") + body, imports


def model_source(
    model: type[Model], union_members: list[type[Model]] | None = None
) -> str:
    """One model file: the interface, plus a union if its repository needs one.

    A repository that builds more than one kind of row gets
    ``export type AnyBaseItemModel = ArmourItemModel | ...`` beside the base
    interface, so a consumer importing the base gets the union with it. The
    members are standalone interfaces rather than an ``extends`` chain:
    pydantic already flattened the inheritance when it resolved the fields, and
    repeating it in TypeScript would only add a way for the two to disagree.

    Both halves' imports are gathered into one block at the top, which is where
    a reader expects them.
    """
    imports: set[str] = set()
    body = _interface_body(model, imports)
    # A model holding itself (a test's `all`, `not`) names its own interface,
    # which its own file declares.
    imports.discard(f"model/{model.__name__}Model")
    if union_members:
        imports |= {
            f"model/{member.__name__}Model"
            for member in union_members
            if member is not model
        }
        arms = " | ".join(f"{member.__name__}Model" for member in union_members)
        body += f"\nexport type {union_name(model)} = {arms};\n"
    return _render_imports(imports, "model") + body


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
    # Before the string branch below, and before `dict`/`list`, because the raw
    # form is the argument: writing the readable form would hand the consumer a
    # class that derives it a second time from text it has already lost.
    if isinstance(value, GameText):
        if imports is not None:
            imports.add(f"model/{TEXT_CLASS}")
        return f"new {TEXT_CLASS}({_literal(value.raw, indent)})"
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
    if writes_as_integer(value):
        return str(int(value))
    if isinstance(value, (int, float)):
        return str(value)
    escaped = str(value).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{escaped}"'


def data_source(repo: Repository[Any]) -> str:
    """The TypeScript data file for a repository.

    Emitted either keyed by name or by position, depending on the repository's
    ``ts_keyed``, which is stated rather than decided by whether a repository
    happens to have populated its list as well as its dictionary.
    """
    model = repo.model_class()
    name = model.__name__
    repo_name = type(repo).__name__
    members = row_models(repo)
    mixed = len(members) > 1
    declared = union_name(model) if mixed else f"{name}Model"
    imports = {f"model/{member.__name__}Model" for member in members}

    entries: list[tuple[str, Any]] = (
        [(f'"{key}"', item) for key, item in repo.items()]
        if repo.ts_keyed
        else [(str(index), item) for index, item in enumerate(repo.as_list)]
    )

    # Dumped in Python mode, not JSON mode, so enum values survive as members and
    # can be written as `TypeGenEnum.bOre` rather than a bare string.
    def payload(item: Any) -> Any:
        return item.model_dump(by_alias=True)

    # Any enum or nested model reachable from an interface must be imported here
    # too, because the literals reference them.
    for member in members:
        _, nested = interface(member)
        imports |= nested

    key_type = "string" if repo.ts_keyed else "number"
    key_field = "id" if repo.ts_keyed else "index"

    # Rows are rendered first: writing an enum value adds an import, so the import
    # block cannot be emitted until every row has been seen.
    # Each row is asserted as the model it actually is. Asserting a weapon as
    # the base would make `reach` an excess property and `tsc` would reject the
    # file -- which is the whole reason the union exists.
    rows = [
        f"        new {name}Base({key}, "
        f"<{type(item).__name__}Model>{_literal(payload(item), 8, imports)})"
        for key, item in entries
    ]

    body = _render_imports(imports, "data")
    body += (
        f"export class {name}Base "
        + "{ "
        + f"constructor(public {key_field}: {key_type}, public data: {declared}) "
        + "{ } }\n\n\n\n"
    )
    body += f"export const init{repo_name} = () => " + "{\n    return [    \n"
    body += ",\n".join(rows)
    body += "    \n]\n}\n"
    return body


@dataclass(frozen=True)
class TsPlan:
    """What the TypeScript files need of one built repository, as plain values.

    Carried instead of the repository so a worker process can build it and send
    back only this, and a stored export can supply it without building anything.
    """

    name: str
    #: The declared row model, then every other model the rows actually are.
    models: tuple[type[Model], ...]
    #: The repository's ``data/<name>.ts`` source.
    data: str


def ts_plan(repo: Repository[Any]) -> TsPlan:
    return TsPlan(type(repo).__name__, tuple(row_models(repo)), data_source(repo))


def export_typescript(repos: list[Repository[Any]], root: Path) -> list[Path]:
    """Write interfaces, enums and data for a set of repositories.

    Returns:
        The paths written.
    """
    return write_typescript([ts_plan(repo) for repo in repos], root)


def write_typescript(plans: list[TsPlan], root: Path) -> list[Path]:
    """Write interfaces, enums and data from each repository's :class:`TsPlan`."""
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

    # Which base models need a union declaration alongside their interface,
    # because their repository builds more than one kind of row.
    unions: dict[str, list[type[Model]]] = {}
    for plan in plans:
        members = list(plan.models)
        for member in members:
            collect(member)
        if len(members) > 1:
            unions[members[0].__name__] = members

    # A field the serialiser writes as whatever it holds may hold any subclass,
    # so the base's union has to exist wherever that field is written -- and in
    # a run narrowed to one repository, the repository that builds the
    # subclasses is not there to say what they are. What a repository actually
    # built is the better answer and keeps the entry it already made; the class
    # tree is the fallback, and its members are collected so their interfaces
    # are written beside the union that names them.
    for model in list(models.values()):
        for field in model.model_fields.values():
            held = _any_shaped(_with_metadata(field))
            if held is None or held.__name__ in unions:
                continue
            members = [held, *_descendants(held)]
            for member in members:
                collect(member)
            unions[held.__name__] = members

    written.append(
        _write(root / "ts/model" / f"{lower_camel(TEXT_CLASS)}.ts", TEXT_SOURCE)
    )
    for name, model in sorted(models.items()):
        written.append(
            _write(
                root / "ts/model" / f"{lower_camel(name)}Model.ts",
                model_source(model, unions.get(name)),
            )
        )
    for name, enum in sorted(enums.items()):
        written.append(
            _write(root / "ts/enum" / f"{lower_camel(name)}Enum.ts", enum_source(enum))
        )
    for plan in plans:
        written.append(_write(root / "ts/data" / f"{plan.name}.ts", plan.data))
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
