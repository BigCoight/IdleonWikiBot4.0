"""Reading meaning out of an item's internal name.

Several item types have a property the game never writes down anywhere: which
skill a piece of equipment boosts, which family an obol belongs to. The only
evidence is the internal name, which the developer writes in camel case --
``EquipmentHatsMining3``, ``ObolBronzeCons``.

Regular expressions here are deliberate and allowed: `coding_style.md` forbids
them against the *JavaScript bundle*, which is parsed with tree-sitter. These
run over short identifiers, which is what regular expressions are for.
"""

from __future__ import annotations

import re

#: Split before a run of capitals, then again before a capitalised word or a
#: digit. Two passes, matching 3.0 exactly, because the split is load-bearing:
#: it decides an obol's family, and a different one would rename obols on the
#: wiki. It is not a general camel-case splitter -- ``DNAgun`` comes out as
#: ``DN`` + ``Agun`` -- but the names it is asked about are equipment and obols,
#: where it is right, and tool skills are read from ``typeGen`` instead.
_RUNS = re.compile(r"([A-Z]+)")
_WORDS = re.compile(r"([A-Z][a-z]+|[0-9])")


def split_camel(name: str) -> list[str]:
    """Split an internal name into its camel-case words.

    ``split_camel("EquipmentHatsMining3")`` is
    ``["Equipment", "Hats", "Mining", "3"]``.
    """
    spaced = _WORDS.sub(r" \1", _RUNS.sub(r" \1", name))
    return spaced.split()


def trailing_word(name: str, keep_digits: bool = True) -> str:
    """The last camel-case word of an internal name.

    Args:
        name: The internal name.
        keep_digits: Whether digits count as words. Armour is numbered within
            its kind -- ``EquipmentHatsMining3`` -- so the digits have to go
            before the last word means anything. Obols are not, and their
            trailing digit *is* the family.
    """
    if not keep_digits:
        name = "".join(character for character in name if not character.isdigit())
    words = split_camel(name)
    return words[-1] if words else ""
