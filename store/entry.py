"""One captured build, as the archive's register records it.

The game carries no version number -- it reads one from the server -- so a build
is identified by the ``sha256`` of its bundle. The label (``1.19``) is supplied by
hand and is an annotation, not an identity, and explicitly not an ordering: the
archive already holds ``2.28`` and ``1.19`` from two different numbering schemes,
and the newer of those two is ``1.19``. Capture order is the only usable order.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any


class Artefact(StrEnum):
    """One of the four files a capture holds, one per comparison."""

    MANIFEST = "manifest"
    ASSETS = "assets"
    RULES = "rules"
    DATA = "data"

    @property
    def filename(self) -> str:
        return f"{self.value}.json"

    @property
    def describes(self) -> str:
        """What this artefact lets a report say, for the message when it is absent."""
        return {
            Artefact.MANIFEST: "which sections the bundle gained or lost",
            Artefact.ASSETS: "what art was added, removed or redrawn",
            Artefact.RULES: "which of the game's rules changed",
            Artefact.DATA: "which rows and fields moved",
        }[self]

    def produced_by(self, label: str) -> str:
        """The command that writes this artefact, for a capture that lacks it."""
        return {
            Artefact.MANIFEST: f"python -m cli extract --version {label}",
            Artefact.ASSETS: (
                f"python -m cli extract --version {label} "
                f"--pak <that build's default.pak>"
            ),
            Artefact.RULES: f"python -m cli logic --version {label} --markdown",
            Artefact.DATA: f"python -m cli export --version {label}",
        }[self]


#: Which count in the register stands for which artefact. A count of ``None``
#: means the artefact was never captured; ``0`` would mean it was captured and
#: found empty, and conflating those two is how a report comes to say "no changes"
#: about a comparison it could not make.
COUNTS = {
    Artefact.MANIFEST: "sections",
    Artefact.ASSETS: "assets",
    Artefact.RULES: "rules",
    Artefact.DATA: "repositories",
}


@dataclass(frozen=True, slots=True)
class VersionEntry:
    """One row of ``archive/index.json``."""

    #: The hand-supplied label, e.g. ``1.19``. Also the directory name.
    label: str
    #: The bundle's `sha256`, in full. This is the identity.
    sha256: str
    #: When the capture happened, ISO-8601 to the second.
    captured: str
    #: Steam's build id, where the bundle came from a Steam install.
    steam_build: str | None = None
    #: Sections in the manifest, or ``None`` if no manifest was captured.
    sections: int | None = None
    #: Repositories in `data.json`, or ``None`` if no export was captured.
    repositories: int | None = None
    #: Assets in `assets.json`, or ``None`` if no asset list was captured.
    assets: int | None = None
    #: Deciphered rules, or ``None`` if the logic was never written out.
    rules: int | None = None
    #: Distinct image blobs this version refers to, or ``None`` if no asset list.
    blobs: int | None = None

    @property
    def short_hash(self) -> str:
        return self.sha256[:12]

    def count(self, artefact: Artefact) -> int | None:
        value = getattr(self, COUNTS[artefact])
        assert value is None or isinstance(value, int)
        return value

    def has(self, artefact: Artefact) -> bool:
        return self.count(artefact) is not None

    def to_json(self) -> dict[str, Any]:
        return {
            "label": self.label,
            "sha256": self.sha256,
            "steamBuild": self.steam_build,
            "captured": self.captured,
            "sections": self.sections,
            "repositories": self.repositories,
            "assets": self.assets,
            "rules": self.rules,
            "blobs": self.blobs,
        }

    @classmethod
    def from_json(cls, payload: dict[str, Any]) -> VersionEntry:
        """Read one row back.

        Raises:
            KeyError: If the row has no label or no hash. Both are required and
                neither can be invented -- a row without a hash cannot be matched
                against an install, and one without a label names no directory.
        """
        for required in ("label", "sha256"):
            if not payload.get(required):
                raise KeyError(
                    f"An entry in the archive index has no {required!r}: {payload}"
                )
        return cls(
            label=str(payload["label"]),
            sha256=str(payload["sha256"]),
            captured=str(payload.get("captured", "")),
            steam_build=payload.get("steamBuild"),
            sections=payload.get("sections"),
            repositories=payload.get("repositories"),
            assets=payload.get("assets"),
            rules=payload.get("rules"),
            blobs=payload.get("blobs"),
        )

    def summary(self) -> str:
        """One line for `archive list`."""
        held = " ".join(
            f"{artefact.value}:{self.count(artefact)}"
            if self.has(artefact)
            else f"{artefact.value}:-"
            for artefact in Artefact
        )
        build = self.steam_build or "-"
        return f"{self.label:<8} {self.short_hash}  {build:<10} {self.captured}  {held}"
