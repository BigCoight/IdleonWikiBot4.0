"""Reading the packaged-asset manifest out of a bundle."""

from __future__ import annotations

import json
from urllib.parse import quote

import pytest

from idleonwikibot.core.extract.manifest import ManifestError, Unserializer, read_manifest


def s(text: str) -> str:
    """A Haxe string: the length is of the percent-encoded form, not the text."""
    encoded = quote(text, safe="")
    return f"y{len(encoded)}:{encoded}"


# One packed image and one written entirely as cache references. This is how the
# game writes it: each string is cached on first use and referred to by index
# afterwards, so the second record names none of its own fields.
SERIALISED = (
    "ao"
    + s("position") + "i15"
    + s("size") + "z"
    + s("type") + s("IMAGE")
    + s("id") + s("assets/data/Boss6.png")
    + s("length") + "i2197"
    + s("preload") + "t"
    + "g"
    + "o"
    + "R0i2212R1zR2R3R4" + s("assets/data/Plat7.png") + "R6i2562R7f"
    + "g"
    + "h"
)


def bundle(serialised: str = SERIALISED) -> bytes:
    document = json.dumps({"name": None, "assets": serialised, "version": 2})
    return f"Cc.init=function(e){{e=Gd.parse('{document}')}};".encode()


def test_reads_both_record_shapes() -> None:
    packed, loose = read_manifest(bundle())

    assert packed.id == "assets/data/Boss6.png"
    assert packed.name == "Boss6"
    assert packed.folder == "assets/data"
    assert packed.kind == "IMAGE"
    assert packed.packed and packed.position == 15
    assert packed.bytes == 2197
    assert packed.preload

    # The second record is written entirely as cache references.
    assert loose.name == "Plat7"
    assert not loose.preload


def test_percent_encoded_paths_are_decoded() -> None:
    (asset,) = read_manifest(
        bundle(
            "ao"
            + s("id") + s("assets/a b/c.png")
            + s("type") + s("IMAGE")
            + s("position") + "i0"
            + s("length") + "i1"
            + "gh"
        )
    )
    assert asset.id == "assets/a b/c.png"


def test_loose_files_keep_their_alternative_encodings() -> None:
    (asset,) = read_manifest(
        bundle(
            "ao"
            + s("size") + "i99"
            + s("type") + s("MUSIC")
            + s("id") + s("s/a.mp3")
            + s("pathGroup") + "a" + s("s/a.mp3") + s("s/a.ogg") + "h"
            + "gh"
        )
    )
    assert not asset.packed
    assert asset.path_group == ("s/a.mp3", "s/a.ogg")
    # No length, so size is what the manifest recorded.
    assert asset.bytes == 99


def test_missing_manifest_says_so() -> None:
    with pytest.raises(ManifestError, match="No asset manifest"):
        read_manifest(b"var x = 1;")


def test_unknown_kind_is_not_quietly_accepted() -> None:
    with pytest.raises(ManifestError, match="VIDEO"):
        read_manifest(
            bundle(
                "ao"
                + s("id") + s("a.mp4")
                + s("type") + s("VIDEO")
                + s("position") + "i0"
                + s("length") + "i1"
                + "gh"
            )
        )


def test_record_that_is_neither_packed_nor_loose_is_rejected() -> None:
    with pytest.raises(ManifestError, match="neither packed"):
        read_manifest(bundle("ao" + s("id") + s("a.png") + s("type") + s("IMAGE") + "gh"))


def test_unknown_serialisation_code_raises() -> None:
    # `q` is not a code the manifest uses. Reading it as nothing would shift
    # every following field of the record by one.
    with pytest.raises(ManifestError, match="unsupported code"):
        Unserializer("ao" + s("id") + "qgh").value()


def test_dangling_string_reference_raises() -> None:
    with pytest.raises(ManifestError, match="never written"):
        Unserializer("aoR9" + s("a") + "gh").value()


def test_null_runs_in_arrays() -> None:
    assert Unserializer("ai1u3i2h").value() == [1, None, None, None, 2]
