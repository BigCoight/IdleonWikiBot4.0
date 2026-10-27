"""A join a page needs: game rows joined with an override or another repository, for one build.

A View is built only for the build being sent, through ``Source.repo`` as any repository is.
**It is never exported, stored or diffed**: the registry leaves it out, so an override edit
never reads as a game change in the changelog, and an old build is never re-read through
today's overrides. A join of game data that belongs together, seen by the changelog and
History, is a ``Combined`` instead.
"""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository


class View[M: Model](Repository[M]):
    """A page's join, built for the build being sent and never exported."""
