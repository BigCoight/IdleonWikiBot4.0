"""A single game version: the sections it contains and how strictly to read them.

3.0 had no such object. A ``CodeReader`` was built at module import, stored on every
repository as class state, and ``compareVersions`` had to parse one version, deep
copy the result out, then overwrite that shared state with the other version. Two
versions could never be in memory at once, and two tests in one process fought over
the same globals.

Here a ``Version`` is an ordinary value. Hold two, pass them around, compare them.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.errors import SectionNotFound

SECTIONS_ROOT = paths.SECTIONS_ROOT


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

    def __init__(
        self,
        version: str,
        sections_root: Path | None = None,
        strict: bool = False,
    ) -> None:
        self.version = version
        self.sections_root = sections_root or SECTIONS_ROOT
        self.strict = strict
        self.directory = self.sections_root / version
        if not self.directory.is_dir():
            # `<label>` rather than the version this was handed. A caller that
            # reached here holding a bundle hash -- which is what bare `logic`
            # did before decision 191 -- would otherwise be told to run a
            # command that creates `sections/<hash>/` and makes the mess
            # permanent. The suggestion was worse than the error.
            raise FileNotFoundError(
                f"No extracted sections for version {version!r} at "
                f"{self.directory}.\n"
                f"Extract that build first, under the name the archive gives it "
                f"(`archive list` prints them):\n"
                f"    python -m idleonwikibot extract --version <label>"
            )
        self._cache: dict[str, Any] = {}
        self._warnings: list[str] = []

    def __repr__(self) -> str:
        mode = "strict" if self.strict else "lenient"
        return f"Version({self.version!r}, {mode})"

    def section(self, name: str) -> Any:
        """Load one extracted section.

        Raises:
            SectionNotFound: If the section is absent. 3.0 returned an empty string
                here, so a section renamed by a patch silently produced no data.
        """
        if name not in self._cache:
            path = self.directory / f"{name}.json"
            if not path.is_file():
                raise SectionNotFound(name, self.version)
            self._cache[name] = json.loads(path.read_text(encoding="utf-8"))
        return self._cache[name]

    def has_section(self, name: str) -> bool:
        return (self.directory / f"{name}.json").is_file()

    def available_sections(self) -> list[str]:
        return sorted(
            path.stem
            for path in self.directory.glob("*.json")
            if not path.stem.startswith("_")
        )

    def manifest(self) -> dict[str, Any]:
        """The extraction manifest, listing every candidate and its outcome.

        Raises:
            FileNotFoundError: If the version was extracted by something that did
                not write one. Every extraction run writes it, so its absence
                means the directory is not an extraction.
        """
        path = self.directory / "_manifest.json"
        if not path.is_file():
            raise FileNotFoundError(f"No manifest at {path}")
        manifest: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        return manifest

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

    @property
    def warnings(self) -> list[str]:
        return list(self._warnings)

    def warning_summary(self) -> str:
        if not self._warnings:
            return f"{self.version}: no problems"
        lines = [f"{self.version}: {len(self._warnings)} problem(s)"]
        lines.extend(f"    {warning}" for warning in self._warnings)
        return "\n".join(lines)
