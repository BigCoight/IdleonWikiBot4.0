"""The rules the bot ports by hand, checked against a build's own text on every update.

``overrides/tables/ported_rules.toml`` lists, per rule, the text its Python copy depends on. A
build whose deciphered rule no longer contains it is a port that would publish the old numbers.
"""

from __future__ import annotations

from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.repos._core.overrides import load


def declared() -> list[tuple[str, str, list[str]]]:
    """Each ported rule as ``(function, rule, texts)``."""
    return [(str(one["function"]), str(one["rule"]), [str(t) for t in one["texts"]])
            for one in load("ported_rules").get("rule", [])]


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
