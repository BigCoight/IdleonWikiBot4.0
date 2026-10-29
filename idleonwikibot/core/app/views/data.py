"""The data browser: one build's repositories and the rules reading each."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.app.crossref import rules_reading, section_index
from idleonwikibot.core.app.views.common import (
    _all_sections,
    _load_records,
    picker_versions,
    resolve_label,
)
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.registry import by_name

# ----------------------------------------------------------------------
# data browser
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class DataBrowserContext:
    label: str
    versions: list[VersionEntry]
    #: Every repository this capture holds, as its "Category/RepoName" key.
    repos: list[str]
    selected: str | None
    rows: dict[str, Any] | None
    #: Rules reading a section the selected repository is built from, sorted.
    #: Empty when nothing links, or when this capture has no rule set to check.
    linked_rules: list[str]


def _repo_class(key: str) -> type[AnyRepository] | None:
    try:
        return by_name(key.rsplit("/", 1)[-1])
    except KeyError:
        return None


def _crossref(version: ArchivedVersion) -> tuple[dict[str, set[str]], frozenset[str]] | None:
    """The section->rules index for one capture, or None if it cannot be built.

    Built once and shared by every repository that wants it: the section index
    is the expensive part (a pass over every rule), and it does not change
    depending on which repository is asking.
    """
    if not (version.holds(Artefact.RULES) and version.holds(Artefact.MANIFEST)):
        return None
    records, _ = _load_records(version)
    all_sections = _all_sections(version)
    return section_index(records, all_sections), all_sections


def linked_rules(version: ArchivedVersion, repo_key: str) -> list[str]:
    """Rules reading a section this repository ("Category/RepoName") is built from."""
    repo_class = _repo_class(repo_key)
    crossref = _crossref(version)
    if repo_class is None or crossref is None:
        return []
    by_section, all_sections = crossref
    return sorted(rules_reading(repo_class, by_section, all_sections))


def linked_rules_by_repo(archive: Archive, label: str) -> dict[str, list[str]]:
    """`linked_rules`, for every repository in one capture at once.

    Used for the data browser's `/api/data/<label>/links` endpoint: a browser
    is choosing between 61 repositories client-side, and computing the section
    index once here beats recomputing it on 61 separate requests.
    """
    version = archive.by_label(label)
    data: dict[str, Any] = version.read(Artefact.DATA)
    repo_classes = {key: _repo_class(key) for key in data}
    crossref = _crossref(version)
    if crossref is None:
        return {key: [] for key in data}
    by_section, all_sections = crossref
    return {
        key: sorted(rules_reading(cls, by_section, all_sections)) if cls else []
        for key, cls in repo_classes.items()
    }


def data_browser_context(
    archive: Archive, label: str | None, repo: str | None
) -> DataBrowserContext:
    """One capture's exported data, and which repository (if any) is open.

    Raises:
        MissingArtefact: If no capture holds exported data (``label`` given) or
            none in the whole archive does (``label`` omitted).
        KeyError: If ``label`` names a capture that is not in the archive.
    """
    version = archive.by_label(resolve_label(archive, label, Artefact.DATA))
    data: dict[str, Any] = version.read(Artefact.DATA)
    repos = sorted(data)
    selected = repo if repo in data else None
    return DataBrowserContext(
        label=version.label,
        versions=picker_versions(archive),
        repos=repos,
        selected=selected,
        rows=data.get(selected) if selected else None,
        linked_rules=linked_rules(version, selected) if selected else [],
    )
