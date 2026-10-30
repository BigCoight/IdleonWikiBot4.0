"""Write repositories out as JSON.

Mirrors 3.0's layout so the two can be diffed directly::

    exported/repo/<Category>/<RepoName>.json    keyed
    exported/list/<Category>/<RepoName>.json    ordered

Both views are written for every repository. The keyed one leaves out placeholder
rows; the ordered one keeps them, because the game indexes into these arrays and a
missing entry would shift everything after it.

The encoder puts short containers on one line. That is not decoration: it keeps
a version-to-version diff readable, which is the whole point
of committing this output.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import writes_as_integer
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import folder_of

#: Containers at or under this length, holding only scalars, go on one line.
INLINE_ITEMS = 8
INLINE_WIDTH = 96


def compact(value: Any, indent: int = 2, _level: int = 0) -> str:
    """Encode as JSON, keeping short scalar containers on a single line."""
    pad = " " * (indent * _level)
    inner_pad = " " * (indent * (_level + 1))

    if isinstance(value, dict):
        if not value:
            return "{}"
        parts = [
            f"{json.dumps(str(k))}: {compact(v, indent, _level + 1)}"
            for k, v in value.items()
        ]
        if _fits(value.values(), parts):
            return "{" + ", ".join(parts) + "}"
        return "{\n" + ",\n".join(inner_pad + p for p in parts) + "\n" + pad + "}"

    if isinstance(value, (list, tuple)):
        if not value:
            return "[]"
        parts = [compact(v, indent, _level + 1) for v in value]
        if _fits(value, parts):
            return "[" + ", ".join(parts) + "]"
        return "[\n" + ",\n".join(inner_pad + p for p in parts) + "\n" + pad + "]"

    if writes_as_integer(value):
        return str(int(value))
    return json.dumps(value, ensure_ascii=False)


def _fits(values: Any, parts: list[str]) -> bool:
    scalars = not any(isinstance(v, (list, tuple, dict)) for v in values)
    return (
        scalars
        and len(parts) <= INLINE_ITEMS
        and sum(len(p) + 2 for p in parts) <= INLINE_WIDTH
    )


def dump_model(model: Model) -> dict[str, Any]:
    """One model as plain data, using the exported (camelCase) field names."""
    return model.model_dump(by_alias=True, mode="json")


def export_repository(repo: AnyRepository, root: Path) -> list[Path]:
    """Write one repository's keyed and ordered views.

    Returns:
        The paths written.
    """
    name = type(repo).__name__
    written: list[Path] = []

    for kind, payload in (
        ("repo", {key: dump_model(m) for key, m in repo.items()}),
        ("list", [dump_model(m) for m in repo.as_list]),
    ):
        if not payload:
            continue
        path = root / kind / folder_of(type(repo)) / f"{name}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(compact(payload) + "\n", encoding="utf-8")
        written.append(path)

    return written
