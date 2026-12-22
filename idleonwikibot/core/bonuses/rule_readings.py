"""What each stat rule's code says of the terms it reads, worked out once per code.

A reading is a function of the rule's text alone: no repository, build or override file decides any of it. So the
readings of one set of rules are kept between processes and runs (:mod:`core.store.kept_outputs`), under the
rules' text and the code of the modules that read it.

**Only the bot's own files are read**: a pickle runs what it holds, and these are written by this module alone.
"""

from __future__ import annotations

import pickle
import tempfile
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel

from idleonwikibot.core.bonuses.places import RulePlaces, rule_places
from idleonwikibot.core.bonuses.scales import term_scales
from idleonwikibot.core.bonuses.stacking import Stacking, term_stacking
from idleonwikibot.core.bonuses.terms import Term, code_percent, code_terms
from idleonwikibot.core.store.fingerprint import digest_text
from idleonwikibot.core.store.kept_outputs import kept

#: The file one set of rules' readings are in.
READINGS = "readings.pickle"


@dataclass(frozen=True, slots=True)
class RuleReading:
    """One rule's code, read for everything a stat's grants say of its terms."""

    #: The rule's terms, whatever inputs it is called with.
    terms: list[Term]
    #: Those that only multiply it by a percentage.
    percent: frozenset[Term]
    places: RulePlaces
    stacking: dict[Term, set[Stacking]]
    scales: dict[Term, set[float]]

    @classmethod
    def of(cls, code: str) -> RuleReading:
        return cls(code_terms(code), code_percent(code), rule_places(code), term_stacking(code), term_scales(code))


class _Count(BaseModel):
    rules: int


def rule_readings(codes: Iterable[str], root: Path | None = None) -> dict[str, RuleReading]:
    """Each rule's reading, by its code: read from where it is kept, or worked out and kept.

    Args:
        root: Where readings are kept; the stages' own folder by default.
    """
    wanted = sorted(set(codes))
    found: dict[str, RuleReading] = {}

    def work() -> tuple[list[Path], _Count]:
        found.update({code: RuleReading.of(code) for code in wanted})
        file.write_bytes(pickle.dumps(found, pickle.HIGHEST_PROTOCOL))
        return [file], _Count(rules=len(found))

    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / READINGS
        kept("rule-readings", (digest_text(*wanted),), (__name__,), Path(folder), _Count, work, root)
        if not found:
            held: dict[str, RuleReading] = pickle.loads(file.read_bytes())
            found.update(held)
    return found
