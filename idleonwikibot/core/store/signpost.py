"""The one file in a capture that says, in its name, which build this is.

A capture's directory is the first twelve characters of its bundle's sha256,
because the hash is what identifies a build (decision 27) and the label is an
annotation that lives in `versions.toml` (decision 88). That is right and stays:
renaming a build touches no archived byte, and a re-capture under a corrected
name cannot leave two directories for one bundle.

It is also unbrowsable. `archive/399de2ced67d/` says nothing to a person
scrolling the repository, and the depot sweep is turning one such directory into
a hundred and fifty.

So each capture carries a signpost: an otherwise empty markdown file **named
after the label**, `1.20.md`, sitting beside the artefacts. The name is the
whole point -- a directory listing answers the question without opening
anything. Renaming a build renames this file and nothing else, which costs a few
hundred bytes rather than the nineteen megabytes a directory move would, so
decision 88's property survives intact.

The maintainer's design, 2026-08-28, offered three ways to make the archive
browsable and taking none of them: keep the hash, and leave a stub in the
directory that says the version.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.store.entry import VersionEntry

#: What marks a file as a signpost rather than something archived. Every
#: artefact in a capture is `.json`, so the extension alone is unambiguous, and
#: a stale signpost must be removable without knowing what it was called.
SUFFIX = ".md"


def write(directory: Path, entry: VersionEntry, label: str) -> Path | None:
    """Put the signpost in one capture's directory, replacing any earlier one.

    Returns the file written, or None when the directory is not there -- a
    capture whose artefacts have been removed is not a place to leave a note.
    """
    if not directory.is_dir():
        return None
    for stale in directory.glob(f"*{SUFFIX}"):
        stale.unlink()
    path = directory / f"{label}{SUFFIX}"
    path.write_text(_text(entry, label), encoding="utf-8")
    return path


def clear(directory: Path) -> None:
    """Remove the signpost, for a capture that no longer has a name."""
    if directory.is_dir():
        for stale in directory.glob(f"*{SUFFIX}"):
            stale.unlink()


def _text(entry: VersionEntry, label: str) -> str:
    """What the signpost says once somebody opens it.

    The re-fetch command is the reason this has a body at all. A capture holds
    the bundle and the pak, but if those ever go the way the archive went on
    2026-08-28, the manifest id is what gets them back -- and it should be
    readable from inside the thing it would restore.
    """
    rows = [
        ("bundle sha256", entry.sha256),
        ("Steam manifest", entry.manifest or "not recorded"),
        ("Steam build", entry.steam_build or "not recorded"),
        ("states", entry.stated or "nothing"),
        ("captured", entry.captured),
    ]
    lines = [
        f"# {label}",
        "",
        f"This directory is `{entry.directory}` -- the first twelve characters of",
        "the bundle's sha256, which is what identifies a build. The name above is",
        "an annotation and lives in `idleonwikibot/overrides/versions.toml`; this",
        "file carries it here so a directory listing answers the question.",
        "",
        "| | |",
        "|---|---|",
        *(f"| {name} | {value} |" for name, value in rows),
    ]
    if entry.manifest is not None:
        lines += [
            "",
            "Steam still serves this manifest. To get these exact bytes again:",
            "",
            "```",
            f"python -m idleonwikibot recover --run --manifest {entry.manifest}",
            "```",
        ]
    return "\n".join(lines) + "\n"
