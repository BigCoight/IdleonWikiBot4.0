"""The checklist's parts run in processes of their own and are put together as one run in order would have."""

from __future__ import annotations

import argparse
import inspect

from idleonwikibot.core.cli.checklist_parts import absorb, run_parts
from idleonwikibot.core.wiki.update_day import Findings


def _claims(_args: argparse.Namespace, found: Findings) -> None:
    print("claims read")
    found.claims = [f"{found.label} claim"]


def _more_claims(_args: argparse.Namespace, found: Findings) -> None:
    found.claims += ["a port"]
    found.undrawn_stats = ["a stat"]


def _broken(_args: argparse.Namespace, found: Findings) -> None:
    found.cost_rules = ["a rule"]
    raise LookupError("no such rule")


def _first(found: Findings) -> None:
    found.gained = {"section": ["New"]}


def test_every_part_is_put_together_in_order_and_a_broken_one_is_named() -> None:
    found = Findings("1.0", "0.9")
    parts = (("claims", _claims), ("ported", _more_claims), ("costs", _broken))
    run_parts(_first, "files", parts, argparse.Namespace(), found)
    assert found == Findings("1.0", "0.9", gained={"section": ["New"]}, claims=["1.0 claim", "a port"], undrawn_stats=["a stat"],
                             cost_rules=["a rule"], skipped={"costs": "LookupError: no such rule"})


def test_no_field_a_part_can_fill_is_left_behind() -> None:
    copied = inspect.getsource(absorb)
    left = [name for name in Findings.__match_args__ if f"found.{name} " not in copied]
    assert left == ["label", "previous", "last_review"]
