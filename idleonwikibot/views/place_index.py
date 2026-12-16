"""The views' place indexes: every view at a place and its row models, so a subject imports the place once.

``views/<area>/<system>/index.py`` lists the views whose `Place` names the system and the row models they
and their rows hold in ``views/`` (:mod:`idleonwikibot.repos._core.place_index` writes the files, as it
does the repositories'). ``library`` rewrites them, and a test fails when one is out of date.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.repos._core.place_index import RepositoryClass, index_texts
from idleonwikibot.repos._core.registry import classes_in
from idleonwikibot.repos._core.view import View

#: The views' package, and where their indexes are written.
PACKAGE = "idleonwikibot.views"
VIEWS_ROOT = Path(__file__).parent


def all_views() -> list[RepositoryClass]:
    """Every view defined in ``views/``, by the order of its module and its definition; the indexes aside."""
    return [*classes_in([str(VIEWS_ROOT)], f"{PACKAGE}.", View, (".index", ".place_index"))]


def view_index_texts() -> dict[Path, str]:
    """Each place's views index and its text."""
    return index_texts(all_views(), VIEWS_ROOT, "view", (f"{PACKAGE}.",), nested=True)
