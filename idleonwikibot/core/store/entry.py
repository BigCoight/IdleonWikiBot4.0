"""One captured build, as the archive's register records it.

A build is identified by the ``sha256`` of its bundle. The label (``1.19``)
lives in :mod:`core.store.versions` rather than here, and is an annotation, not
an identity: the archive already holds ``2.28`` and ``1.19`` from two different
numbering schemes, and the newer of those two is ``1.19``. Capture order is the
only usable order.

Two things a register row carries that a reader cannot work out for itself:

* the **format version** -- which shape of exported data the code that produced
  this capture was writing. A comparison across two different ones is comparing
  this project's own model changes as if they were the game's, and saying so is
  the whole payoff;
* the **provenance** of each artefact -- whether it is what this code produced
  at the time, or was re-derived later from the archived bundle. Two at-the-time
  artefacts answer "what changed between these builds as this project saw them";
  two
  re-derived ones answer "what changed in the game", and a reader who cannot tell
  which they hold reads the one as the other.

Whether a capture holds its **inputs** is deliberately *not* recorded here. It is
answerable by looking at ``archive/bundles/`` and ``archive/paks/``, and a
recorded copy of a fact that is already on disk is a fact that can drift from it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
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
            Artefact.MANIFEST: f"python -m idleonwikibot extract --version {label}",
            Artefact.ASSETS: (
                f"python -m idleonwikibot extract --version {label} "
                f"--pak <that build's default.pak>"
            ),
            Artefact.RULES: f"python -m idleonwikibot logic --version {label} --markdown",
            Artefact.DATA: f"python -m idleonwikibot export --version {label}",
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

#: What a capture's ``formatVersion`` reads when nothing stamped it, which means
#: *provenance unknown: re-derive before comparing across the boundary*.
UNSTAMPED = 0


@dataclass(frozen=True, slots=True)
class VersionEntry:
    """One row of ``archive/index.json``."""

    #: The bundle's `sha256`, in full. This is the identity.
    sha256: str
    #: When the capture happened, ISO-8601 to the second.
    captured: str
    #: The directory under ``archive/`` holding this capture's derived JSON. The
    #: short hash, except for a few early captures whose directory is their label.
    #: Those are not renamed: nothing that already exists is moved to match a
    #: later convention.
    directory: str
    #: What this build is called. Resolved from ``overrides/archive/versions.toml`` when
    #: the register is read, and falls back to the short hash -- an unlabelled
    #: capture shows its hash rather than borrowing a name.
    label: str
    #: The Steam depot manifest this build came from. **This is what makes a
    #: build re-fetchable**: `download_depot 1476970 1476971 <manifest>` gets
    #: exactly these bytes back, and without it a lost capture can only be found
    #: again by matching dates on a web page. A capture recorded without one has
    #: no way home if it is ever lost.
    manifest: str | None = None
    #: The release the build's own data states, from `RANDOlist`. Kept on the
    #: entry because a capture stores four files and that section is not one of
    #: them -- so without this, the only copy lives in `generated/`, which is
    #: scratch. Naming a swept run needs it long after the scratch is gone.
    stated: str | None = None
    #: Steam's build id, where the bundle came from a Steam install.
    steam_build: str | None = None
    #: Which shape of exported data the code that captured this was writing.
    format_version: int = UNSTAMPED
    #: Which spelling of the deciphered logic that code was writing. Separate
    #: from :attr:`format_version` because a rewrite rule changes every stored
    #: rule's text while changing no exported key, so the two move
    #: independently. `UNSTAMPED` means the capture predates the counter and
    #: nobody knows what rendered it -- which is a reason to re-derive, not a
    #: reason to assume it matches.
    renderer_version: int = UNSTAMPED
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
    #: ``artefact -> what produced it``, for anything that is *not* at-capture.
    #: Absent means at-capture, which is the ordinary case and the one worth not
    #: annotating 300 times.
    provenance: dict[str, str] = field(default_factory=dict)

    @property
    def short_hash(self) -> str:
        return self.sha256[:12]

    def count(self, artefact: Artefact) -> int | None:
        value = getattr(self, COUNTS[artefact])
        assert value is None or isinstance(value, int)
        return value

    def has(self, artefact: Artefact) -> bool:
        return self.count(artefact) is not None

    def derived_from(self, artefact: Artefact) -> str | None:
        """How this artefact came to be, or ``None`` if it is at-capture."""
        return self.provenance.get(artefact.value)

    @property
    def rederived(self) -> list[Artefact]:
        """The artefacts here that are not what this code produced at the time."""
        return [one for one in Artefact if one.value in self.provenance]

    def to_json(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "sha256": self.sha256,
            "directory": self.directory,
            "manifest": self.manifest,
            "stated": self.stated,
            "steamBuild": self.steam_build,
            "captured": self.captured,
            "formatVersion": self.format_version,
            "rendererVersion": self.renderer_version,
            "sections": self.sections,
            "repositories": self.repositories,
            "assets": self.assets,
            "rules": self.rules,
            "blobs": self.blobs,
        }
        if self.provenance:
            payload["provenance"] = dict(self.provenance)
        return payload

    @classmethod
    def from_json(cls, payload: dict[str, Any], label: str | None = None) -> VersionEntry:
        """Read one row back.

        Args:
            payload: The row as ``index.json`` holds it.
            label: What the version table calls this hash. Falls back to the row's
                own ``label`` -- which is what a register written before decision
                88 carries -- and then to the short hash.

        Raises:
            KeyError: If the row has no hash. It cannot be invented, and a row
                without one cannot be matched against an install.
        """
        if not payload.get("sha256"):
            raise KeyError(f"An entry in the archive index has no 'sha256': {payload}")
        sha256 = str(payload["sha256"])
        # An older register names its directory by label and carries no
        # `directory` key. Reading that shape rather than migrating it
        # is what lets an older archive still answer -- the same tolerance the
        # mixed-shape captures need everywhere else.
        stored_label = payload.get("label")
        directory = str(payload.get("directory") or stored_label or sha256[:12])
        provenance = payload.get("provenance") or {}
        if not isinstance(provenance, dict):
            raise ValueError(f"{sha256[:12]}'s provenance is not a table: {provenance}")
        return cls(
            sha256=sha256,
            captured=str(payload.get("captured", "")),
            directory=directory,
            label=str(label or stored_label or sha256[:12]),
            manifest=payload.get("manifest"),
            stated=payload.get("stated"),
            steam_build=payload.get("steamBuild"),
            format_version=int(payload.get("formatVersion", UNSTAMPED)),
            renderer_version=int(payload.get("rendererVersion", UNSTAMPED)),
            sections=payload.get("sections"),
            repositories=payload.get("repositories"),
            assets=payload.get("assets"),
            rules=payload.get("rules"),
            blobs=payload.get("blobs"),
            provenance={str(k): str(v) for k, v in provenance.items()},
        )

    def summary(self, inputs: str = "") -> str:
        """One line for `archive list`.

        Args:
            inputs: What the capture holds beside its derived JSON, which the
                register does not record because the answer is on disk.
        """
        held = " ".join(
            f"{artefact.value}:{self.count(artefact)}"
            if self.has(artefact)
            else f"{artefact.value}:-"
            for artefact in Artefact
        )
        build = self.steam_build or "-"
        return (
            f"{self.label:<8} {self.short_hash}  {build:<10} {self.captured}  "
            f"{self.format_version:<6} {inputs:<11} {held}"
        )
