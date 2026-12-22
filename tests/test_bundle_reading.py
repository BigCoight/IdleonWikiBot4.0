"""What the picture commands ask of a bundle is worked out once, and asked again of another bundle."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.manifest import Asset
from idleonwikibot.core.store import bundle_reading


def test_a_bundle_is_read_once_and_another_is_read_for_itself(monkeypatch: pytest.MonkeyPatch) -> None:
    read: list[bytes] = []

    def manifest(source: bytes) -> list[Asset]:
        read.append(source)
        return []

    monkeypatch.setattr(bundle_reading, "read_manifest", manifest)
    first, second = b"one bundle", b"another"
    held = bundle_reading.layout(first)
    assert bundle_reading.layout(bytes(bytearray(first))) is held
    assert bundle_reading.layout(second) is not held
    assert read == [first, second]
