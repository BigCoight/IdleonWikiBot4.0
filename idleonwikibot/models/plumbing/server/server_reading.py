"""ServerReading."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ServerReading(Model):
    """The newest moment a recorded server history was read (ISO 8601 UTC), None where nothing was recorded."""

    last_reading_at: str | None
