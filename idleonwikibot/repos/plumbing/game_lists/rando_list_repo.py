"""The two RANDOlist sections, with their names checked rather than assumed.

``RANDOlist`` is 115 unlabelled arrays and ``RandoListo2`` a further 15, both
whose meaning is purely positional. **Names carried as a positional list in code
fail silently**: the game inserts a list, every later name points one entry to
the left, and the wrong data is published under the right label.

Here the names live in ``overrides/tables/`` -- one file per section, named by
the repository names -- alongside a sample of the contents they were
assigned to, and every name is verified on load. When an entry no longer matches
its sample the repository searches for where that content went and says so,
which turns a silent mislabelling into a fixable message.

Matching is on overlap, not equality: between 2.35 and 1.19 sixteen lists had
their contents edited in place while staying put, so an exact check would cry wolf
on every patch.
"""

from __future__ import annotations

import typing

from idleonwikibot.models._core.plain_values import Texts, values_of
from idleonwikibot.models.overrides.tables.randolist import RandolistFile
from idleonwikibot.models.plumbing.game_lists.rando_list import (
    RandoList,
    RandoListName,
    RandoListNames,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Reads, rows_of
from idleonwikibot.repos._core.membership import Membership
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place

#: Fraction of an entry's recorded sample that must still be present for the name
#: to be considered correct. Two of three elements surviving is a normal patch;
#: none surviving means the entry moved.
MATCH_THRESHOLD = bot_parameter(0.5, why="a bound, step or probe of the bot's own search, not a value of the game")


class RandoListRepo(Repository[RandoList]):
    """Named access to the game's positional list-of-lists.

    The game ships two of these and they are the same problem twice, so the
    section and the file naming it are class attributes rather than literals: a
    second section needs a subclass and its own override file, and nothing else.
    """

    sections = ("RANDOlist",)
    place = Place("Game Lists")

    #: The override file holding this section's names. One file per section, because
    #: the names are unrelated and a single file would make an index ambiguous.
    names_file: typing.ClassVar[type[RandoListNames]] = RandolistFile

    def build(self) -> None:
        rows = values_of(rows_of(self.version, Texts, self.section_name))
        names = self._names()

        for index, elements in enumerate(rows):
            named = names.get(index)
            name = named.name if named is not None else ""
            entry = RandoList(
                index=index, name=name, elements=list(elements)
            )
            # Unnamed entries have no key worth using, but must keep their slot in
            # the ordered view because the game indexes into this array.
            if name:
                self.add(name, entry)
            else:
                self.append(entry)

        self._verify(rows, names)

    @property
    def section_name(self) -> str:
        """The section this repository names, for the messages a person reads."""
        return next(iter(self.sections))

    def _names(self) -> dict[int, RandoListName]:
        return {entry.index: entry for entry in override_file(self.names_file).entry}

    def _verify(self, rows: list[list[str]], names: dict[int, RandoListName]) -> None:
        """Check every named entry still holds the contents it was named for."""
        for index, entry in sorted(names.items()):
            sample, name = entry.sample, entry.name
            # Some entries -- the patch notes, for one -- are rewritten in full
            # every release, so there is nothing stable to check against.
            if not sample or entry.volatile:
                continue
            if index < len(rows) and _overlap(sample, rows[index]) >= MATCH_THRESHOLD:
                continue

            moved_to = _find(sample, rows)
            if moved_to is None:
                self.version.problem(
                    f"{self.section_name} entry {name!r} (index {index}) no longer "
                    f"matches its recorded sample {sample} and was not found "
                    f"elsewhere. It may have been removed; check "
                    f"overrides/tables/{self.names_file.stem}.toml."
                )
            else:
                self.version.problem(
                    f"{self.section_name} entry {name!r} moved from index {index} to "
                    f"{moved_to}. Every name at or after {index} is now wrong. "
                    f"Update overrides/tables/{self.names_file.stem}.toml."
                )

    # ------------------------------------------------------------------
    # Convenience
    # ------------------------------------------------------------------

    def elements(self, name: str) -> list[str]:
        """The elements of a named list.

        Raises:
            KeyError: If no entry carries that name.
        """
        return self.require(name).elements

    def unnamed(self) -> list[RandoList]:
        """Entries nobody has identified yet, for whoever wants to name them."""
        return [entry for entry in self.as_list if not entry.is_named]


def _overlap(sample: list[str], elements: list[str]) -> float:
    """How much of ``sample`` is still present, as a fraction."""
    if not sample:
        return 1.0
    present = set(elements)
    return sum(1 for item in sample if item in present) / len(sample)


def _find(sample: list[str], rows: list[list[str]]) -> int | None:
    """The index whose contents best match ``sample``, if any does."""
    best_index, best_score = None, MATCH_THRESHOLD
    for index, elements in enumerate(rows):
        score = _overlap(sample, elements)
        if score > best_score:
            best_index, best_score = index, score
    return best_index


def listed(repo: Reads, name: str) -> list[str] | None:
    """The elements of the `RANDOlist` entry called ``name``, for another repository.

    For a repository that joins one entry onto rows of its own. Read through
    `RandoListRepo`, so the entry is found by its checked name rather than by
    position. Returns ``None`` where the build has no `RANDOlist` at all, and
    ``None`` with a problem recorded where it has one without that entry: the
    joined field is then absent rather than wrong.
    """
    if not repo.version.has_section(RandoListRepo.sections[0]):
        return None
    entry = RandoListRepo.load(repo.version).get(name)
    if entry is None:
        repo.version.problem(
            f"{type(repo).__name__}: RANDOlist has no entry named {name!r}; see "
            f"overrides/tables/{RandoListRepo.names_file.stem}.toml"
        )
        return None
    return list(entry.elements)


def rando_list_names(repo: Reads, name: str) -> Membership[str]:
    """The names the `RANDOlist` entry called ``name`` lists (:func:`listed`); unknown without it."""
    return Membership[str].of(listed(repo, name))


def rando_list_numbers(repo: Reads, name: str) -> Membership[int]:
    """:func:`rando_list_names`, for an entry that lists numbers (talent ids)."""
    found = listed(repo, name)
    if found is None:
        return Membership[int].of(None)
    return Membership[int].of(int(one) for one in found)
