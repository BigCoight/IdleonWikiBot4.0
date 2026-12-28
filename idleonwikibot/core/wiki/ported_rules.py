"""The rules the bot ports by hand, checked against a build's own text on every update.

``overrides/tables/ported_rules.toml`` lists, per rule, the text its Python copy depends on. A
build whose deciphered rule no longer contains it is a port that would publish the old numbers.
"""

from __future__ import annotations

import re

from idleonwikibot.core.logic.handlers import decipher_handler, find_handlers
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.models.overrides.tables.ported_rules import PortedRulesFile
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.overrides.files import override_file

#: A name the deciphered text gives a loop's own count, which moves with the code around it.
_COUNT = re.compile(r"\b(?:index\d*|[a-z])\b")


def declared() -> list[tuple[str, str, list[str]]]:
    """Each ported rule as ``(function, rule, texts)``."""
    return [(str(one["function"]), str(one["rule"]), [str(t) for t in one["texts"]])
            for table in ("rule", "declared") for one in load("ported_rules").get(table, [])]


def contradicted(decipherer: Decipherer) -> list[str]:
    """Each ported rule whose text in this build lacks something the port copies."""
    out: list[str] = []
    for function, rule, texts in declared():
        try:
            formula = decipherer.decipher(function, rule).formula
        except (KeyError, LookupError, ValueError) as error:
            out.append(f"{function}.{rule}: not readable in this build ({type(error).__name__}: {error})")
            continue
        out += [f"{function}.{rule}: no longer contains {text[:80]!r}" for text in texts if text not in formula]
    return out


def contradicted_handlers(decipherer: Decipherer) -> list[str]:
    """Each rule ported from a screen's own code (``[[handler]]``) whose text that screen no longer writes.

    A loop's count is read as ``i`` on both sides, whatever the deciphered text calls it.
    """
    out: list[str] = []
    for one in override_file(PortedRulesFile).handler:
        found = [handler for handler in find_handlers(decipherer.tree, decipherer.source, set()) if handler.name == one.handler]
        said = _COUNT.sub("i", "\n".join(decipher_handler(decipherer, handler).formula for handler in found))
        out += [f"{one.handler}: no longer contains {text[:80]!r}" for text in one.texts if text not in said]
    return out
