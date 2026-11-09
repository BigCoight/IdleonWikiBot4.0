"""Runs of builds whose record in a history file reads the same, each record read as its model.

A history file (:mod:`core.store.history`) holds one record per archived build: its label, its
bundle's ``sha256``, when it was published, and its value under the subject's key. A repository reads
the records before its own build and adds its own build's value; :func:`runs` folds builds whose value
is equal into one run.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import NamedTuple

from pydantic import BaseModel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.published import pacific_day
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import AnyRepository


class Stored[V](NamedTuple):
    """One build's value: its label, the day it was published (US Pacific time), and the value."""

    build: str
    day: str | None
    value: V | None


class Run[V](BaseModel):
    """Builds in a row whose value is equal: the first and last label, the day the first was published
    (US Pacific time), the value. A model, so a row is built from it by name (``Model.from_record``)."""

    first: str
    last: str
    published: str | None
    value: V | None


class Recorded(NamedTuple):
    """One record of a history file, its value as written."""

    build: str
    sha256: str
    published: str | None
    value: Json


def recorded(root: Path, subject: tuple[str, str]) -> list[Recorded]:
    """Every record of ``subject``'s history file (its file, and the key its value is under), oldest
    build first; none where there is no file."""
    path = root / subject[0]
    if not path.is_file():
        return []
    found = generated_files.read_json(path)
    builds = found.get("builds") if isinstance(found, dict) else None
    return [Recorded(str(one.get("build")), str(one.get("sha256")), _text(one.get("published")), one.get(subject[1]))
            for one in (builds if isinstance(builds, list) else []) if isinstance(one, dict)]


def stored[M: Model](repo: AnyRepository, subject: tuple[str, str], root: Path, own: Json,
                     model: type[M]) -> list[Stored[M]]:
    """Each build of ``subject``'s history before ``repo``'s build, oldest first, then its own build's
    ``own`` value, each value read as ``model`` (None where the build has none)."""
    sha256 = str(repo.version.manifest().get("sha256") or "")
    found: list[Stored[M]] = []
    records = recorded(root, subject)
    for one in records:
        if one.sha256 == sha256:
            break
        found.append(Stored(one.build, pacific_day(one.published), _model(model, one.value)))
    own_day = next((pacific_day(one.published) for one in records if one.sha256 == sha256 and one.published), None)
    found.append(Stored(repo.version.version, own_day, _model(model, own)))
    return found


def runs[V](builds: Sequence[Stored[V]]) -> list[Run[V]]:
    """One run per stretch of builds whose value is equal, in order."""
    out: list[Run[V]] = []
    for build, day, value in builds:
        if out and out[-1].value == value:
            out[-1] = Run(first=out[-1].first, last=build, published=out[-1].published, value=value)
        else:
            out.append(Run(first=build, last=build, published=day, value=value))
    return out


def texts_by_build(root: Path, subject: tuple[str, str], field: str) -> dict[str, str | None]:
    """Each record's text under ``field`` of its value, by build; None where the value holds no text there."""
    found: dict[str, str | None] = {}
    for one in recorded(root, subject):
        held = one.value.get(field) if isinstance(one.value, dict) else None
        found[one.build] = held if isinstance(held, str) else None
    return found


def _model[M: Model](model: type[M], value: Json) -> M | None:
    return model.from_entry(value) if isinstance(value, Mapping) else None


def _text(value: Json) -> str | None:
    return value if isinstance(value, str) else None
