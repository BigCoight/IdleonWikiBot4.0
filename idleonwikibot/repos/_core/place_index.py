"""One index per system: every repository at that place, so a subject imports the place once.

``repos/<area>/<system>/index.py`` (``repos/<area>/index.py`` for a system named as its area) lists
the repositories whose `Place` names the system, its subsystems' included, wherever their files sit,
and each one's row model. A subject reads them as attributes of the index
(``from idleonwikibot.repos.world_5.the_caverns import index as the_caverns``;
``the_caverns.LampWishRepo``). The files are written here, never by hand: ``library`` and
``new-repo`` rewrite them, and a test fails when one is out of date. The views' indexes
(``views/<area>/<system>/index.py``) are written the same way from the views' own list
(:mod:`idleonwikibot.views.place_index`), which this layer cannot import.
"""

from __future__ import annotations

import re
from pathlib import Path

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import held_types, is_class
from idleonwikibot.paths import REPO_ROOT
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import PlaceError, folder_path, place_of
from idleonwikibot.repos._core.registry import PACKAGE_ROOT, all_repositories
from idleonwikibot.repos._core.rule_joins import made_by_a_join

#: Where the repositories' packages start.
REPOS_ROOT = PACKAGE_ROOT.parent
#: Where the row models live.
MODELS = "idleonwikibot.models."

#: A repository class as the registry holds it.
type RepositoryClass = type[AnyRepository]


def _line_length() -> int:
    """The longest line the formatter keeps an import on (``pyproject.toml``'s ruff ``line-length``)."""
    found = re.search(r"^line-length\s*=\s*(\d+)", (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)
    if found is None:
        raise ValueError("pyproject.toml sets no line-length for ruff")
    return int(found.group(1))


def _import(one: type[object], longest: int) -> str:
    """``one`` imported under its own name, which re-exports it: on one line where it fits."""
    line = f"from {one.__module__} import {one.__name__} as {one.__name__}"
    if len(line) <= longest:
        return line
    return f"from {one.__module__} import (\n    {one.__name__} as {one.__name__},\n)"


def _listed(repositories: list[RepositoryClass], models: tuple[str, ...], nested: bool) -> list[type[object]]:
    """The repositories, then each one's row model where one of ``models`` holds it and no repository here
    shares its name (a Combined's own model is made, not held), and, ``nested``, the models that row holds there."""
    found: dict[str, type[object]] = {_named(repository): repository for repository in repositories}
    for repository in repositories:
        held = held_models(repository.model_class(), models)
        for model in held if nested else held[:1]:
            found.setdefault(_named(model), model)
    return list(found.values())


def held_models(model: type[Model], models: tuple[str, ...]) -> list[type[Model]]:
    """``model``, where one of ``models`` holds it, and the models its fields hold there, nested ones too."""
    out: list[type[Model]] = []
    stack = [model]
    while stack:
        one = stack.pop(0)
        if one in out or not one.__module__.startswith(models):
            continue
        out.append(one)
        stack += [held for info in one.model_fields.values() for held in held_types(info)
                  if is_class(held) and issubclass(held, Model)]
    return out


def _named(one: type[object]) -> str:
    return one.__name__


def _where(one: type[object]) -> tuple[str, str]:
    """Where a listed class is defined, for the index's order: names compared as ruff sorts imports, case
    aside."""
    return one.__module__, one.__name__.lower()


def index_text(system: str, repositories: list[RepositoryClass], kind: str = "repository",
               models: tuple[str, ...] = (MODELS,), nested: bool = False) -> str:
    """The index of one system's repositories (or views) and their row models."""
    longest = _line_length()
    listed = sorted(_listed(repositories, models, nested), key=_where)
    imports = "\n".join(_import(one, longest) for one in listed)
    return (f'"""Every {kind} at {system} and its row model, for a subject\'s one import. Written by '
            "``library``; a test fails when it is out of date.\"\"\"\n\n"
            f"from __future__ import annotations\n\n{imports}\n")


def index_texts(repositories: list[RepositoryClass] | None = None, root: Path = REPOS_ROOT, kind: str = "repository",
                models: tuple[str, ...] = (MODELS,), nested: bool = False) -> dict[Path, str]:
    """Each system's index file under ``root`` and its text, for every system one of ``repositories`` (by
    default the registry's) is placed at; ``nested``, with the models their rows hold."""
    systems: dict[tuple[str, str], list[RepositoryClass]] = {}
    for repository in all_repositories() if repositories is None else repositories:
        if made_by_a_join(repository):
            continue  # its module holds no name for it to import
        try:
            placed = place_of(repository)
        except PlaceError:
            continue
        systems.setdefault((placed.area.name, placed.system), []).append(repository)
    return {_folder(root, area, system) / "index.py": index_text(system, found, kind, models, nested)
            for (area, system), found in sorted(systems.items())}


def _folder(root: Path, area: str, system: str) -> Path:
    """A system's package; a system named as its area (``Items``) is the area's own."""
    area_part, system_part = folder_path(f"{area}/{system}").split("/")
    return root / area_part if area_part == system_part else root / area_part / system_part


def write_indexes(texts: dict[Path, str] | None = None) -> list[Path]:
    """Write every index (by default the repositories') that differs from its text; the files written."""
    written: list[Path] = []
    for path, text in (index_texts() if texts is None else texts).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            init = path.parent / "__init__.py"
            if not init.is_file():
                init.write_text("", encoding="utf-8")
            path.write_text(text, encoding="utf-8")
            written.append(path)
    return written
