"""Hand-maintained data that the game does not supply.

It lives in TOML under ``overrides/``, editable by anyone maintaining the wiki
without touching Python. Kept in a Python class mixed in with real logic instead,
correcting a name means editing code.

**The directory is six folders, and which one a file is in says what kind of
claim it makes.** ``names/`` says *this thing is identified as X*, and every
entry there has to carry the evidence for it; ``layout/`` says only *you would
rather look for these in one place*, which cannot be wrong about the game and so
needs none. ``tables/`` is data the game ships nothing for, ``sprites/`` is which
sheet is which monster, ``archive/`` is what a build is called, and ``wiki/`` is
how the wiki writes something this project already holds -- a claim about the
wiki rather than about the game, and wrong only on a published page.

**``tables/`` against ``wiki/`` is settled by what could contradict the file.**
Both hold something a person wrote down, so "hand-written" does not separate
them; the bundle can contradict a table of cauldron bonuses and nothing in the
game has an opinion about which page a bonus is shown on.

**A file is addressed by its stem, never by its path.** :data:`FOLDER_OF` reads
where each lives from the folder its file is in, so moving a file between folders
is moving the file, a stem no folder holds fails loudly, and a stem two folders
hold is refused.

Two stems name a *directory* of files rather than one file -- ``save_indexes``
and ``section_indexes``, one file per container or section. The entries read
back as one list, so nothing above this module can tell the difference; what it
buys is that a regeneration touching ``HolesInfo`` cannot rewrite the file
holding ``RANDOlist``.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from idleonwikibot.models._core.field_reads import is_class
from idleonwikibot.models.overrides.tables.drop_inserts import DropInsert
from idleonwikibot.repos._core.overrides.bonuses import (
    BonusField,
    BonusShape,
    BonusVerdict,
    _bonus_field,
    bonus_fields,
)
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.overrides.layout import (
    asset_groups,
    is_placeholder,
    placeholder_names,
    scale_families,
    unpublished_repositories,
)
from idleonwikibot.repos._core.overrides.loader import (
    CONFIRMED,
    FOLDER_OF,
    OVERRIDES_DIR,
    PROPOSED,
    REJECTED,
    SOURCES,
    SPLIT_STEMS,
    UNREACHABLE,
    VERDICTS,
    _load_directory,
    load,
    path_of,
)
from idleonwikibot.repos._core.overrides.names import (
    CodeGrantName,
    FamilyBinding,
    ItemRoute,
    LogicInput,
    RouteVerdict,
    asset_families,
    bound_asset_families,
    code_grant_names,
    filler_item_names,
    item_routes,
    logic_inputs,
)
from idleonwikibot.repos._core.overrides.saves import (
    SaveIndex,
    SaveVerdict,
    _recorded_save_entries,
    _slot_path,
    save_indexes,
    save_spans,
    save_verdicts,
)
from idleonwikibot.repos._core.overrides.sections import (
    SectionIndex,
    section_index,
    section_index_names,
    section_indexes,
    shared_identities,
    shared_index_names,
)
from idleonwikibot.repos._core.overrides.sprites import (
    BLANK,
    _grid_entries,
    sprite_grids,
    sprite_groups,
    sprite_sheets,
    unfilled_grids,
)
from idleonwikibot.repos._core.overrides.tables import (
    boss_attacks,
    bosses,
    card_sets,
    crystals,
    difficulties,
    drop_inserts,
    ignored_enemies,
    maps_per_world,
    nav_categories,
    obol_families,
    pouches,
    skill_names,
    stamp_books,
    tool_skills,
    wiki_names,
    world_named,
    worlds,
)

__all__ = [
    "override_file",
    "OVERRIDES_DIR",
    "FOLDER_OF",
    "SPLIT_STEMS",
    "CONFIRMED",
    "PROPOSED",
    "REJECTED",
    "UNREACHABLE",
    "VERDICTS",
    "SOURCES",
    "path_of",
    "load",
    "_load_directory",
    "placeholder_names",
    "filler_item_names",
    "unpublished_repositories",
    "shared_index_names",
    "shared_identities",
    "SectionIndex",
    "section_index_names",
    "section_index",
    "section_indexes",
    "FamilyBinding",
    "asset_families",
    "bound_asset_families",
    "asset_groups",
    "scale_families",
    "sprite_groups",
    "BLANK",
    "_grid_entries",
    "sprite_grids",
    "unfilled_grids",
    "sprite_sheets",
    "RouteVerdict",
    "ItemRoute",
    "item_routes",
    "SaveVerdict",
    "save_verdicts",
    "SaveIndex",
    "_slot_path",
    "_recorded_save_entries",
    "save_indexes",
    "save_spans",
    "LogicInput",
    "logic_inputs",
    "is_placeholder",
    "skill_names",
    "tool_skills",
    "pouches",
    "stamp_books",
    "world_named",
    "card_sets",
    "obol_families",
    "wiki_names",
    "worlds",
    "maps_per_world",
    "nav_categories",
    "crystals",
    "ignored_enemies",
    "bosses",
    "difficulties",
    "boss_attacks",
    "DropInsert",
    "drop_inserts",
    "BonusVerdict",
    "BonusShape",
    "BonusField",
    "bonus_fields",
    "_bonus_field",
    "CodeGrantName",
    "code_grant_names",
]


@runtime_checkable
class Cached(Protocol):
    """A cached reader: a ``functools.cache`` function, or the typed file reader."""

    def cache_clear(self) -> None: ...


def forget_everything_read() -> None:
    """Drop every cached read of the override files.

    Every reader in this package is cached, and each caches a *derived* value --
    dataclasses built from what :func:`load` parsed. So clearing `load` alone is
    not enough: a reader that has already run keeps its answer, and a reader
    that has not yet run will build one from wherever :data:`OVERRIDES_DIR` is
    pointing at that moment.

    That matters to exactly one caller, and it is a test: pointing
    `OVERRIDES_DIR` at a temporary tree, reading it, and pointing it back leaves
    whichever readers happened to run in between holding answers from the
    temporary tree. Clearing them one at a time is how that goes wrong, because
    the list only grows -- so this asks every cached function in the module
    rather than naming any of them.
    """
    for value in list(globals().values()):
        if isinstance(value, Cached) and not is_class(value):
            value.cache_clear()
