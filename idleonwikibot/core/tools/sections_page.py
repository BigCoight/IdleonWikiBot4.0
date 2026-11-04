"""``docs/sections.md``: every section of the newest build, its raw shape, the kind that fits it and the
repositories already reading it. Written by ``library`` from the build itself, so it cannot drift."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.paths import REPO_ROOT, SECTIONS_ROOT
from idleonwikibot.repos._core.declared_sections import declared_sections, value_of
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.section_kinds import fit_of, shape_of
from idleonwikibot.repos._core.version import Version

SECTIONS_FILE = REPO_ROOT / "docs" / "sections.md"
#: The marker of a build extracted whole: the extractor writes it last.
MANIFEST = "_manifest.json"
#: A table cell's column separator, escaped where a shape holds one.
BAR, ESCAPED_BAR = "|", "\\|"


def newest(root: Path = SECTIONS_ROOT) -> Version | None:
    """The newest build extracted under ``root``, in the archive's order; None where none is."""
    held = [one.label for one in Archive().in_build_order() if generated_files.exists(root / one.label / MANIFEST)]
    return Version(held[-1], root) if held else None


def readers() -> dict[str, list[str]]:
    """Each section's reading repositories, by class name, from what each declares or lists."""
    found: dict[str, set[str]] = {}
    for repository in all_repositories():
        names = {name for name, _optional in declared_sections(repository)} | set(repository.sections)
        for name in names:
            found.setdefault(name, set()).add(repository.__name__)
    return {name: sorted(held) for name, held in found.items()}


def _row(version: Version, name: str, reading: list[str]) -> str:
    value = value_of(version, Shipped, name).values
    fit = fit_of(value, f"{name.removeprefix('_').replace('.', '')}Row")
    kind = f"`{fit.declaration(name)}`" if fit else "none: refused"
    shape = shape_of(value).replace(BAR, ESCAPED_BAR)
    return f"| `{name}` | `{shape}` | {kind} | {', '.join(reading) or '--'} |"


def render(version: Version) -> str:
    """The page for ``version``."""
    reading = readers()
    names = sorted(path.stem for path in version.files() if path.name != MANIFEST)
    lines = [
        "# Sections",
        "",
        f"Every section of {version.version}, the newest build extracted, with its raw shape, the declaration"
        " that fits it (`repos/_core/section_kinds.py` says which shapes each kind accepts) and the"
        " repositories already reading it. Written by `python -m idleonwikibot library`.",
        "",
        "| Section | Shape | Declaration | Read by |",
        "| --- | --- | --- | --- |",
    ]
    lines += [_row(version, name, reading.get(name, [])) for name in names]
    return "\n".join(lines) + "\n"


def write(root: Path = SECTIONS_ROOT) -> int | None:
    """Write the page for the newest build under ``root``; its number of lines, or None where none is."""
    version = newest(root)
    if version is None:
        return None
    text = render(version)
    SECTIONS_FILE.write_text(text, encoding="utf-8", newline="\n")
    return len(text.splitlines())
