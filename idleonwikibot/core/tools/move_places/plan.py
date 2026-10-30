"""Where each repository, model and subject module belongs: ``<layer>/<area>/<system>/``.

A place's folder is ``places.folder`` in snake case (``World 5/The Caverns/The Bell`` ->
``world_5/the_caverns/the_bell``; a system named as its area is the area's folder).

- A repository module sits at the place of the repositories it defines.
- A model module sits at the place of the repositories whose ``Repository[Model]``
  names one of its models; several places -> their deepest shared folder.
- A subject module sits at its subject's declared place (``Place(ALL_SYSTEMS)`` ->
  ``all_systems``); a package holding a subject moves whole, under its own name.
- A fact module sits at the place its facts declare (``Fact(place=...)``; a fact naming
  several sits in their deepest shared folder). The shapes library (``facts/shapes``)
  stays; a reader in ``facts/shapes/one`` follows the facts importing it, as ``<name>_reader``.
- A module of facts declaring no fact that ``core`` imports sits in ``facts/_core``.
- A module none of these place sits at the deepest shared folder of the modules
  importing it (models count repositories as importers); with none, in ``_core``
  under its path in the layer (``repos/<package>/base.py`` -> ``repos/_core/<package>/base.py``).
  A package none of whose modules is placed moves whole to ``_core``.
- **No folder for one module**: a folder that would hold a single module (beside its ``__init__.py``, with no
  sub-folder) is folded into its parent, the module keeping its name, in every layer; a fold that would meet a
  module of the same name there is not made. :func:`plan` folds unless told not to; :func:`folds` lists the folds
  still to make.
"""

from __future__ import annotations

import ast
import sys
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.paths import PACKAGE_ROOT
from idleonwikibot.repos._core.places import folder_path, snake

#: The layers that move, each a folder of the package.
LAYERS = ("repos", "models", "subjects", "facts")
#: The folder of a layer's modules no one place owns.
CORE = "_core"
#: The folder of a subject about many systems.
ALL_SYSTEMS_FOLDER = "all_systems"
#: Whose imports place a module of each layer that nothing else places.
IMPORTERS = {"repos": ("repos",), "models": ("models", "repos"), "subjects": ("subjects",), "facts": ("facts",)}
#: The fact shapes library: it stays, but for the one-fact readers in ``SINGLE_USE``.
SHAPES = "shapes"
SINGLE_USE = "one"
#: A place's generated index of its repositories (``library``): it stays in its system's folder.
INDEX = "index.py"
#: What a one-fact reader is named beside its fact: ``boss_rules`` -> ``boss_rules_reader``.
READER = "_reader"


class PlanError(ValueError):
    """Two modules bound for one path, a package file that holds code, or a fact
    module whose facts declare different places."""


def shared_folder(folders: Iterable[str]) -> str:
    """The deepest folder every one of ``folders`` sits in; ``""`` when they share none."""
    split = [one.split("/") for one in folders]
    common: list[str] = []
    for parts in zip(*split, strict=False):
        if len(set(parts)) != 1:
            break
        common.append(parts[0])
    return "/".join(common) if split else ""


def dotted(path: Path, root: Path = PACKAGE_ROOT) -> str:
    """``.../idleonwikibot/repos/world5/x.py`` -> ``idleonwikibot.repos.world5.x``."""
    parts = path.relative_to(root.parent).with_suffix("").parts
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


@dataclass(frozen=True)
class Move:
    """One module or package and the path it goes to, both relative to the package's parent."""

    old: str
    new: str
    package: bool = False
    #: Each new folder's place, for its ``__init__`` docstring: ``world_5/the_caverns`` -> ``World 5/The Caverns``.
    title: str = ""


def _files(layer: str, root: Path) -> list[Path]:
    return sorted(p for p in (root / layer).rglob("*.py") if "__pycache__" not in p.parts)


def _imports(path: Path, name: str) -> set[str]:
    """Every module a file imports, function-local imports and ``from pkg import module`` included."""
    found: set[str] = set()
    package = name if path.name == "__init__.py" else name.rpartition(".")[0]
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Import):
            found |= {alias.name for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                anchor = package.split(".")[: len(package.split(".")) - node.level + 1]
                base = ".".join([*anchor, *([base] if base else [])])
            found.add(base)
            found |= {f"{base}.{alias.name}" for alias in node.names}
    return found


def _fact_folders() -> dict[str, str]:
    """Each fact module's folder: the one its facts' declared places share.

    Raises:
        PlanError: If a module's facts declare different places, or one fact's
            places share no folder.
    """
    import importlib

    from idleonwikibot.core.extract.facts import Fact
    from idleonwikibot.repos._core.places import resolve

    found: dict[str, str] = {}
    for path in _files("facts", PACKAGE_ROOT):
        if path.relative_to(PACKAGE_ROOT / "facts").parts[0] == SHAPES:
            continue
        name = dotted(path)
        declared = [node.targets[0].id for node in ast.parse(path.read_bytes()).body
                    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                    and isinstance(node.value, ast.Call)]
        module = importlib.import_module(name)
        folders = set()
        for value in (vars(module).get(one) for one in declared):
            if isinstance(value, Fact):
                places = value.place if isinstance(value.place, tuple) else (value.place,)
                folder = shared_folder(folder_path(resolve(one).folder) for one in places)
                if not folder:
                    raise PlanError(f"{value.name}'s places share no folder: {places}")
                folders.add(folder)
        if len(folders) > 1:
            raise PlanError(f"{name} declares facts at {sorted(folders)}: one module per place")
        if folders:
            found[name] = folders.pop()
    return found


def _owned() -> tuple[dict[str, set[str]], dict[str, str]]:
    """Each module's place folders from what it declares, and each folder's place title."""
    from idleonwikibot.core.wiki.data_pages import BUILDERS, declared
    from idleonwikibot.repos._core.places import ALL_SYSTEMS, folder_of, resolve
    from idleonwikibot.repos._core.registry import all_repositories

    owned: dict[str, set[str]] = defaultdict(set)
    titles: dict[str, str] = {ALL_SYSTEMS_FOLDER: ALL_SYSTEMS}

    def add(module: str, folder: str) -> None:
        path = folder_path(folder)
        owned[module].add(path)
        parts, snaked = folder.split("/"), path.split("/")
        for depth in range(1, len(parts) + 1):
            titles["/".join(snaked[:depth])] = " / ".join(parts[:depth])

    for repository in all_repositories():
        add(repository.__module__, folder_of(repository))
        try:
            add(repository.model_class().__module__, folder_of(repository))
        except TypeError:
            continue
    for module, folder in _fact_folders().items():
        owned[module].add(folder)
    subjects = [(one.__module__, one.place) for one in declared()]
    subjects += [(build.__module__, getattr(sys.modules[build.__module__], "PLACE", None)) for build in BUILDERS]
    for module, place in subjects:
        if place is None:
            raise PlanError(f"{module} declares no place")
        if place.system == ALL_SYSTEMS:
            owned[module].add(ALL_SYSTEMS_FOLDER)
        else:
            add(module, resolve(place).folder)
    return owned, titles


def _placed(root: Path) -> tuple[dict[str, str], dict[str, Path], dict[str, str]]:
    """Each module's folder (``""`` for ``_core``), each module's file, and the folders' titles."""
    owned, titles = _owned()
    files = {dotted(path, root): path for layer in LAYERS for path in _files(layer, root)}
    layer_of = {name: name.split(".")[1] for name in files}
    folder = {name: shared_folder(owned[name]) for name in files if owned.get(name)}
    imported_by: dict[str, set[str]] = defaultdict(set)
    for name, path in files.items():
        for one in _imports(path, name):
            if one in files and one != name and layer_of[name] in IMPORTERS[layer_of[one]]:
                imported_by[one].add(name)
    # The machinery of facts (the registry, the rules model): a module declaring no fact that
    # core reads sits in facts/_core, whichever facts import it.
    machinery = {one for core in _files("core", root) for one in _imports(core, dotted(core, root))
                 if layer_of.get(one) == "facts" and one not in folder}
    folder.update(dict.fromkeys(machinery, ""))
    changed = True
    while changed:
        changed = False
        for name in files:
            if name in folder:
                continue
            importers = [folder[one] for one in imported_by[name] if one in folder]
            if importers and imported_by[name] <= set(folder):
                folder[name] = shared_folder(importers)
                changed = True
    for name in files:
        folder.setdefault(name, "")
    return folder, files, titles


def _has_code(init: Path) -> bool:
    """Whether a package's ``__init__.py`` holds more than its docstring."""
    body = ast.parse(init.read_bytes()).body
    return any(not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)) for node in body)


def _units(layer: str, root: Path, folder: dict[str, str]) -> list[tuple[Path, str, str]]:
    """``(path, its name in its new folder, folder)`` for each file or package moved as one.

    What sits in ``_core`` with no place stays. A package moves whole to ``_core``
    when none of its modules is placed; otherwise it
    is dissolved into its modules, and an ``__init__.py`` holding code becomes
    ``<package>.py`` beside them."""
    found: list[tuple[Path, str, str]] = []

    def walk(directory: Path) -> None:
        for path in sorted(directory.iterdir()):
            parts = path.relative_to(root / layer).parts
            in_core = parts[0] == CORE
            if layer == "facts" and parts[0] == SHAPES:
                if path.is_dir() and (path / "__init__.py").exists():
                    walk(path)
                elif path.suffix == ".py" and parts[1:2] == (SINGLE_USE,) and folder[dotted(path, root)]:
                    found.append((path, f"{path.stem}{READER}.py", folder[dotted(path, root)]))
                continue
            if path.is_dir() and (path / "__init__.py").exists():
                inside = [folder[dotted(one, root)] for one in path.rglob("*.py") if "__pycache__" not in one.parts]
                if not any(inside):
                    if not in_core:
                        found.append((path, path.name, ""))
                    continue
                if _has_code(path / "__init__.py"):
                    found.append((path / "__init__.py", f"{path.name}.py", folder[dotted(path, root)]))
                walk(path)
            elif path.suffix == ".py" and path.name != "__init__.py":
                place = folder[dotted(path, root)]
                if place or not in_core:
                    found.append((path, path.name, place))

    walk(root / layer)
    return found


def _targets(root: Path, folder: dict[str, str]) -> dict[Path, Path]:
    """Each unit's new path. A ``_core`` module sits flat in ``_core`` unless another
    ``_core`` module has its name; then both keep their path in the layer."""
    targets: dict[Path, Path] = {}
    core: dict[Path, list[Path]] = defaultdict(list)
    for layer in LAYERS:
        for path, name, place in _units(layer, root, folder):
            if place:
                targets[path] = root / layer / place / name
            else:
                core[root / layer / CORE / name].append(path)
    for flat, paths in core.items():
        for path in paths:
            layer_root = root / path.relative_to(root).parts[0]
            targets[path] = flat if len(paths) == 1 else layer_root / CORE / path.relative_to(layer_root)
    return targets


def folded(targets: dict[Path, Path], root: Path) -> dict[Path, Path]:
    """``targets`` with each folder that would hold one module folded into its parent, deepest first, until
    none is left; a layer's own folder is never folded away."""
    found = dict(targets)
    layers = {root / layer for layer in LAYERS}
    while True:
        held: dict[Path, list[Path]] = defaultdict(list)
        for path, target in found.items():
            held[target.parent].append(path)
        nested = {folder.parent for folder in held}
        lonely = [folder for folder, paths in held.items()
                  if len(paths) == 1 and paths[0].name != INDEX and folder not in layers and folder not in nested]
        taken = set(found.values())
        moved = False
        for folder in sorted(lonely, key=lambda one: -len(one.parts)):
            path = held[folder][0]
            target = folder.parent / found[path].name
            if target not in taken:
                found[path] = target
                taken.add(target)
                moved = True
        if not moved:
            return found


def plan(root: Path = PACKAGE_ROOT, area: str | None = None, layer: str | None = None, fold: bool = True) -> list[Move]:
    """Every module or package not yet in its place, and where it goes; ``area`` keeps only
    those bound for that area's folder (or ``_core``), ``layer`` those of one layer (``facts``); without
    ``fold``, the places as they are, no folder folded.

    Raises:
        PlanError: If two are bound for one path.
    """
    folder, _files_by_name, titles = _placed(root)
    targets = _targets(root, folder)
    moves: list[Move] = []
    for path, target in (folded(targets, root) if fold else targets).items():
        old, new = path.relative_to(root.parent).as_posix(), target.relative_to(root.parent).as_posix()
        if old != new:
            place = target.parent.relative_to(root / target.relative_to(root).parts[0]).as_posix()
            moves.append(Move(old, new, path.is_dir(), titles.get(place, "")))
    leaving = {one.old for one in moves}
    seen: dict[str, str] = {}
    for one in moves:
        if one.new in seen or ((root.parent / one.new).exists() and one.new not in leaving):
            raise PlanError(f"{one.old} and {seen.get(one.new, 'a file already there')} are both bound for {one.new}")
        seen[one.new] = one.old
    if area is not None:
        wanted = CORE if area == CORE else snake(area)
        moves = [one for one in moves if one.new.split("/")[2] == wanted]
    if layer is not None:
        moves = [one for one in moves if one.old.split("/")[1] == layer]
    return moves


def folds(root: Path = PACKAGE_ROOT) -> list[Move]:
    """The folds still to make: the moves folding adds to the places as they are."""
    placed = {one.old for one in plan(root, fold=False)}
    return [one for one in plan(root) if one.old not in placed]


def one_module_folders(root: Path = PACKAGE_ROOT) -> list[Path]:
    """Every folder of the layers holding a single module beside its ``__init__.py`` and no sub-folder (a
    generated index aside): what :func:`folds` would fold, read from the tree at once."""
    found: list[Path] = []
    for layer in LAYERS:
        for folder in sorted(one for one in (root / layer).rglob("*") if one.is_dir() and one.name != "__pycache__"):
            modules = [one for one in folder.glob("*.py") if one.name not in {"__init__.py", INDEX}]
            inner = [one for one in folder.iterdir() if one.is_dir() and one.name != "__pycache__"]
            if len(modules) == 1 and not inner and not (folder / INDEX).exists():
                found.append(folder)
    return found
