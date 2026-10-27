"""Typed numbers in the package that nothing reads from the game.

A typed number goes stale on the next patch and nothing notices. Every module-level number,
``range`` and number list in the package is one of the declarations of
``overrides/constants/__init__.py`` (a game claim with its check, a section column, a bot
parameter or wiki choice with why, or pending), or it fails ``tests/test_constants_guard.py``.

Inline numbers (other than 0, 1, -1, 2 and 100) are counted by kind: a *code anchor* is an
argument of a shape over the game's code (``facts/shapes``), a *section column* a model's
``at(n)``, ``column(n)`` or ``held(...)``, and every other one a *value*, which is to be read or named. The values per layer
only shrink.
"""

from __future__ import annotations

import ast
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.overrides.constants import KINDS, Check

#: Where game claims live: one file per place.
CONSTANTS = "idleonwikibot.overrides.constants"
#: Numbers too plain to name: none, one, its negation, a pair, a percentage's whole.
PLAIN = frozenset({0, 1, -1, 2, 100})
#: The calls a model declares a section column with (``models/_core/columns.py``; ``at`` is ``column``).
COLUMN_CALLS = frozenset({"at", "column", "held"})

_COLLECTIONS = {"tuple", "list", "set", "frozenset"}


@dataclass(frozen=True)
class Declared:
    """One declaration: its kind and what it says about itself."""

    kind: str
    why: str = ""
    check: str = ""
    repo: str = ""
    field: str = ""
    sentinels: tuple[float, ...] = ()


@dataclass
class Found:
    """What one module holds: its undeclared typed numbers and its declarations."""

    undeclared: list[str] = field(default_factory=list)
    declared: dict[str, Declared] = field(default_factory=dict)


def _number(node: ast.expr) -> bool:
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        return _number(node.operand)
    return (
        isinstance(node, ast.Constant)
        and isinstance(node.value, (int, float))
        and not isinstance(node.value, bool)
    )


def is_typed_number(node: ast.expr) -> bool:
    """A number, a ``range`` of numbers, or a collection of two or more numbers."""
    if _number(node):
        return True
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        if node.func.id == "range":
            return bool(node.args) and all(_number(a) for a in node.args)
        if node.func.id in _COLLECTIONS and len(node.args) == 1:
            return is_typed_number(node.args[0])
        return False
    if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
        return len(node.elts) >= 2 and all(_number(e) for e in node.elts)
    return False


def _declaring(node: ast.expr) -> str | None:
    """The declaring call's name, where ``node`` is one."""
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in KINDS:
        return node.func.id
    return None


def _declared(call: ast.Call) -> Declared:
    said = {k.arg: k.value for k in call.keywords if k.arg}
    check = said.get("check")
    sentinels = said.get("sentinels")
    return Declared(
        kind=KINDS[_declaring(call) or ""],
        why=ast.literal_eval(said["why"]) if "why" in said else "",
        check=check.attr if isinstance(check, ast.Attribute) else "",
        repo=ast.literal_eval(said["repo"]) if "repo" in said else "",
        field=ast.literal_eval(said["field"]) if "field" in said else "",
        sentinels=tuple(ast.literal_eval(sentinels)) if sentinels is not None else (),
    )


def _assignments(tree: ast.Module) -> Iterator[tuple[list[str], ast.expr]]:
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        else:
            continue
        for target in targets:
            names = target.elts if isinstance(target, ast.Tuple) else [target]
            yield [n.id for n in names if isinstance(n, ast.Name)], value


def read_source(source: str, module: str, tree: ast.Module | None = None) -> Found:
    """The module-level typed numbers of ``source`` with no declaration, and its declarations."""
    found = Found()
    for names, value in _assignments(tree or ast.parse(source)):
        if isinstance(value, ast.Call) and _declaring(value):
            found.declared |= {f"{module}:{name}": _declared(value) for name in names}
        elif is_typed_number(value):
            found.undeclared += [f"{module}:{name}" for name in names]
    return found


def scan_source(source: str, module: str) -> list[str]:
    """The ``module:NAME`` keys of the typed numbers assigned at module level with no declaration."""
    return read_source(source, module).undeclared


def _modules(package: Path) -> Iterator[tuple[str, Path]]:
    for file in sorted(package.rglob("*.py")):
        relative = file.relative_to(package.parent).with_suffix("")
        yield ".".join(relative.parts).removesuffix(".__init__"), file


@cache
def _per_module(package: Path) -> tuple[tuple[str, Found, Counter[str]], ...]:
    """Each module's declarations and inline kinds, from one parse of it."""
    shapes = _shape_names(package)
    rows = []
    for module, file in _modules(package):
        source = file.read_text(encoding="utf-8")
        tree = ast.parse(source)
        rows.append((module, read_source(source, module, tree), inline_kinds(tree, shapes)))
    return tuple(rows)


def _read(package: Path) -> tuple[Found, ...]:
    return tuple(found for _module, found, _kinds in _per_module(package))


def scan(package: Path | None = None) -> list[str]:
    """Every module-level typed number in the package with no declaration, as sorted keys."""
    return sorted(key for one in _read(package or paths.PACKAGE_ROOT) for key in one.undeclared)


def declared(package: Path | None = None) -> dict[str, Declared]:
    """Every declaration in the package, by ``module:NAME``."""
    return {key: entry for one in _read(package or paths.PACKAGE_ROOT) for key, entry in one.declared.items()}


def problems(found: list[str], registry: dict[str, Declared]) -> list[str]:
    """What is wrong with the typed numbers found and the declarations."""
    out = [f"{key}: a typed number with no declaration (overrides/constants)" for key in found]
    for key, entry in registry.items():
        if entry.kind == "game-claim":
            if entry.check not in {one.name for one in Check}:
                out.append(f"{key}: a game claim without a Check")
            if not key.startswith(CONSTANTS + "."):
                out.append(f"{key}: a game claim lives in its place's file under overrides/constants")
            if entry.check == Check.SENTINEL.name and not (entry.repo and entry.field and entry.sentinels):
                out.append(f"{key}: a sentinel claim names its repo, field and sentinels")
        elif entry.kind in ("bot-parameter", "wiki-choice") and not entry.why.strip():
            out.append(f"{key}: a {entry.kind} says why")
    return out


@cache
def _shape_names(package: Path) -> frozenset[str]:
    """The public classes and functions of ``facts/shapes``: a literal in their call is an anchor."""
    names: set[str] = set()
    for file in (package / "facts" / "shapes").rglob("*.py"):
        for node in ast.parse(file.read_text(encoding="utf-8")).body:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and not node.name.startswith("_"):
                names.add(node.name)
    return frozenset(names)


def _called(node: ast.AST) -> str:
    if isinstance(node, ast.Call):
        return node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
    return ""


def inline_kinds(tree: ast.Module, shapes: frozenset[str]) -> Counter[str]:
    """The inline numbers of ``tree`` outside module-level declarations, by kind."""
    out: Counter[str] = Counter()

    def walk(node: ast.AST, calls: tuple[str, ...]) -> None:
        if isinstance(node, (ast.Constant, ast.UnaryOp)) and _number(node):
            if ast.literal_eval(node) not in PLAIN:
                kind = ("code-anchor" if any(c in shapes for c in calls)
                        else "column" if calls and calls[-1] in COLUMN_CALLS else "value")
                out[kind] += 1
            return
        name = _called(node)
        for child in ast.iter_child_nodes(node):
            walk(child, (*calls, name) if name else calls)

    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None and (
                _declaring(node.value) or is_typed_number(node.value)):
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        walk(node, ())
    return out


def layer_of(module: str) -> str:
    """``core/wiki`` for a module of ``core``'s packages, else the package's top folder."""
    parts = module.split(".")[1:]
    return "/".join(parts[:2]) if parts and parts[0] == "core" and len(parts) > 2 else parts[0] if len(parts) > 1 else ""


def inline_counts(package: Path | None = None) -> dict[str, Counter[str]]:
    """Inline numbers per layer, by kind (``inline value``, ``inline column``, ``inline code-anchor``)."""
    package = package or paths.PACKAGE_ROOT
    out: dict[str, Counter[str]] = {}
    for module, _found, kinds in _per_module(package):
        out.setdefault(layer_of(module), Counter()).update({f"inline {kind}": n for kind, n in kinds.items()})
    return out


def counts(package: Path | None = None) -> dict[str, Counter[str]]:
    """Per layer: the module-level declarations by kind, ``undeclared``, and the inline kinds."""
    package = package or paths.PACKAGE_ROOT
    out = inline_counts(package)
    for key, entry in declared(package).items():
        out.setdefault(layer_of(key.split(":")[0]), Counter())[entry.kind] += 1
    for key in scan(package):
        out.setdefault(layer_of(key.split(":")[0]), Counter())["undeclared"] += 1
    return out


def main() -> int:
    """``python -m idleonwikibot.core.tools.checks.constants_scan``: the counts per layer and kind."""
    found = counts()
    kinds = sorted({kind for one in found.values() for kind in one})
    print("layer".ljust(16) + "".join(kind.rjust(20) for kind in kinds))
    for layer in sorted(found):
        print(layer.ljust(16) + "".join(str(found[layer][kind]).rjust(20) for kind in kinds))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
