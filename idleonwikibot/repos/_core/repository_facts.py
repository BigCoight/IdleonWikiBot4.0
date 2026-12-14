"""The code facts and rules a repository reads, each recorded, and a refused read reported."""

from __future__ import annotations

import typing

from pydantic import BaseModel, ValidationError

from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact
from idleonwikibot.core.logic.run_rule import ReadsSave, refused_problem
from idleonwikibot.facts._core.rules import GameRule, Rules
from idleonwikibot.repos._core.reads import note_fact
from idleonwikibot.repos._core.version import Version


class _FactReads:
    """Reads a repository's code facts and rules out of its version."""

    version: Version
    facts_optional: typing.ClassVar[bool]

    def fact[M: BaseModel](self, fact: Fact[M]) -> M | None:
        """The record ``fact`` holds for this build, as its model, or ``None``; the ask is recorded."""
        held = self._read_fact(fact)
        # A retired fact with no record is the game's removal, not a break: the page may send.
        retired = (
            held is None
            and fact.retired_in is not None
            and self.version.has_section(FACTS_SECTION)
            and self.version.fact_records().get(fact.name) is None
        )
        note_fact(fact.name, held is not None or retired)
        return held

    def _read_fact[M: BaseModel](self, fact: Fact[M]) -> M | None:
        """The record ``fact`` holds for this build, as its model, or ``None``.

        **A build extracted before a fact existed has no record of it**, and is
        not wrong for that; a build whose code moved has the facts section
        without the record, which is. The first answers ``None`` quietly, the
        second records a problem -- so a table short of its code-held column is
        always either explained by the build's age or reported. A fact the game
        retired (``Fact.retired_in``) has no record from that build on, and
        answers ``None`` quietly too. A record that no longer fits its model is
        reported the same way.
        """
        if not self.version.has_section(FACTS_SECTION):
            return None
        held = self.version.facts_read
        if fact.name not in held:
            record = self.version.fact_records().get(fact.name)
            if record is None:
                if fact.retired_in is None:
                    self._fact_missing(fact.name)
                return None
            try:
                held[fact.name] = fact.gives.model_validate(record)
            except ValidationError as error:
                self.version.problem(
                    f"{type(self).__name__}: {fact.name} does not fit "
                    f"{fact.gives.__name__}: {error}"
                )
                return None
        found = held[fact.name]
        return found if isinstance(found, fact.gives) else None

    def _fact_missing(self, name: str) -> None:
        """Record once per repository that this build's facts lack ``name``."""
        said = (
            f"{type(self).__name__}: {name} is not in {FACTS_SECTION}; "
            f"the extract stage could not read it from this build's code"
        )
        if said not in self.version.warnings:
            self.version.problem(said)

    def rules[R: Rules](self, fact: Fact[R]) -> dict[str, GameRule] | None:
        """Every rule ``fact`` holds, ready to run, by branch key; ``None`` as :meth:`fact`."""
        found = self.fact(fact)
        return None if found is None else found.all()

    def rule[R: Rules](self, fact: Fact[R], key: str) -> GameRule | None:
        """The rule ``key`` of ``fact``, ready to run; ``None`` as :meth:`fact`, and ``None`` with a
        problem recorded where the build's record of the fact holds no such branch: a build read
        before the fact declared it, or a branch the fact does not read."""
        found = self.fact(fact)
        if found is None:
            return None
        if key not in found.rules:
            self.version.problem(f"{fact.name} holds no branch {key}: read the build's facts again "
                                 f"(`extract --facts-only --only {fact.name}`), or declare the branch on the fact")
            return None
        return found.rule(key)

    def refused(self, what: str, error: Exception) -> None:
        """Report that a rule run for ``what`` (``row 6``) was refused, naming the term; a :class:`ReadsSave` is the row's own answer.

        **Every catch of** :class:`RuleRefused` **ends here or re-raises**, so a
        read that broke is listed on the checklist and holds the repository off
        the changelog, never published as a removed value.
        """
        if not isinstance(error, ReadsSave):
            self.version.problem(refused_problem(type(self).__name__, what, error))
