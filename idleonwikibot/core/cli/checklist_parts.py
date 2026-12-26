"""The checklist's parts run side by side, each in a process of its own, and put together in the report's order."""

from __future__ import annotations

import argparse
import contextlib
import io
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

from pydantic import BaseModel

from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.core.wiki.client import WikiError
from idleonwikibot.core.wiki.update_day import Findings
from idleonwikibot.overrides.constants import bot_parameter

#: What one part peaks at: a build's repositories and the rules they run.
PER_PART = bot_parameter(2_500 * 2**20, why="the peak of the largest part of the checks, measured on the largest build")

#: One part of the checklist: it reads the build the arguments name, and writes what it finds.
Part = Callable[[argparse.Namespace, Findings], None]


#: What each part printed and found.
Beside = list[tuple[str, Findings]]


def run_parts(
    parts: tuple[tuple[str, Part], ...], args: argparse.Namespace, found: Findings,
    first: tuple[str, Callable[[Findings], None]] | None = None,
) -> Beside:
    """Each of ``parts`` run in a process of its own, in their order; ``first`` runs here meanwhile, into ``found``.

    A part is given only the build's labels: it shares none of its work with another.
    """
    with ProcessPoolExecutor(worker_count(PER_PART, len(parts))) as pool:
        beside = [pool.submit(_apart, name, part, args, Findings(found.label, found.previous, found.last_review))
                  for name, part in parts]
        if first is not None:
            _attempt(*first, found)
        return [one.result() for one in beside]


class _Part(BaseModel):
    said: str
    found: Findings


class _Parts(BaseModel):
    """The file of what the checks of the build alone found."""

    parts: list[_Part]


def save_parts(path: Path, beside: Beside) -> None:
    held = _Parts(parts=[_Part(said=said, found=found) for said, found in beside])
    path.write_text(held.model_dump_json(indent=1) + "\n", encoding="utf-8", newline="\n")


def load_parts(path: Path) -> Beside:
    return [(one.said, one.found) for one in _Parts.model_validate_json(path.read_text(encoding="utf-8")).parts]


def _attempt(name: str, step: Callable[[Findings], None], found: Findings) -> None:
    """Run one part, naming it as skipped where it cannot be made."""
    try:
        step(found)
    except (WikiError, OSError, KeyError, LookupError, ValueError, AssertionError, TypeError, AttributeError) as error:
        found.skipped[name] = f"{type(error).__name__}: {error}"


def _apart(name: str, part: Part, args: argparse.Namespace, found: Findings) -> tuple[str, Findings]:
    """One part in this process: what it printed, and what it found."""
    with contextlib.redirect_stdout(io.StringIO()) as said:
        _attempt(name, partial(part, args), found)
    return said.getvalue(), found


def absorb(found: Findings, part: Findings) -> None:
    """Add what ``part`` holds to ``found``, after what it holds already."""
    found.unchanged += part.unchanged
    found.gained |= part.gained
    found.widths += part.widths
    found.padding += part.padding
    found.facts += part.facts
    found.retired |= part.retired
    found.repositories += part.repositories
    found.stalled += part.stalled
    found.refused |= part.refused
    found.pages += part.pages
    found.renames += part.renames
    found.pictures += part.pictures
    found.unpictured += part.unpictured
    found.animations += part.animations
    found.unread += part.unread
    found.text_effect += part.text_effect
    found.hidden_caps += part.hidden_caps
    found.caps_checked += part.caps_checked
    found.notes += part.notes
    found.bonus_notes += part.bonus_notes
    found.undrawn_stats += part.undrawn_stats
    found.patch_notes += part.patch_notes
    found.cost_pages += part.cost_pages
    found.cost_rules += part.cost_rules
    found.claims += part.claims
    found.held |= part.held
    found.refused_reads += part.refused_reads
    found.new_account_reads += part.new_account_reads
    found.skipped |= part.skipped
