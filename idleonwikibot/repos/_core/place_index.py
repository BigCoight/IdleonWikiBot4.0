"""One index per system: every repository at that place, so a subject imports the place once.

``repos/<area>/<system>/index.py`` (``repos/<area>/index.py`` for a system named as its area) lists
the repositories whose `Place` names the system, its subsystems' included, wherever their files sit,
and each one's row model. A subject reads them as attributes of the index
(``from idleonwikibot.repos.world_5.the_caverns import index as the_caverns``;
``the_caverns.LampWishRepo``). The files are written here, never by hand: ``library`` and
``new-repo`` rewrite them, and a test fails when one is out of date.
"""

from __future__ import annotations

import re
from pathlib import Path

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


def _listed(repositories: list[RepositoryClass]) -> list[type[object]]:
    """The repositories, then each one's row model where ``models/`` holds it and no repository here
    shares its name (a Combined's own model is made, not held)."""
    found: dict[str, type[object]] = {_named(repository): repository for repository in repositories}
    for repository in repositories:
        model = repository.model_class()
        if model.__module__.startswith(MODELS) and _named(model) not in found:
            found[_named(model)] = model
    return list(found.values())


def _named(one: type[object]) -> str:
    return one.__name__


def _where(one: type[object]) -> tuple[str, str]:
    """Where a listed class is defined, for the index's order: names compared as ruff sorts imports, case
    aside."""
    return one.__module__, one.__name__.lower()


def index_text(system: str, repositories: list[RepositoryClass]) -> str:
    """The index of one system's repositories and their row models."""
    longest = _line_length()
    listed = sorted(_listed(repositories), key=_where)
    imports = "\n".join(_import(one, longest) for one in listed)
    return (f'"""Every repository at {system} and its row model, for a subject\'s one import. Written by '
            "``library``; a test fails when it is out of date.\"\"\"\n\n"
            f"from __future__ import annotations\n\n{imports}\n")


def index_texts() -> dict[Path, str]:
    """Each system's index file and its text, for every system some repository is placed at."""
    systems: dict[tuple[str, str], list[RepositoryClass]] = {}
    for repository in all_repositories():
        if made_by_a_join(repository):
            continue  # its module holds no name for it to import
        try:
            placed = place_of(repository)
        except PlaceError:
            continue
        systems.setdefault((placed.area.name, placed.system), []).append(repository)
    return {_folder(area, system) / "index.py": index_text(system, found)
            for (area, system), found in sorted(systems.items())}


def _folder(area: str, system: str) -> Path:
    """A system's package; a system named as its area (``Items``) is the area's own."""
    area_part, system_part = folder_path(f"{area}/{system}").split("/")
    return REPOS_ROOT / area_part if area_part == system_part else REPOS_ROOT / area_part / system_part


def write_indexes() -> list[Path]:
    """Write every index that differs from its text; the files written."""
    written: list[Path] = []
    for path, text in index_texts().items():
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            init = path.parent / "__init__.py"
            if not init.is_file():
                init.write_text("", encoding="utf-8")
            path.write_text(text, encoding="utf-8")
            written.append(path)
    return written
