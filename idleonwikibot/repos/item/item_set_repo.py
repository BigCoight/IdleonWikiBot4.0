"""Which set each equipment item belongs to."""

from __future__ import annotations

from collections import Counter

from idleonwikibot.models.item.item_set import ItemSet
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo
from idleonwikibot.repos.names import NameSource

#: How many items must share a first word before it is a set rather than a
#: coincidence. At three, ordinary adjectives start winning.
MINIMUM_MEMBERS = 4

#: First words that are never a set. `The` clears the threshold easily -- 19
#: items begin with it on 1.20a -- and "the The set" is exactly the invented
#: label to refuse -- a set nobody named, named anyway. English, not game data,
#: which is why it is here and not in an override.
NOT_A_SET = frozenset({"the", "a", "an"})


class ItemSetRepo(Repository[ItemSet]):
    """Equipment items grouped by the first word of their display name.

    No section: this is derived from `SpecificItemRepo`, which already carries
    every item's shipped name and knows which of them are equipment. The
    attribute is `specific`, not `items` -- that name is a `Repository` method,
    and shadowing it breaks at export time rather than here.

    The grouping is inference, and the threshold is the whole of what makes it
    safe -- so the count that cleared it is kept on the row. A reader can see
    that `Amarok` was 6 items and judge it; a bare set name would hide that.
    """

    sections = ()
    category = "Item"
    #: Keyed by item internal names, all 420 of them, and it carries no
    #: `display_name` for `names_from` to fill in.
    keys_are = NameSource.ITEM

    specific: SpecificItemRepo

    def build(self) -> None:
        first_words = {}
        for item in self.specific.as_list:
            name = str(getattr(item, "display_name", "") or "")
            if not name or not self._is_equipment(item):
                continue
            first_words[str(item.internal_name)] = name.split(" ")[0]

        counts = Counter(first_words.values())
        for internal_name, word in first_words.items():
            if counts[word] < MINIMUM_MEMBERS or word.lower() in NOT_A_SET:
                continue
            self.add(
                internal_name,
                ItemSet(item=internal_name, set_name=word, members=counts[word]),
            )

    def _is_equipment(self, item: object) -> bool:
        """Whether the item is something worn.

        Asked of the item's own model rather than of its `typeGen` string: the
        20 subtypes are what decide this, and `SpecificItemRepo` has already
        classified every row.
        """
        return type(item).__name__ in {
            "ArmourItem",
            "WeaponItem",
            "ToolItem",
            "ObolItem",
        }
