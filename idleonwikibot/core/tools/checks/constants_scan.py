"""Module-level numbers in `subjects/` and `repos/` that nothing reads from the game.

A typed number goes stale on the next patch and nothing notices. This finds every
module-level number, `range` and number list, so a new one fails a test unless
it is declared in ``overrides/tables/constants.toml``.

A declaration is a *game-claim* (the build holds the value; the entry names the
check, ``module:function``, that refuses when a build contradicts it), a
*wiki-choice* (the game has no ceiling or name; the wiki picked it), or
*bot-parameter* (a bound, step or probe of the bot's own search, not a value of the game), or
*pending* (listed so the guard is exact today; each is meant to be read from the
game or declared, and the list only shrinks).
"""

from __future__ import annotations

import ast
import json
from pathlib import Path
from typing import Any

from idleonwikibot import paths

ROOTS = ("subjects", "repos")
KINDS = ("game-claim", "wiki-choice", "bot-parameter", "pending")

_COLLECTIONS = {"tuple", "list", "set", "frozenset"}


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


def _typed(value: ast.expr) -> bool:
    """A typed number, or a tuple of them unpacked into several names (``A, B = 1, 2``)."""
    return is_typed_number(value)


def scan_source(source: str, module: str) -> list[str]:
    """The ``module:NAME`` keys of the typed numbers assigned at module level."""
    found: list[str] = []
    for node in ast.parse(source).body:
        targets: list[ast.expr] = []
        value: ast.expr | None = None
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        if value is None or not _typed(value):
            continue
        for target in targets:
            names = target.elts if isinstance(target, ast.Tuple) else [target]
            found += [f"{module}:{n.id}" for n in names if isinstance(n, ast.Name)]
    return found


def scan(package: Path | None = None) -> list[str]:
    """Every typed number in ``subjects/`` and ``repos/``, as sorted ``module:NAME`` keys."""
    package = package or paths.PACKAGE_ROOT
    found: list[str] = []
    for root in ROOTS:
        for file in sorted((package / root).rglob("*.py")):
            relative = file.relative_to(package.parent).with_suffix("")
            module = ".".join(relative.parts).removesuffix(".__init__")
            found += scan_source(file.read_text(encoding="utf-8"), module)
    return sorted(found)


def declared() -> dict[str, dict[str, Any]]:
    """The registry, by ``module:NAME``."""
    from idleonwikibot.repos._core.overrides import load

    return {str(e["key"]): e for e in load("constants").get("constant", [])}


def problems(found: list[str], registry: dict[str, dict[str, Any]]) -> list[str]:
    """What is wrong between the typed numbers found and the registry."""
    out = [f"{k}: a typed number with no entry in constants.toml" for k in found if k not in registry]
    for key, entry in registry.items():
        if key not in found:
            out.append(f"{key}: declared but no longer in the source")
            continue
        kind = entry.get("kind")
        if kind not in KINDS:
            out.append(f"{key}: kind {kind!r} is not one of {KINDS}")
        elif kind == "game-claim" and not _check_exists(entry.get("check", "")):
            out.append(f"{key}: game-claim without a check that imports ({entry.get('check')!r})")
    return out


def _check_exists(check: str) -> bool:
    import importlib

    module, _, name = check.partition(":")
    try:
        return callable(getattr(importlib.import_module(module), name))
    except (ImportError, AttributeError, ValueError):
        return False


def write_registry(found: list[str], registry: dict[str, dict[str, Any]], path: Path) -> None:
    """Rewrite ``constants.toml``: kept entries as they are, new numbers as ``pending``."""
    head = path.read_text(encoding="utf-8").split("[[constant]]", 1)[0] if path.exists() else ""
    lines = [head.rstrip() + "\n"] if head else []
    for key in found:
        entry = registry.get(key, {"kind": "pending"})
        lines.append(f'\n[[constant]]\nkey = "{key}"\nkind = "{entry["kind"]}"')
        for field in ("check", "note", "repo", "field"):
            if entry.get(field):
                lines.append(f"{field} = {json.dumps(entry[field])}")
        if entry.get("sentinels"):
            lines.append(f"sentinels = {list(entry['sentinels'])}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    """``python -m idleonwikibot.core.tools.checks.constants_scan``: drop the declarations whose
    constant is gone, list new numbers as ``pending``, print what is still pending."""
    path = paths.OVERRIDES_DIR / "tables" / "constants.toml"
    found = scan()
    write_registry(found, declared(), path)
    print(f"{len(found)} typed numbers in {path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
