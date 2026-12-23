"""Runs of builds whose record in a history file reads the same, each record read as its model.

A history file (:mod:`core.store.history`) holds one record per archived build: its label, its
bundle's ``sha256``, when it was published, and its value under the subject's key. A repository reads
the records before its own build and adds its own build's value; :func:`runs` folds builds whose value
is equal into one run.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from typing import NamedTuple

from pydantic import BaseModel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.published import pacific_day
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.read_inputs import note_file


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
    note_file(path)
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
    return _stored(repo, subject, root, _model(model, own), _Reads(model).one, _undated)


def stored_rows[M: Model](repo: AnyRepository, subject: tuple[str, str], root: Path, own: list[M], model: type[M],
                          undated: Callable[[str], str | None]) -> list[Stored[list[M]]]:
    """:func:`stored` for a history whose value is a list of ``model`` rows; a record with no publication
    is dated by ``undated`` (its bundle's ``sha256`` to a day), and so is ``repo``'s build where no record
    holds it."""
    return _stored(repo, subject, root, own, _Reads(model).rows, undated)


def _stored[V](repo: AnyRepository, subject: tuple[str, str], root: Path, own: V | None,
               read: Callable[[Json], V | None], undated: Callable[[str], str | None]) -> list[Stored[V]]:
    sha256 = str(repo.version.manifest().get("sha256") or "")
    found: list[Stored[V]] = []
    records = recorded(root, subject)
    for one in records:
        if one.sha256 == sha256:
            break
        found.append(Stored(one.build, _day(one, undated), read(one.value)))
    own_day = next((_day(one, undated) for one in records if one.sha256 == sha256), None) or undated(sha256)
    found.append(Stored(repo.version.own_label(), own_day, own))
    return found


def _day(one: Recorded, undated: Callable[[str], str | None]) -> str | None:
    """The day a record's build was published (US Pacific time), else ``undated``'s for its bundle."""
    return pacific_day(one.published) if one.published else undated(one.sha256)


def _undated(sha256: str) -> str | None:
    """No day for a build its record does not date."""
    return None


class _Reads[M: Model]:
    """A record's value read as ``model``: one row, or a list of rows."""

    def __init__(self, model: type[M]) -> None:
        self.model = model

    def one(self, value: Json) -> M | None:
        return _model(self.model, value)

    def rows(self, value: Json) -> list[M] | None:
        if not isinstance(value, list):
            return None
        return [self.model.from_entry(one) for one in value if isinstance(one, Mapping)]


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
