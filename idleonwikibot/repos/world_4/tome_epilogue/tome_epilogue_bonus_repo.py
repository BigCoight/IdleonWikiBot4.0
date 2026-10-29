"""The Tome's epilogue bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.tome_epilogue.tome_epilogue_bonus import (
    TomeEpilogueBonus,
)
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import OptionalValue
from idleonwikibot.repos._core.overrides import is_placeholder, section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` holding the bonuses: the text, and the two numbers
#: joined by `DELIMITER`. The game's own logic annotates both `LoreEpiBon`.
TEXTS, NUMBERS = section_indexes(
    "Spelunky", "TomeEpilogueBonusTexts", "TomeEpilogueBonusNumbers"
)
DELIMITER = "|"
MAXIMUM = section_column(0)
THRESHOLD = bot_parameter(1, why="a bound, step or probe of the bot's own search, not a value of the game")


class TomeEpilogueBonusRepo(Repository[TomeEpilogueBonus]):
    """`Spelunky[20]` and `[21]`, keyed by the bonus's position.

    The last entry is the game's `filler`, with numbers of its own. It stays in
    the ordered view, where the position is what the Anemone Coral's level
    counts against, and out of the keyed one.
    """

    sections = ("Spelunky",)
    bonus_texts = OptionalValue(Texts, "Spelunky", entry=TEXTS)
    bonus_numbers = OptionalValue(Texts, "Spelunky", entry=NUMBERS)
    place = Place("Tome Epilogue")

    def build(self) -> None:
        held_texts, held_numbers = self.bonus_texts, self.bonus_numbers
        if held_texts is None or held_numbers is None:
            self.version.problem(
                f"Spelunky has no entry {NUMBERS}; the Tome epilogue bonuses "
                f"were at {TEXTS} and {NUMBERS}. The list's layout may have changed."
            )
            return

        texts, numbers = held_texts.values, held_numbers.values
        if len(texts) != len(numbers):
            self.version.problem(
                f"Spelunky[{TEXTS}] holds {len(texts)} bonuses and [{NUMBERS}] "
                f"holds {len(numbers)}; pairing them by position would put a "
                f"number against the wrong bonus"
            )

        for index in range(min(len(texts), len(numbers))):
            parts = str(numbers[index]).split(DELIMITER)
            try:
                bonus = TomeEpilogueBonus.model_validate(
                    {
                        "index": index,
                        "bonus": texts[index],
                        "bonus_max": parts[MAXIMUM],
                        "tome_score_threshold": parts[THRESHOLD],
                    }
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Spelunky[{NUMBERS}][{index}]: {error}")
                continue
            self.add(str(index), bonus)

    def is_placeholder(self, key: str, value: TomeEpilogueBonus) -> bool:
        """Recognised from the text: the key is a position."""
        return is_placeholder(str(value.bonus))
