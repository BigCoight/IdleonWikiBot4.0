"""What the wiki client raises.

Kept apart from the client so the parts of it that live in their own modules
raise the same two errors the client does.
"""

from __future__ import annotations


class WikiError(RuntimeError):
    """The wiki refused, or answered something this cannot read."""


class Refused(WikiError):
    """The client will not send this, whatever the caller asked for."""
