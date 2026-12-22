"""Update-day checks on the pages priced from the game's cost rules.

A page reads its prices through :class:`core.wiki.rule_formula.CostRead`,
which checks each written price against the rule run level by level and
refuses the page where they part. ``update-checklist`` reports:

- every page that declares a cost read and does not build on the new build,
  with why: the rule changed shape, gained a term no page binds, or a written
  price differs from the game's;
- every cost rule the new build holds that the previous did not and no page
  reads (:func:`repos.misc.cost_rule_repo.cost_facts` names what a cost rule is).
"""

from __future__ import annotations

import sys
from types import ModuleType

from idleonwikibot import subjects as subjects_package
from idleonwikibot.core.wiki import data_pages, page_build, page_run
from idleonwikibot.core.wiki.rule_formula import CostRead, reads
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, discover
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.rules.cost_rule_repo import CostRuleRepo

#: Where the subjects live: a cost read is declared in one of these modules.
SUBJECTS = subjects_package.__name__


def _declared(module: ModuleType) -> list[CostRead]:
    """The cost reads a module declares at its top level, in a dict or tuple too."""
    found: list[CostRead] = []
    for value in vars(module).values():
        held = value.values() if isinstance(value, dict) else value if isinstance(value, tuple) else (value,)
        found.extend(one for one in held if isinstance(one, CostRead))
    return found


def _imports(module: ModuleType) -> set[str]:
    """Every subject module ``module`` reads, itself included, followed through what it imports."""
    seen: set[str] = set()
    stack = [module]
    while stack:
        one = stack.pop()
        if one.__name__ in seen:
            continue
        seen.add(one.__name__)
        for value in vars(one).values():
            name = value.__name__ if isinstance(value, ModuleType) else getattr(value, "__module__", None)
            if isinstance(name, str) and name.startswith(SUBJECTS) and name in sys.modules and name not in seen:
                stack.append(sys.modules[name])
    return seen


def pages_reading() -> dict[str, list[type[Subject]]]:
    """Each declared cost read, by ``<fact>:<branch>``, with the subjects whose pages draw from it."""
    subjects = discover(subjects_package)
    declared = {name: _declared(module) for name, module in list(sys.modules.items()) if name.startswith(SUBJECTS)}
    uses = {subject: _imports(sys.modules[subject.__module__]) for subject in subjects}
    found: dict[str, list[type[Subject]]] = {}
    for module, held in declared.items():
        for read in held:
            pages = found.setdefault(read.name, [])
            pages.extend(subject for subject in subjects if module in uses[subject] and subject not in pages)
    return found


def refused_pages(version: Version) -> list[str]:
    """Each page priced from a cost rule that does not build on ``version``, with why;
    a cost read no page draws from is listed too."""
    reading = sorted(pages_reading().items())
    built = _why_not_built(version, {subject for _name, pages in reading for subject in pages})
    lines: list[str] = []
    for name, pages in reading:
        if not pages:
            lines.append(f"{name}: no page draws from it")
        for subject in pages:
            if built[subject] is not None:
                lines.append(f"{subject.__name__} ({name}): {built[subject]}")
    return lines


def _why_not_built(version: Version, subjects: set[type[Subject]]) -> dict[type[Subject], str | None]:
    """The code fact each page lacks on ``version``, or None where it builds; a page the wiki data run built stands."""
    source = Source.for_version(version)
    ordered = sorted(subjects, key=lambda one: one.title())
    found = page_run.results(source, version.version, [data_pages.subject_job(one) for one in ordered],
                             page_build.kept_pages(version), workers=None)
    out: dict[type[Subject], str | None] = {}
    for subject, result in zip(ordered, found, strict=True):
        if result.refused and not result.fact_missing:
            # Raised as it was: the check could not be made.
            subject(source, version.version).payload()
        out[subject] = result.refused.removeprefix(page_build.FACT_MISSING) if result.fact_missing else None
    return out


def unread_rules(now: Version, then: Version | None) -> list[str]:
    """Each cost rule ``now`` holds that ``then`` did not and no page reads, by ``<fact>:<branch>``."""
    pages_reading()
    held = set(CostRuleRepo.load(now).by_key)
    before = set(CostRuleRepo.load(then).by_key) if then is not None else set()
    return sorted(held - before - {one.name for one in reads()})


__all__ = ["pages_reading", "refused_pages", "unread_rules"]
