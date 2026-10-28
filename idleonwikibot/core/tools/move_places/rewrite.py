"""Moving modules and rewriting every name of their paths.

A module's path is named as a dotted module (imports, function-local imports, patch
strings, the constants' ``module:NAME`` keys, the reads trace) and as a file path (tests reading
source, the manual). Both are rewritten whole: ``idleonwikibot.repos.world5.x`` and
``repos/world5/x.py``, never a longer name they begin. ``from <package> import <module>``
of a moved module is split into one import per new package.
"""

from __future__ import annotations

import ast
import re
import shutil
import subprocess
from collections.abc import Iterable, Mapping
from pathlib import Path

from idleonwikibot.core.tools.move_places.plan import CORE, LAYERS, Move

#: The folders and files outside the package whose module paths are rewritten.
REWRITTEN = ("tests", "docs", "CLAUDE.md", ".claude/rules", ".claude/standards")
SUFFIXES = (".py", ".toml", ".md", ".json")


def module_map(moves: Iterable[Move], root: Path) -> dict[str, str]:
    """Old dotted module -> new, a moved package's modules each listed."""
    found: dict[str, str] = {}
    for one in moves:
        old, new = root / one.old, root / one.new
        pairs = [(old, new)]
        if one.package:
            pairs += [(path, new / path.relative_to(old)) for path in old.rglob("*.py") if "__pycache__" not in path.parts]
        for before, after in pairs:
            found[_dotted(before.relative_to(root))] = _dotted(after.relative_to(root))
    return found


def _dotted(path: Path) -> str:
    parts = path.with_suffix("").parts
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def _alternation(names: Iterable[str]) -> str:
    return "|".join(re.escape(one) for one in sorted(names, key=len, reverse=True))


def _split_from_imports(text: str, mapping: Mapping[str, str]) -> str:
    """``from <pkg> import <module>, ...`` naming a moved module, one import per new package."""
    nodes = [
        node for node in ast.walk(ast.parse(text))
        if isinstance(node, ast.ImportFrom) and node.module and not node.level
        and any(f"{node.module}.{alias.name}" in mapping for alias in node.names)
    ]
    lines = text.splitlines(keepends=True)
    for node in sorted(nodes, key=lambda one: one.lineno, reverse=True):
        end = node.end_lineno or node.lineno
        newline = "\r\n" if lines[end - 1].endswith("\r\n") else "\n"
        indent = " " * node.col_offset
        groups: dict[str, list[str]] = {}
        module = node.module or ""
        for alias in node.names:
            moved = mapping.get(f"{node.module}.{alias.name}")
            package, _, name = moved.rpartition(".") if moved else (module, "", alias.name)
            groups.setdefault(package, []).append(name + (f" as {alias.asname}" if alias.asname else ""))
        lines[node.lineno - 1 : end] = [f"{indent}from {pkg} import {', '.join(names)}{newline}" for pkg, names in groups.items()]
    return "".join(lines)


def rewrite_text(text: str, mapping: Mapping[str, str], *, python: bool = False) -> str:
    """``text`` with every moved module named by its new path, dotted or as a file path."""
    if not mapping:
        return text
    if python:
        text = _split_from_imports(text, mapping)
    dotted = re.compile(rf"(?<![\w.])({_alternation(mapping)})(?!\w)")
    text = dotted.sub(lambda m: mapping[m.group(1)], text)
    slashed = {old.replace(".", "/").partition("/")[2]: new.replace(".", "/").partition("/")[2] for old, new in mapping.items()}
    path = re.compile(rf"(?<![\w.])({_alternation(slashed)})(?=\.py\b|/)")
    return path.sub(lambda m: slashed[m.group(1)], text)


def _read(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as handle:
        return handle.read()


def _write(path: Path, text: str) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def _git_mv(old: Path, new: Path, checkout: Path) -> None:
    new.parent.mkdir(parents=True, exist_ok=True)
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", str(old)], cwd=checkout, capture_output=True).returncode == 0
    if tracked:
        subprocess.run(["git", "mv", str(old), str(new)], cwd=checkout, check=True)
    else:
        shutil.move(old, new)


def _packages(moves: Iterable[Move], root: Path) -> None:
    """An ``__init__.py`` naming its place in each new folder; an old package left with
    nothing but its ``__init__.py`` removed."""
    for one in moves:
        new = root / one.new
        layer_root = root / Path(one.new).parts[0] / Path(one.new).parts[1]
        folder = new.parent
        while folder != layer_root:
            init = folder / "__init__.py"
            if not init.exists():
                inside = folder.relative_to(layer_root).as_posix()
                said = "What no one place owns." if inside.split("/")[0] == CORE else f"{one.title or inside}."
                _write(init, f'"""{_layer_word(layer_root.name)}: {said}"""\n')
            folder = folder.parent
    for one in moves:
        old = (root / one.old).parent
        while old.name not in LAYERS and old.exists():
            left = [p for p in old.iterdir() if p.name not in {"__init__.py", "__pycache__"}]
            if left:
                break
            subprocess.run(["git", "rm", "-q", "-r", "--cached", "--ignore-unmatch", str(old)], cwd=root, check=True)
            shutil.rmtree(old)
            old = old.parent


def _layer_word(layer: str) -> str:
    return {"repos": "Repositories", "models": "Models", "subjects": "Subjects", "facts": "Facts"}[layer]


def apply(moves: list[Move], root: Path) -> list[Path]:
    """Move each module and rewrite every file naming one; returns the files rewritten.

    ``root`` is the checkout (the package's parent)."""
    mapping = module_map(moves, root)
    for one in moves:
        _git_mv(root / one.old, root / one.new, root)
    _packages(moves, root)
    return rewrite_files(mapping, [root / "idleonwikibot", *(root / one for one in REWRITTEN)])


def rewrite_files(mapping: Mapping[str, str], folders: Iterable[Path]) -> list[Path]:
    """Rewrite every text file under ``folders`` that names a moved module."""
    changed = []
    for folder in folders:
        for path in sorted(folder.rglob("*")) if folder.is_dir() else [folder]:
            if path.suffix not in SUFFIXES or "__pycache__" in path.parts or not path.is_file():
                continue
            text = _read(path)
            new = rewrite_text(text, mapping, python=path.suffix == ".py")
            if new != text:
                _write(path, new)
                changed.append(path)
    return changed


def _current(root: Path) -> set[str]:
    """Every module and package of the moving layers, dotted."""
    found = set()
    for layer in LAYERS:
        for path in (root / "idleonwikibot" / layer).rglob("*.py"):
            if "__pycache__" not in path.parts:
                found.add(_dotted(path.relative_to(root)))
    return found


def moved_to(name: str, current: set[str]) -> str | None:
    """Where a module path that no longer exists went: the one current module ending in
    the shortest unique tail of its path (``subjects.caverns.page`` -> ``...the_caverns.page``
    by ``caverns.page`` when ``page`` alone is ambiguous), or under ``_core``."""
    if name in current:
        return name
    top, layer, *rest = name.split(".")
    core = ".".join([top, layer, CORE, *rest])
    if core in current:
        return core
    for size in range(1, len(rest) + 1):
        tail = "." + ".".join(rest[-size:])
        hits = [one for one in current if one.startswith(f"{top}.{layer}.") and one.endswith(tail)]
        if len(hits) == 1:
            return hits[0]
    return None


def rewrite_reads(path: Path, root: Path) -> list[str]:
    """Rewrite a reads trace's module paths to where each module now is; returns the
    paths it could not place, left as they were."""
    current, lost = _current(root), []
    text = _read(path)

    def placed(match: re.Match[str]) -> str:
        found = moved_to(match.group(0), current)
        if found is None:
            lost.append(match.group(0))
        return found or match.group(0)

    _write(path, re.sub(r"idleonwikibot\.(?:repos|models|subjects)(?:\.\w+)+", placed, text))
    return lost
