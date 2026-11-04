"""The saved-rules artefact: ``_rules.json``, and reading it back.

Deciphering needs the bundle, and old bundles cannot be fetched again -- so
``logic --markdown`` (:func:`logic.markdown.write_all`) writes ``_rules.json``
beside the pages, once per version, and everything downstream reads that file
rather than the bundle: the logic diff (:mod:`diff.logic`) and the archive
(``store/capture.py``).

**These live in ``logic/`` and not in ``store/`` or ``diff/``.** ``store/``
only ever wants the ``RULES_FILE`` name for a path and the comparison itself
(``diff_rules``), while ``logic/markdown.py`` calls :func:`rules_of` and
:func:`write_rules` as part of writing the pipeline's own output. Putting them
in ``diff/`` would have made ``logic/`` reach into the comparison package for
its own artefact -- backwards from every other dependency in the codebase, and
the opposite of what moving code into its own package is for.

A saved rule keeps more than its rendered formula, which is all the notation
and structural diff compares. The rule browser shows ``Uses``, ``Reads`` and
``Inputs`` as well, and those live only on
:class:`~logic.report.Deciphered` during the decipher pass -- once a bundle is
gone they cannot be recovered, least of all by pattern-matching the rendered
text back apart, which is exactly the plausible-looking value the project's
first principle rules out. So a saved rule is now :class:`RuleRecord`, keeping
what the decipher pass actually produced. :func:`diff_rules` in
:mod:`diff.logic` is untouched -- it only ever compares formula text, and every
caller reaching for that text extracts ``.formula`` at the boundary instead.
"""

from __future__ import annotations

import json
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.game_values import Json, listed, mapped
from idleonwikibot.core.logic.report import Deciphered, Decipherer
from idleonwikibot.core.store import generated_files

#: Written beside the markdown pages, and the only thing the diff needs.
RULES_FILE = "_rules.json"


@dataclass(frozen=True, slots=True)
class RuleRecord:
    """One rewritten rule, as the decipher pass produced it."""

    formula: str
    #: Other functions this rule calls, as the rewriter recorded them.
    calls: list[str] = field(default_factory=list)
    #: Player-state (``save.``) reads.
    state: list[str] = field(default_factory=list)
    #: The formula's declared inputs, in order.
    params: list[str] = field(default_factory=list)
    #: What this rule draws, where it draws rather than decides. Saved, because
    #: a reader of an archived capture needs it as much as a reader of a live
    #: one and the bundle it was judged against is gone.
    draws: str = ""

    def to_json(self) -> dict[str, Any]:
        payload = {
            "formula": self.formula,
            "calls": self.calls,
            "state": self.state,
            "params": self.params,
        }
        # Absent rather than empty on the rules that are not presentation, which
        # is all but 41 of 1,578. Every archived capture predates this field, so
        # writing it everywhere would report the whole corpus as changed.
        if self.draws:
            payload["draws"] = self.draws
        return payload

    @classmethod
    def from_json(cls, payload: Json) -> RuleRecord:
        """Read one saved rule back.

        A bare string is a rule captured before this format existed -- the
        archive's own 1.18 and 1.19 both predate it. Read as a formula with no
        known calls, state or inputs rather than refused outright: the diff
        pipeline only ever needed the formula, so an old capture stays fully
        comparable, it just cannot show Uses/Reads/Inputs until it is
        re-captured.
        """
        if isinstance(payload, str):
            return cls(formula=payload)
        saved = mapped(payload, "saved rule")
        return cls(
            formula=str(saved["formula"]),
            calls=_texts(saved.get("calls", [])),
            state=_texts(saved.get("state", [])),
            params=_texts(saved.get("params", [])),
            draws=str(saved.get("draws", "")),
        )


def _texts(value: Json) -> list[str]:
    return [str(one) for one in listed(value, "saved rule field")]


@dataclass(frozen=True, slots=True)
class SavedRules:
    """A capture's saved rules, by name; ``detailed`` where they carry their calls, reads and inputs, which an
    older capture's bare formulas do not."""

    records: dict[str, RuleRecord]
    detailed: bool

    @classmethod
    def from_json(cls, payload: Json, what: str) -> SavedRules:
        """A saved ``rules.json`` read back; ``what`` names it in the refusal."""
        saved = mapped(payload, what)
        return cls(
            {name: RuleRecord.from_json(value) for name, value in saved.items()},
            any(isinstance(value, dict) for value in saved.values()),
        )


def records_of(decipherer: Decipherer) -> dict[str, RuleRecord]:
    """Every rule in one bundle, as ``function.rule -> RuleRecord``."""
    records: dict[str, RuleRecord] = {}
    for name, _count in decipherer.names():
        records.update(records_from(name, decipherer.decipher_all(name)))
    return records


def records_from(function: str, rules: Iterable[Deciphered]) -> dict[str, RuleRecord]:
    """The same records, from rules a caller has already deciphered.

    ``write_all`` deciphers every rule to write its page and then wanted the
    same rules again for ``_rules.json``. Asking the decipherer twice did the
    whole corpus twice -- and the per-run counts a decipherer carries, which is
    how a reader calibrates how much of a page is somebody's guess, came out at
    exactly double. That is the number this exists to fix, not the work.
    """
    return {
        f"{function}.{rule.key}": RuleRecord(
            formula=rule.formula,
            calls=rule.calls,
            state=rule.state,
            params=rule.params,
            draws=rule.draws,
        )
        for rule in rules
    }


def rules_of(decipherer: Decipherer) -> dict[str, str]:
    """Every rule in one bundle, as ``function.rule -> rewritten body``.

    A thin view over :func:`records_of` for the callers that only ever wanted
    the text -- the residue pass and the notation/structural diff.
    """
    return {name: record.formula for name, record in records_of(decipherer).items()}


def write_rules(records: dict[str, RuleRecord], destination: Path) -> Path:
    """Save a version's rules so it can be compared after its bundle is gone."""
    path = destination / RULES_FILE
    path.write_text(
        json.dumps(
            {name: record.to_json() for name, record in records.items()},
            indent=1,
            ensure_ascii=False,
            sort_keys=True,
        ),
        encoding="utf-8",
    )
    return path


def load_rules(version: str, exported_root: Path) -> dict[str, RuleRecord]:
    """Read one version's saved rules.

    Raises:
        FileNotFoundError: If that version's logic was never written out. The
            bundle is the only other source and old ones cannot be re-fetched,
            so this says how to produce it rather than guessing.
    """
    path = exported_root / version / "logic" / RULES_FILE
    if not generated_files.exists(path):
        raise FileNotFoundError(
            f"No saved logic for version {version}: {path}\n"
            f"Write it while that version's bundle is to hand:\n"
            f"    python -m idleonwikibot logic --version {version} --markdown"
        )
    payload: dict[str, Any] = json.loads(generated_files.read_bytes(path))
    return {name: RuleRecord.from_json(value) for name, value in payload.items()}
