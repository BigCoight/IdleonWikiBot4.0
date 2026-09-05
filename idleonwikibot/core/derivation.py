"""What this checkout's deriving code is, as something an artefact can record.

Every artefact under ``generated/`` is a capture put through some of this
package. The bundle says what went *in*; this says what came *out* of it, and an
artefact that does not record it cannot be told from one made a month ago.

**The two version counters cannot answer this.** ``format_version`` and
``renderer_version`` are assigned at merge, so on a branch they never move --
and every artefact read there is served from before the branch's own changes,
silently, with a line saying the cache was read. That put 25 pages of
`Changelog/1.20` on the wiki carrying data the branch had already fixed,
including the 173 companions it had shown were 4. A commit hash is the opposite
failure: nearly every commit would invalidate everything, most of them without
touching a line that decides what an artefact holds.

So the key is the deriving source itself. It is exact in the direction that
matters -- source that has not moved is an artefact that is served, source that
has is a rebuild -- and deliberately blunt in the other: a comment or a blank
line in any of these trees costs one rebuild. That is the trade the archive
already states in its own words: *assuming an artefact on disk was made by this
code costs a reader a wrong number, where assuming it was not costs one
rebuild.*

**Two scopes, because two artefacts are made by different halves.** Extracted
sections are the game's own tables read out of the bundle: no model touches
them, and a model that changes must not cost a re-extraction of all 51 captures.
A re-derivation is the whole pipeline, so everything counts.
"""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from functools import cache
from pathlib import Path

from idleonwikibot.paths import PACKAGE_ROOT

#: Files whose contents can change what an artefact holds. ``.toml`` is here for
#: ``overrides/``, which is where every hand-worked fact lives.
DERIVING_SUFFIXES = (".py", ".toml")

#: What decides the JSON under ``generated/sections/``: the passes that read the
#: bundle, and the hand-worked facts they read alongside it.
EXTRACTING: tuple[str, ...] = ("core/extract", "overrides")

#: What decides a whole re-derivation -- the sections, then the models the rows
#: are parsed into, the repositories that assemble them, and the two writers.
DERIVING: tuple[str, ...] = (
    *EXTRACTING,
    "models",
    "repos",
    "core/export",
    "core/logic",
)


@cache
def fingerprint(
    trees: Sequence[str] = DERIVING, root: Path = PACKAGE_ROOT
) -> str:
    """Twelve hex characters standing for the contents of those trees.

    The path is hashed alongside the bytes, so moving a file between two trees
    changes the answer even when nothing in it did.
    """
    digest = hashlib.sha256()
    for where in trees:
        for path in sorted((root / where).rglob("*")):
            if path.suffix not in DERIVING_SUFFIXES or "__pycache__" in path.parts:
                continue
            digest.update(path.relative_to(root).as_posix().encode("utf-8"))
            digest.update(path.read_bytes())
    return digest.hexdigest()[:12]


def extracting() -> str:
    """What made a directory of sections."""
    return fingerprint(EXTRACTING)


def deriving() -> str:
    """What made a re-derivation."""
    return fingerprint(DERIVING)
