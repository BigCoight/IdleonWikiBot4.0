"""The rule browser: one build's rules, what each follows on to, and the sections each reads."""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field

from idleonwikibot.core.app.crossref import repositories_by_section
from idleonwikibot.core.app.views.common import (
    _all_sections,
    _load_records,
    _section_destination,
    picker_versions,
    resolve_label,
)
from idleonwikibot.core.logic.highlight import classify, to_app
from idleonwikibot.core.logic.layout import wrap as lay_out
from idleonwikibot.core.logic.markdown import WRAP
from idleonwikibot.core.logic.residue import residue
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry

# ----------------------------------------------------------------------
# rule browser
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class RuleView:
    """One rule, with everything the rule browser can show about it."""

    name: str
    function: str
    key: str
    formula: str
    calls: list[str]
    state: list[str]
    params: list[str]
    residue: list[str] = field(default_factory=list)
    follows_on_to: list[str] = field(default_factory=list)
    #: The same formula, highlighted, with every table read that has a
    #: destination turned into a link. Built here rather than in the page's
    #: script: a second classifier written in JavaScript would disagree with
    #: this one about what a token is, and nothing would fail when it did.
    formula_html: str = ""


@dataclass(frozen=True, slots=True)
class RuleBrowserContext:
    label: str
    versions: list[VersionEntry]
    rules: list[RuleView]
    #: False when this capture saved bare formulas -- see `_load_records`.
    detailed: bool


#: `ArbitraryCode("CrystalSpawn")` -- the same shape `logic.markdown._cross_links`
#: matches, kept in step with it: both exist to say "this rule leads to that one".
_CALL = re.compile(r'\b(\w+)\("([^"]+)"\)')


def _known_rules(records: dict[str, RuleRecord]) -> dict[str, set[str]]:
    known: dict[str, set[str]] = defaultdict(set)
    for name in records:
        function, _, key = name.partition(".")
        known[function].add(key)
    return known


def _follows_on_to(formula: str, known: dict[str, set[str]]) -> list[str]:
    found = {
        f"{function}.{key}"
        for function, key in _CALL.findall(formula)
        if key in known.get(function, ())
    }
    return sorted(found)


def repositories_for_section(
    archive: Archive, label: str, section: str | None
) -> list[str]:
    """Every repository built from one section, for the page a click lands on.

    Empty for no section asked about, and empty for a section nothing is built
    from -- the page says which of the two it is, because *"nothing reads
    this"* and *"you did not ask"* are different answers.
    """
    if not section:
        return []
    version = archive.by_label(label)
    if not version.holds(Artefact.MANIFEST):
        return []
    return repositories_by_section(_all_sections(version)).get(section, [])


def rule_browser_context(archive: Archive, label: str | None) -> RuleBrowserContext:
    """Every rule of one capture, ready for client-side search and filtering.

    Raises:
        MissingArtefact: If no capture holds a rule set (``label`` given) or
            none in the whole archive does (``label`` omitted).
        KeyError: If ``label`` names a capture that is not in the archive.
    """
    version = archive.by_label(resolve_label(archive, label, Artefact.RULES))
    records, detailed = _load_records(version)
    known = _known_rules(records)
    where = _section_destination(version)
    rules = []
    for name, record in sorted(records.items()):
        formula = lay_out(record.formula, deep=True, width=WRAP)
        rules.append(
            RuleView(
                name=name,
                function=name.partition(".")[0],
                key=name.partition(".")[2],
                formula=formula,
                calls=record.calls,
                state=record.state,
                params=record.params,
                residue=residue(record.formula),
                follows_on_to=_follows_on_to(record.formula, known),
                formula_html="\n".join(
                    to_app(classify(line), where) for line in formula.splitlines()
                ),
            )
        )
    return RuleBrowserContext(
        label=version.label,
        versions=picker_versions(archive),
        rules=rules,
        detailed=detailed,
    )
