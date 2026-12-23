"""A single game version: the sections it contains and how strictly to read them.

**A version is an ordinary value, not shared class state.** A reader built at
module import and stored on every repository has to parse one version, deep copy
the result out, then overwrite itself with the other -- so two versions can never
be in memory at once, and two tests in one process fight over the same globals.

Here a ``Version`` is an ordinary value. Hold two, pass them around, compare them.
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from pydantic import BaseModel

from idleonwikibot import paths
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.extract.game_values import Json, listed, mapped, records, whole
from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.store import generated_files
from idleonwikibot.repos._core.handler_sections import SCENES_SECTION
from idleonwikibot.repos._core.read_inputs import (
    EVERY_FACT,
    LABEL,
    note_section_asked,
)
from idleonwikibot.repos._core.reads import note_input, note_section

SECTIONS_ROOT = paths.SECTIONS_ROOT


class Building(Protocol):
    """What a version asks of the loader building its repositories."""

    @property
    def building(self) -> list[str]: ...


class Version:
    """One extracted game version.

    Args:
        version: The version string, matching a directory under ``sections_root``.
        sections_root: Where extracted sections live.
        strict: When true, bad values raise. When false they warn and the row is
            skipped. Lenient is the default so that one malformed row does not
            block a patch-day run; strict is for verification.

    Raises:
        FileNotFoundError: If nothing has been extracted for this version.
    """

    #: The loader building this version's repositories, once one is made: problems are filed under the
    #: repository it is building.
    loader: Building | None = None

    def __init__(
        self,
        version: str,
        sections_root: Path | None = None,
        strict: bool = False,
    ) -> None:
        self.version = version
        self.sections_root = sections_root or SECTIONS_ROOT
        self.strict = strict
        #: Where this build's sections are written; read them through :meth:`file` and :meth:`files`.
        self.directory = self.sections_root / version
        if not generated_files.place(self.directory).is_dir():
            # `<label>` rather than the version this was handed. A caller that
            # reaches here holding a bundle hash would otherwise be told to run
            # a command that creates `sections/<hash>/` and makes the mess
            # permanent: a suggestion worse than the error it follows.
            raise FileNotFoundError(
                f"No extracted sections for version {version!r} at "
                f"{self.directory}.\n"
                f"Extract that build first, under the name the archive gives it "
                f"(`archive list` prints them):\n"
                f"    python -m idleonwikibot extract --version <label>"
            )
        self._cache: dict[str, Json] = {}
        #: The same sections, as a rule reads them.
        self._read_by_rules: dict[str, GameValue] = {}
        #: Code facts already validated against their models, by name.
        self.facts_read: dict[str, BaseModel] = {}
        self._warnings: list[str] = []
        self._problems: dict[str, list[str]] = {}

    def __repr__(self) -> str:
        mode = "strict" if self.strict else "lenient"
        return f"Version({self.version!r}, {mode})"

    def sibling(self, version: str) -> Version:
        """Another build of the same store, opened the way this one was."""
        return type(self)(version, self.sections_root, self.strict)

    def section(self, name: str) -> Json:
        """Load one extracted section.

        Raises:
            SectionNotFound: If the section is absent. Returning an empty
                string here makes a section renamed by a patch produce no data,
                silently.
        """
        note_section(name)
        if name == FACTS_SECTION:
            note_input(EVERY_FACT)
        return self._loaded(name)

    def _loaded(self, name: str) -> Json:
        if name not in self._cache:
            path = self.directory / f"{name}.json"
            if not generated_files.exists(path):
                raise SectionNotFound(name, self.version)
            loaded = generated_files.read_json(path)
            self._cache[name] = loaded
            self._read_by_rules[name] = loaded
        return self._cache[name]

    def section_read_by_rules(self, name: str) -> GameValue:
        """A section as a rule reads it (``CustomLists.h``): the object :meth:`section` holds, typed as a game value.

        Raises:
            SectionNotFound: As :meth:`section`.
        """
        self.section(name)
        return self._read_by_rules[name]

    def section_map(self, name: str) -> dict[str, Json]:
        """A section that is a map (the facts section): :meth:`section`, refused if the game reshaped it."""
        return mapped(self.section(name), f"{self.version} section {name}")

    def section_list(self, name: str) -> list[Json]:
        """A section that is a list: :meth:`section`, refused if the game reshaped it."""
        return listed(self.section(name), f"{self.version} section {name}")

    def section_records(self, name: str) -> list[dict[str, Json]]:
        """A section of named records (scenes, resources): :meth:`section`, refused if an entry is not a map."""
        return records(self.section(name), f"{self.version} section {name}")

    def fact_records(self) -> dict[str, Json]:
        """Every code fact as this build's facts section holds it, by name; empty on a build without one.

        For what keeps a record as written (the history files); a repository reads a fact as its model.
        """
        return self.section_map(FACTS_SECTION) if self.has_section(FACTS_SECTION) else {}

    def fact_record(self, name: str) -> Json:
        """Fact ``name``'s record as this build's facts section holds it, or None. The caller records the ask,
        by the fact's name: the section around it is not what was read."""
        return mapped(self._loaded(FACTS_SECTION), FACTS_SECTION).get(name) if self.has_section(FACTS_SECTION) else None

    def own_label(self) -> str:
        """This build's label, for a repository that writes it in its rows; the read is recorded, since two
        builds of one bundle can carry different labels."""
        note_input(LABEL)
        return self.version

    def scene_names(self) -> dict[int, str]:
        """The game's scene names by scene number (``_scenes``); empty on a build captured without them."""
        if not self.has_section(SCENES_SECTION):
            return {}
        return {whole(row["id"], f"{SCENES_SECTION} id"): str(row["name"]) for row in self.section_records(SCENES_SECTION)}

    def file_bytes(self, name: str) -> bytes:
        """One file of this build's sections, plain whether or not it is kept compacted (:mod:`generated_files`)."""
        return generated_files.read_bytes(self.directory / name)

    def files(self) -> list[Path]:
        """This build's section files by their plain names (:func:`generated_files.json_files`)."""
        return generated_files.json_files(self.directory)

    def has_section(self, name: str) -> bool:
        note_section_asked(name)
        return generated_files.exists(self.directory / f"{name}.json")

    def available_sections(self) -> list[str]:
        return sorted(path.stem for path in self.files() if not path.stem.startswith("_"))

    def manifest(self) -> dict[str, Json]:
        """The extraction manifest, listing every candidate and its outcome.

        Raises:
            FileNotFoundError: If the version was extracted by something that did
                not write one. Every extraction run writes it, so its absence
                means the directory is not an extraction.
        """
        note_section("_manifest")
        path = self.directory / "_manifest.json"
        if not generated_files.exists(path):
            raise FileNotFoundError(f"No manifest at {path}")
        found = generated_files.read_json(path)
        return mapped(found, f"{self.version} manifest")

    # ------------------------------------------------------------------
    # Problem reporting
    # ------------------------------------------------------------------

    def problem(self, message: str) -> None:
        """Report a bad value.

        Structural failures -- a missing section, an unparseable construct -- do
        not come through here. They always raise, because they mean the code is
        broken rather than the data being messy.

        Raises:
            ValueError: In strict mode only. Otherwise the message is recorded as
                a warning and the run continues, so one bad row does not lose the
                other four hundred.
        """
        if self.strict:
            raise ValueError(f"[{self.version}] {message}")
        self._warnings.append(message)
        building = self.loader.building if self.loader is not None else []
        self._problems.setdefault(building[-1] if building else "", []).append(message)

    def adopt(self, repository: str, problems: list[str], outside: list[str]) -> None:
        """Take in the problems another process, or an earlier run, found for a repository.

        Args:
            repository: The repository they are credited to; what was recorded
                under it here is replaced.
            problems: Those recorded while it built.
            outside: Those recorded outside any build (the reference check's).
        """
        # Replaces what this process recorded under the name: the same build may
        # have run here as another repository's dependency, and the stored or
        # remote account of it is the one that counts.
        for message in self._problems.get(repository, []):
            if message in self._warnings:
                self._warnings.remove(message)
        self._problems.pop(repository, None)
        if problems:
            self._problems[repository] = list(problems)
        if outside:
            self._problems.setdefault("", []).extend(outside)
        self._warnings.extend([*problems, *outside])

    @property
    def warnings(self) -> list[str]:
        return list(self._warnings)

    def problems_by_repository(self) -> dict[str, list[str]]:
        """Every problem recorded, under the repository that was building.

        A problem is credited to the innermost repository on the loader's
        stack, so a dependency's problem is its own and not its dependent's.
        One recorded outside any build is filed under the empty name.
        """
        return {name: list(found) for name, found in sorted(self._problems.items())}

    def warning_summary(self) -> str:
        if not self._warnings:
            return f"{self.version}: no problems"
        lines = [f"{self.version}: {len(self._warnings)} problem(s)"]
        lines.extend(f"    {warning}" for warning in self._warnings)
        return "\n".join(lines)
