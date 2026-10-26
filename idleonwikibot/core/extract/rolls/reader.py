"""One branch's statements read into leaves: each outcome and the conditions on the path to it."""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.rolls.common import (
    Path,
    _merged,
    _share,
)
from idleonwikibot.core.extract.rolls.statements import _Statements


class RollReader(_Statements):
    """Reads one branch's statements into leaves.

    Args:
        source: The bundle.
        known: What the code being read was selected by: the source text of an
            expression, and the value it holds there. A test of that expression
            against a literal -- ``"OpenGiftmasGold24"==this._TRIGGERtext``,
            ``"CardPack3"==""+h.string(InventoryOrder[slot])`` -- is settled.
        uses: Read an item's own use: loop counts, named drops and account
            slots raised are outcomes, and each leaf says ``times`` and ``slot``.
    """

    def __init__(
        self, source: bytes, known: dict[str, str] | None = None, uses: bool = False
    ) -> None:
        self.source = source
        self.known = known or {}
        self.uses = uses
        self._affecting: dict[tuple[int, int, bool], bool] = {}

    def leaves(self, body: Node) -> list[dict[str, Any]]:
        """Every outcome of ``body``, each with the conditions on its path.

        Two leaves with the same outcome whose conditions differ only by one
        state test and its negation are one leaf without that test: the test
        does not decide the outcome. Merging repeats until nothing merges.
        """
        return self.leaves_of([body])

    def leaves_of(self, steps: list[Any]) -> list[dict[str, Any]]:
        """Every outcome of ``steps`` run in order, merged as :meth:`leaves` does."""
        leaves = [
            self._leaf(path)
            for path in self._run(steps, Path())
            if path.item is not None or path.monster is not None or path.slot is not None
        ]
        merged = _merged(leaves)
        for leaf in merged:
            # Read once the tests that decide nothing are merged away, so a
            # leaf's structured tests are exactly its remaining states'.
            tests = leaf.pop("tests_by_state")
            leaf["account_tests"] = [tests[state] for state in leaf["states"] if state in tests]
        return merged

    # ------------------------------------------------------------------
    # Statements and expressions, as one list of steps










    # ------------------------------------------------------------------
    # Conditions





    # ------------------------------------------------------------------
    # Values







    # ------------------------------------------------------------------

    def _leaf(self, path: Path) -> dict[str, Any]:
        """A finished path as its outcome, its ranges and its chance."""
        ranges: dict[str, dict[str, Any]] = {}
        picks: list[dict[str, Any]] = []
        states: list[str] = []
        tests: dict[str, dict[str, Any]] = {}
        for condition in path.conditions:
            if "draw" in condition:
                draw = condition["draw"] or {}
                key = repr(sorted(draw.items()))
                span = ranges.setdefault(key, {"draw": draw, "from": draw.get("low"), "below": None})
                if "below" in condition:
                    below = condition["below"]
                    span["below"] = below if span["below"] is None else min(span["below"], below)
                if "from" in condition:
                    start = condition["from"]
                    span["from"] = start if span["from"] is None else max(span["from"], start)
            elif "pick" in condition:
                picks.append(condition)
            elif condition["state"] not in states:
                states.append(condition["state"])
                if "account_test" in condition:
                    tests[condition["state"]] = condition["account_test"]
        chance: float | None = 1.0
        for span in ranges.values():
            share = _share(span)
            chance = None if share is None or chance is None else chance * share
        for pick in picks:
            chance = None if chance is None else chance * pick["chance"]
        return {
            "item": path.item,
            "monster": path.monster,
            "spawns": path.spawns,
            "quantity": path.quantity,
            "ranges": list(ranges.values()),
            "picks": [pick["pick"] for pick in picks],
            "states": states,
            "tests_by_state": tests,
            "chance": chance,
            "effects": path.effects,
            "account_settings": path.settings,
            **({"times": path.times, "slot": path.slot} if self.uses else {}),
            **({"spawn_count": path.spawn_count} if path.spawn_count is not None else {}),
        }


