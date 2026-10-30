"""The rows of ``overrides/names/repo_identity``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class RepoIdentityIdentity(OverrideRow):
    """A row of ``[[identity]]``."""

    repositories: list[str]
    subject: str
    evidence: str


class RepoIdentityFile(OverrideFile):
    """``overrides/names/repo_identity``."""

    stem: ClassVar[str] = "repo_identity"

    identity: list[RepoIdentityIdentity] = []
