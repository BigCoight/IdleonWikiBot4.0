"""The digest of each thing a stored result read of one build: a section, a code fact, another input.

What a repository or a page read is recorded by name (:mod:`repos._core.reads`); a stored result is reused
while every name still gives the content it gave. One of these is made per run and digests each name once.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping

from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.fingerprint import digest_bytes, digest_json
from idleonwikibot.repos._core.read_inputs import (
    EVERY_FACT,
    JOIN,
    LABEL,
    digest_of,
    section_asked,
)
from idleonwikibot.repos._core.reads import recording
from idleonwikibot.repos._core.version import Version

#: The extraction's own record of a build, a section to its readers.
MANIFEST = "_manifest"


def _untimed(manifest: bytes) -> bytes:
    """An extraction's manifest without how long its facts took, which no repository reads and every run changes."""
    held: Json = json.loads(manifest)
    sections = held.get("sections") if isinstance(held, dict) else None
    for section in sections if isinstance(sections, list) else []:
        if isinstance(section, dict):
            section.pop("fact_seconds", None)
    return json.dumps(held, sort_keys=True).encode()


class InputDigests:
    """What ``version`` gives now for each name a result read."""

    def __init__(self, version: Version) -> None:
        self.version = version
        self._facts: dict[str, Json] | None = None
        self._sections: dict[str, str] = {}
        self._inputs: dict[str, str] = {}

    def of_fact(self, name: str) -> str:
        if self._facts is None:
            with recording(None):
                self._facts = self.version.fact_records()
        record = self._facts.get(name)
        return "absent" if record is None else digest_json(record)

    def of_section(self, name: str) -> str:
        """The digest of a section, ``missing`` where this build has none: a result that read it
        matches no build without it rather than failing the lookup."""
        if name not in self._sections:
            with recording(None):
                held = self.version.file_bytes(f"{name}.json") if self.version.has_section(name) else None
            if held is not None and name == MANIFEST:
                held = _untimed(held)
            self._sections[name] = "missing" if held is None else digest_bytes(held)
        return self._sections[name]

    def of_input(self, name: str) -> str:
        """The digest of one more input, by its name (:mod:`repos._core.read_inputs`)."""
        if name not in self._inputs:
            section = section_asked(name)
            if section is not None:
                with recording(None):
                    self._inputs[name] = str(self.version.has_section(section))
            elif name == LABEL:
                self._inputs[name] = self.version.version
            elif name == EVERY_FACT:
                self._inputs[name] = self.of_section(FACTS_SECTION)
            elif name.startswith(JOIN):
                # A join of a page's source: what it read is told beside it.
                self._inputs[name] = "join"
            else:
                self._inputs[name] = digest_of(name)
        return self._inputs[name]

    def lines(self, sections: Iterable[str], facts: Mapping[str, object], inputs: Iterable[str]) -> list[str]:
        """What a key takes of everything read, each name with its digest."""
        # A read of the whole facts section is an input of its own; a fact read by name keys as itself.
        return [
            *(f"{one}={self.of_section(one)}" for one in sorted(sections) if one != FACTS_SECTION),
            "|facts",
            *(f"{one}={self.of_fact(one)}" for one in sorted(facts)),
            "|inputs",
            *(f"{one}={self.of_input(one)}" for one in sorted(inputs)),
        ]
