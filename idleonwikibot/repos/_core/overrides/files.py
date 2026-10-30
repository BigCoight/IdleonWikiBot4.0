"""Override files read into their typed models, once each: ``override_file(Model)``.

Every file under ``overrides/`` has one model (``models/overrides/<folder>/<stem>.py``), an
:class:`OverrideFile` whose fields are the file's tables. A file that does not fit its model refuses on
its first read, naming the table and row.
"""

from __future__ import annotations

import importlib
import pkgutil

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models import overrides as override_models
from idleonwikibot.models._core.field_reads import is_class, own_attributes
from idleonwikibot.models._core.override_row import OverrideFile
from idleonwikibot.repos._core.overrides.loader import load


class FileReader:
    """Reads an override file into its model, once; :meth:`cache_clear` forgets every file read, as the
    package's ``clear_caches`` asks of each cached reader."""

    def __init__(self) -> None:
        self._read: dict[type[OverrideFile], OverrideFile] = {}

    def __call__[F: OverrideFile](self, model: type[F]) -> F:
        """``model``'s file, validated.

        Raises:
            pydantic.ValidationError: If the file does not fit its model.
        """
        held = self._read.get(model)
        if isinstance(held, model):
            return held
        document: dict[str, Json] = load(model.stem)
        made = model.of(document)
        self._read[model] = made
        return made

    def cache_clear(self) -> None:
        self._read.clear()


#: The one reader of typed override files.
override_file = FileReader()


def file_models() -> dict[str, type[OverrideFile]]:
    """Every override file's model, by stem: the classes under ``models/overrides/``.

    Raises:
        ValueError: If two models name one file.
    """
    found: dict[str, type[OverrideFile]] = {}
    for info in pkgutil.walk_packages(override_models.__path__, override_models.__name__ + "."):
        module = importlib.import_module(info.name)
        for value in own_attributes(module).values():
            if is_class(value) and issubclass(value, OverrideFile) and value.__module__ == module.__name__:
                if value.stem in found:
                    raise ValueError(f"{value.stem} has two models: {found[value.stem].__name__} and {value.__name__}")
                found[value.stem] = value
    return found


__all__ = ["FileReader", "file_models", "override_file"]
