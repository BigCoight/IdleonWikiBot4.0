"""The README of each override folder, built from its files' own headers.

Every hand-kept file under ``overrides/<folder>/`` opens with the check it rests on
(``CHECKED BY:``) or why it has none (``NOT CHECKABLE:``), and says whether code writes
it (``WRITTEN BY CODE:``). A folder's README is one row per file: what it controls (the
header's first sentence), the modules that read it, who writes it and its check. The
README is generated, so its counts cannot go stale; ``tests/test_override_readmes.py``
fails when one differs from what this renders.

Run ``python -m idleonwikibot.core.tools.reports.override_readmes`` to rewrite them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from idleonwikibot.paths import OVERRIDES_DIR, PACKAGE_ROOT
from idleonwikibot.repos._core.overrides.files import file_models
from idleonwikibot.repos._core.overrides.loader import FOLDER_OF, SPLIT_STEMS

#: What a file in each folder claims, the rule that sorts a file into it.
CLAIMS = {
    "names": "*this thing is identified as X*, and the identification needs evidence.",
    "tables": "the game ships no data for this, so a person wrote it down; the bundle can contradict it.",
    "sprites": "which sheet is which monster, and how it is cut.",
    "layout": "where you would rather look for something; it can only be wrong about what is useful.",
    "archive": "what a build is called.",
    "wiki": "how the wiki writes something this project already holds; only the wiki can contradict it.",
}

TAGS = ("CHECKED BY:", "NOT CHECKABLE:")
README = "README.md"


@dataclass(frozen=True)
class Row:
    """One override file as its folder's README lists it."""

    stem: str
    controls: str
    readers: tuple[str, ...]
    written: str
    check: str

    def line(self) -> str:
        name = f"`{self.stem}/`" if self.stem in SPLIT_STEMS else f"`{self.stem}.toml`"
        read = ", ".join(f"`{one}`" for one in self.readers) or "--"
        return f"| {name} | {self.controls} | {read} | {self.written} | {self.check} |"


def rows(folder: str, root: Path = OVERRIDES_DIR) -> list[Row]:
    """Every file of ``folder``, in stem order."""
    sources = _sources()
    out = []
    for stem in sorted(one for one, held in FOLDER_OF.items() if held == folder):
        header = _header(root / folder / (f"{stem}/{README}" if stem in SPLIT_STEMS else f"{stem}.toml"))
        out.append(Row(stem, _controls(header), _readers(stem, sources), _written(header), _check(header)))
    return out


def render(folder: str, root: Path = OVERRIDES_DIR) -> str:
    """The README of ``folder``."""
    held = rows(folder, root)
    return "\n".join([
        f"# `overrides/{folder}/`",
        "",
        f"A file here claims {CLAIMS[folder]}",
        "",
        f"{len(held)} files. Generated from each file's header by "
        "`python -m idleonwikibot.core.tools.reports.override_readmes`; edit the header, not this table.",
        "",
        "| File | What it controls | Read by | Written by code | Check |",
        "| --- | --- | --- | --- | --- |",
        *(one.line() for one in held),
        "",
    ])


def unchecked(root: Path = OVERRIDES_DIR) -> list[str]:
    """Each override file whose header states neither its check nor why it has none."""
    return [f"{folder}/{one.stem}" for folder in CLAIMS for one in rows(folder, root) if not one.check]


def write(root: Path = OVERRIDES_DIR) -> list[Path]:
    """Rewrite every folder's README; the paths written."""
    written = []
    for folder in CLAIMS:
        path = root / folder / README
        path.write_text(render(folder, root), encoding="utf-8", newline="\n")
        written.append(path)
    return written


def _header(path: Path) -> list[str]:
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if path.suffix == ".toml" and not line.startswith("#"):
            break
        lines.append(line.lstrip("#").strip())
    return lines


def _tagged(line: str) -> bool:
    return line.startswith((*TAGS, "WRITTEN BY CODE:"))


def _controls(header: list[str]) -> str:
    said: list[str] = []
    for line in header:
        if not line or _tagged(line):
            if said:
                break
            continue
        said.append(line.lstrip("# ").strip())
        if line.endswith((".", ":")):
            break
    return _cell(" ".join(said))


def _check(header: list[str]) -> str:
    for at, line in enumerate(header):
        if line.startswith(TAGS):
            said = [line]
            for more in header[at + 1:]:
                if not more or _tagged(more):
                    break
                said.append(more)
            return _cell(" ".join(said))
    return ""


def _written(header: list[str]) -> str:
    for line in header:
        if line.startswith("WRITTEN BY CODE:"):
            word = line.removeprefix("WRITTEN BY CODE:").strip().split(" ")[0].strip(".,")
            return "no" if word.lower() == "no" else "yes"
    return "--"


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


@cache
def _sources() -> dict[str, str]:
    return {path.relative_to(PACKAGE_ROOT.parent).as_posix(): path.read_text(encoding="utf-8")
            for path in PACKAGE_ROOT.rglob("*.py")
            if "repos/_core/overrides/loader.py" not in path.as_posix() and "/models/overrides/" not in path.as_posix()}


def _readers(stem: str, sources: dict[str, str]) -> tuple[str, ...]:
    """The modules that read ``stem``: through ``load`` or ``path_of``, by its file name, by a constant naming it, or
    by its model (``models/overrides/``)."""
    quoted = rf"""["']{re.escape(stem)}["']"""
    typed = file_models().get(stem)
    model = re.compile(rf"\b{typed.__name__}\b") if typed is not None else None
    asked = re.compile(rf"""(?:load|path_of)\(\s*{quoted}|["']{re.escape(stem)}\.toml["']"""
                       rf"""|^\s*\w+(?:\s*:\s*[^=\n]+)?\s*=\s*{quoted}\s*$""", re.MULTILINE)
    return tuple(sorted(path.removeprefix("idleonwikibot/") for path, text in sources.items()
                        if (stem in text and asked.search(text)) or (model is not None and model.search(text))))


if __name__ == "__main__":
    for one in write():
        print(one)
