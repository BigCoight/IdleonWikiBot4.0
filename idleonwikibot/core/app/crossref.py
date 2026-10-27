"""Which logic rules read which repository's section(s).

The data browser links a row's repository to the rules that read its section,
because the
annotation resolvers (``overrides/names/logic_ids.toml``) already carry a
call -> section mapping, and a rule's declared calls already say which calls it
makes (:class:`logic.rules.RuleRecord`.calls). Nothing here re-derives that
mapping; it is read straight off data the pipeline already produces, so this
stays a cross-reference rather than a second implementation of either side.

A rule reads a section two ways, and both are visible without the bundle:

* Through a resolver call -- ``Talent(1, 26)`` reads ``TalentIconNames``,
  because ``overrides/names/logic_ids.toml`` says so. ``RuleRecord.calls`` already
  lists every call a rule makes, so this is a set intersection.
* Directly, as ``Section[42]`` -- the same shape
  :meth:`logic.annotate.Annotator.annotate_indexes` matches, reused here (with
  its ``save.`` exclusion, since a save-state slot sharing a table's name is not
  a read of the table) so a direct read is not missed.
"""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from idleonwikibot.core.logic.annotate import resolvers
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.registry import all_repositories

#: ``Section[42]``, but not ``save.Section[42]``.
_INDEX_READ = re.compile(r"(?<!save\.)\b(\w+)\[")


def sections_of(record: RuleRecord, known_sections: frozenset[str]) -> set[str]:
    """Every section one rule reads, direct or through a resolver call."""
    calls = resolvers()
    found = {calls[name].section for name in record.calls if name in calls}
    found |= {
        name for name in _INDEX_READ.findall(record.formula) if name in known_sections
    }
    return found


def repository_sections(
    repo: type[Repository[Any]], all_sections: frozenset[str]
) -> frozenset[str]:
    """The raw section names one repository is built from, for one version.

    A ``section_prefix`` repository only knows its prefix until a version's own
    manifest says what it actually shipped, which is what ``all_sections``
    supplies -- the same reasoning `Repository.resolved_sections` uses, without
    needing a live `Version` to ask.
    """
    if repo.section_prefix is not None:
        return frozenset(s for s in all_sections if s.startswith(repo.section_prefix))
    return frozenset(repo.sections)


def section_index(
    records: dict[str, RuleRecord], all_sections: frozenset[str]
) -> dict[str, set[str]]:
    """``section name -> the rules (function.rule) that read it``, for one version."""
    by_section: dict[str, set[str]] = defaultdict(set)
    for name, record in records.items():
        for section in sections_of(record, all_sections):
            by_section[section].add(name)
    return dict(by_section)


def rules_reading(
    repo: type[Repository[Any]],
    by_section: dict[str, set[str]],
    all_sections: frozenset[str],
) -> set[str]:
    """Every rule that reads any section this repository is built from."""
    found: set[str] = set()
    for section in repository_sections(repo, all_sections):
        found |= by_section.get(section, set())
    return found


def repositories_by_section(all_sections: frozenset[str]) -> dict[str, list[str]]:
    """``section name -> the repositories built from it``, for one version.

    :func:`repository_sections` read the other way round, and nothing more:
    the same prefix handling, the same version's manifest, so a repository
    that appears here appears there. This is what a table read in a rule
    points at.

    **A section is not always one repository.** Ten of the sections the rules
    read are built into two or three -- ``Research`` into ``ButtonTaskRepo``,
    ``SushiRepo`` and ``SushiStationUpgradeRepo`` -- covering 158 of the 553
    linkable reads. A destination that picked one of those would be a
    confident wrong answer in the form a reader goes and checks, so the
    destination is the section and the repositories are what it lists.

    Returns:
        Only sections some repository is built from. The eight the rules read
        and nothing is built from are absent, which is how a caller knows not
        to link them.
    """
    found: dict[str, list[str]] = defaultdict(list)
    for repo in all_repositories():
        for section in repository_sections(repo, all_sections):
            found[section].append(repo.__name__)
    return {section: sorted(names) for section, names in found.items()}
