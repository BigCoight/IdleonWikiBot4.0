"""Whether a build's picture index is current: built from this build and the checkout's picture rules.

``wiki-pictures`` stamps the index (``_generated``) with a hash of what decides a row's picture
besides its build, the rule files and the code that reads them, and with when it read the
wiki's file list. A send refuses an index that is missing, from another build or from other
rules, naming the command that rebuilds it.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.wiki.reads_map import files_digest
from idleonwikibot.models.overrides.tables.item_tables import ItemTablesFile
from idleonwikibot.models.overrides.wiki.row_pictures import RowPicturesFile
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core import row_paths
from idleonwikibot.repos._core.overrides.loader import path_of
from idleonwikibot.views import picture_index, picture_index_build
from idleonwikibot.views.picture_index import INDEX, MissingIndex


class StaleIndex(MissingIndex):
    """A build's picture index was built from another build or other picture rules."""

    def __init__(self, label: str, path: Path, why: str) -> None:
        Carried.__init__(self, f"the picture index for {label} at {path} is stale ({why}): "
                               f"run `wiki-pictures --version {label}`")


def rules_digest() -> str:
    """One hash of the rule files the index reads (``row_pictures``, and ``item_tables`` for the
    wiki's names) and the code that reads them."""
    files = [path_of(RowPicturesFile.stem), path_of(ItemTablesFile.stem)]
    code = [Path(one.__file__) for one in (picture_index, picture_index_build, row_paths) if one.__file__]
    return files_digest(files + code)


def stamp(listed_at: str) -> dict[str, str]:
    """What an index is built from besides its build: the rules, and when the wiki's file list was read."""
    return {"rules": rules_digest(), "wiki_files": listed_at}


def current(label: str, exported_root: Path = EXPORTED_ROOT) -> str:
    """When the wiki's file list the build's index read was taken, the index being current.

    Raises:
        MissingIndex: If the build has none.
        StaleIndex: If it was built from another build, or other picture rules than the checkout's.
    """
    path = exported_root / label / INDEX
    if not generated_files.exists(path):
        raise MissingIndex(label, path)
    raw = generated_files.read_json(path)
    held = raw.get("_generated") if isinstance(raw, dict) else None
    built = held if isinstance(held, dict) else {}
    if built.get("from") != label:
        raise StaleIndex(label, path, f"built from {built.get('from')}")
    if built.get("rules") != rules_digest():
        raise StaleIndex(label, path, "the picture rules changed since it was built" if built.get("rules")
                         else "it records no picture rules")
    return str(built.get("wiki_files") or "an unrecorded time")
