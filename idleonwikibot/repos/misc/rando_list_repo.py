"""The RANDOlist section, with its names checked rather than assumed.

``RANDOlist`` is 115 unlabelled arrays whose meaning is purely positional. 3.0
carried the names as a 109-entry ``auto()`` enum in code, 26 of them called
``dk1``..``dk29`` because nobody knew what they were. The failure mode was silent:
if the game inserted a list, every later name pointed one entry to the left and
the wrong data was published under the right label.

Here the names live in ``overrides/randolist.toml`` alongside a sample of the
contents they were assigned to, and every name is verified on load. When an entry
no longer matches its sample the repository searches for where that content went
and says so, which turns a silent mislabelling into a fixable message.

Matching is on overlap, not equality: between 2.35 and 1.19 sixteen lists had
their contents edited in place while staying put, so an exact check would cry wolf
on every patch.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.rando_list import RandoList
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load

#: Fraction of an entry's recorded sample that must still be present for the name
#: to be considered correct. Two of three elements surviving is a normal patch;
#: none surviving means the entry moved.
MATCH_THRESHOLD = 0.5


class RandoListRepo(Repository[RandoList]):
    """Named access to the game's positional list-of-lists."""

    sections = ("RANDOlist",)
    category = "Misc"

    def build(self) -> None:
        rows: list[list[str]] = self.section()
        names = self._names()

        for index, elements in enumerate(rows):
            name = names.get(index, {}).get("name", "")
            entry = RandoList(
                index=index, name=name, elements=[str(x) for x in elements]
            )
            # Unnamed entries have no key worth using, but must keep their slot in
            # the ordered view because the game indexes into this array.
            if name:
                self.add(name, entry)
            else:
                self.append(entry)

        self._verify(rows, names)

    def _names(self) -> dict[int, dict[str, Any]]:
        entries = load("randolist").get("entry", [])
        return {int(entry["index"]): entry for entry in entries}

    def _verify(self, rows: list[list[str]], names: dict[int, dict[str, Any]]) -> None:
        """Check every named entry still holds the contents it was named for."""
        for index, entry in sorted(names.items()):
            sample = [str(x) for x in entry.get("sample", [])]
            name = entry["name"]
            # Some entries -- the patch notes, for one -- are rewritten in full
            # every release, so there is nothing stable to check against.
            if not sample or entry.get("volatile"):
                continue
            if index < len(rows) and _overlap(sample, rows[index]) >= MATCH_THRESHOLD:
                continue

            moved_to = _find(sample, rows)
            if moved_to is None:
                self.version.problem(
                    f"RANDOlist entry {name!r} (index {index}) no longer matches its "
                    f"recorded sample {sample} and was not found elsewhere. It may "
                    f"have been removed; check overrides/randolist.toml."
                )
            else:
                self.version.problem(
                    f"RANDOlist entry {name!r} moved from index {index} to "
                    f"{moved_to}. Every name at or after {index} is now wrong. "
                    f"Update overrides/randolist.toml."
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
