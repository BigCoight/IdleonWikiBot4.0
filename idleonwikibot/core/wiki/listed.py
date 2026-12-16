"""A list of rows a page publishes at its top level, its counts under ``_generated``: the Cargo pages'
shape (``"items": [...]``, ``"_generated": {"items": 2478}``), which a store template reads row by row."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import KW_ONLY, dataclass, field

from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.blocks import page_row, rows_from
from idleonwikibot.core.wiki.row import ShownOf
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import AnyRepository, Repository

#: What a count under ``_generated`` counts: None the block's rows; a field's name the rows that hold
#: it; a repository its rows (the items a list's rows are about, those it publishes none of too).
type Counted = str | type[AnyRepository] | None


@dataclass(frozen=True)
class Listed[R: Model = Model]:
    """A list of rows a page publishes at its top level, each row as it stands or through a `Shown` row,
    and the counts the page's ``_generated`` carries of them.

    Args:
        rows: The repository or View whose rows it lists, in its order.
        row: A row model adding display columns (`Shown`).
        counts: Each count ``_generated`` carries, by its name, in order (`Counted`).
        under: The page key the list is published under, where it is not the attribute's name.

    Reads:
        A repository or view, its rows typed ``R``, and an optional `Shown` row over them.
    Gives:
        A list of rows at the page's top level, and its counts under ``_generated``.
    Use when:
        A Cargo store or a module reads every row in turn (``Module:ItemUses/data.json``'s ``uses``).
    Not when:
        A module reads rows by name (`Keyed`) or draws a table (`Table`).
    Example:
        ``uses = d.Listed(items.ItemUseEntryRepo, counts={"items": items.ItemUsageRepo, "uses": None})`` (`ItemUses`).
    """

    rows: type[Repository[R]]
    _: KW_ONLY
    row: ShownOf[R] | None = None
    counts: Mapping[str, Counted] = field(default_factory=dict[str, Counted])
    under: str | None = None

    def published(self, source: Source) -> list[Json]:
        """The rows as the page carries them."""
        return [page_row(one, self.row, source) for one in rows_from(source, self.rows)]

    def counted(self, source: Source, rows: list[Json]) -> dict[str, Json]:
        """The counts ``_generated`` carries of the published rows."""
        out: dict[str, Json] = {}
        for name, counted in self.counts.items():
            if counted is None:
                out[name] = len(rows)
            elif isinstance(counted, str):
                out[name] = sum(1 for one in rows if isinstance(one, dict) and one.get(to_camel(counted)))
            else:
                out[name] = len(source.repo(counted).items())
        return out
