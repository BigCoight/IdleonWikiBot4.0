"""The game's asset manifest.

OpenFL embeds a list of every packaged asset near the top of the bundle, inside
``ManifestResources.init``, as a JSON object whose ``assets`` field is a
Haxe-serialised array of records::

    {"name":null,"assets":"aoy8:positioni15y4:sizezy4:typey5:IMAGE...","version":2}

Each record gives an asset's path, its kind, and where in the packed data file
it lives. What the manifest does *not* give is any indication of what an asset
depicts: ``Ccards27.png`` is a card, but which card is a question for the game
data, and answering it is :mod:`repos.misc.asset_repo`'s job.

The serialised form is parsed rather than pattern-matched, so a change to the
record shape is a loud failure instead of a silently shorter list.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import PurePosixPath
from urllib.parse import unquote

from idleonwikibot.core.extract.errors import ExtractionError

#: The manifest is the only JSON literal of this shape in the bundle.
OPENER = '{"name":'

#: Asset kinds OpenFL uses. Anything else means the game gained a new one and
#: the catalogue should be looked at rather than quietly extended.
KINDS = frozenset({"IMAGE", "MUSIC", "SOUND", "TEXT", "BINARY", "FONT", "TEMPLATE"})


class ManifestError(ExtractionError):
    """The asset manifest could not be read.

    Deliberately not :class:`~extract.errors.UnsupportedConstruct`: that one
    carries a tree-sitter node type, and nothing here is JavaScript. The
    manifest is a serialised string sitting inside a string literal.
    """


@dataclass(frozen=True, slots=True)
class Asset:
    """One packaged asset.

    Assets come two ways. Most are packed end to end into one data file and
    carry a ``position``/``length`` pair saying where in it they start; audio
    ships as loose files instead, with a ``path_group`` of interchangeable
    encodings and no position at all.
    """

    #: Full path as the game refers to it, e.g. ``assets/data/Ccards27.png``.
    id: str
    #: One of :data:`KINDS`.
    kind: str
    #: Size in bytes, as the manifest records it.
    size: int
    #: Whether the game loads it up front.
    preload: bool
    #: Byte offset into the packed data file, for packed assets.
    position: int | None = None
    #: Length in the packed data file, for packed assets.
    length: int | None = None
    #: Equivalent files, for assets shipped in several encodings.
    path_group: tuple[str, ...] = ()

    @property
    def packed(self) -> bool:
        return self.position is not None

    @property
    def bytes(self) -> int:
        """How large the asset is, however the manifest chose to record it."""
        return self.length if self.length else self.size

    @property
    def name(self) -> str:
        """The bare filename, no directory and no extension.

        This is the handle the game's own code uses -- ``getExternalImage`` is
        called with ``"Boss6.png"``, and the data tables name images without any
        extension at all.
        """
        return PurePosixPath(self.id).stem

    @property
    def folder(self) -> str:
        """The directory the asset sits in, e.g. ``assets/data``."""
        return str(PurePosixPath(self.id).parent)


# ----------------------------------------------------------------------
# Haxe unserialiser
# ----------------------------------------------------------------------


class Unserializer:
    """The subset of ``haxe.Serializer``'s format the manifest uses.

    Deliberately partial. Every code the manifest actually contains is handled;
    every other code raises, because a value silently read as ``None`` would
    shift each following field of the record by one.
    """

    def __init__(self, text: str) -> None:
        self.text = text
        self.at = 0
        #: Strings are written once and referred to by index afterwards.
        self.cache: list[str] = []

    # -- primitives ----------------------------------------------------

    def _fail(self, what: str) -> ManifestError:
        near = self.text[max(0, self.at - 40) : self.at + 40]
        return ManifestError(f"{what} at offset {self.at}, near: {near!r}")

    def _digits(self, signed: bool = True) -> str:
        start = self.at
        if signed and self.at < len(self.text) and self.text[self.at] == "-":
            self.at += 1
        while self.at < len(self.text) and self.text[self.at].isdigit():
            self.at += 1
        if self.at == start:
            raise self._fail("expected a number")
        return self.text[start : self.at]

    def _string(self) -> str:
        """``y<length>:<percent-encoded text>``."""
        length = int(self._digits(signed=False))
        if self.text[self.at] != ":":
            raise self._fail("expected ':' after a string length")
        self.at += 1
        raw = self.text[self.at : self.at + length]
        self.at += length
        value = unquote(raw)
        self.cache.append(value)
        return value

    # -- values --------------------------------------------------------

    def value(self) -> object:
        """One value, from the single letter that says what kind it is.

        Haxe's serialisation writes a type code and then the payload, so reading
        it is one dispatch per value. ``R`` is a back-reference into the strings
        already seen, which is why they are kept as this walks.

        Raises:
            ValueError: On a code this does not handle. The manifest is 17,936
                entries and a silently skipped one is an asset that vanishes.
        """
        code = self.text[self.at]
        self.at += 1
        if code == "y":
            return self._string()
        if code == "R":
            index = int(self._digits(signed=False))
            try:
                return self.cache[index]
            except IndexError:
                raise self._fail(f"string reference {index} was never written") from None
        if code == "i":
            return int(self._digits())
        if code == "z":
            return 0
        if code == "d":
            start = self.at
            while self.at < len(self.text) and (
                self.text[self.at].isdigit() or self.text[self.at] in "-+.eE"
            ):
                self.at += 1
            return float(self.text[start : self.at])
        if code == "n":
            return None
        if code == "t":
            return True
        if code == "f":
            return False
        if code == "o":
            return self._object()
        if code == "a":
            return self._array()
        self.at -= 1
        raise self._fail(f"unsupported code {code!r}")

    def _object(self) -> dict[str, object]:
        fields: dict[str, object] = {}
        while self.text[self.at] != "g":
            key = self.value()
            if not isinstance(key, str):
                raise self._fail(f"object key was {type(key).__name__}, not a string")
            fields[key] = self.value()
        self.at += 1  # past 'g'
        return fields

    def _array(self) -> list[object]:
        items: list[object] = []
        while self.text[self.at] != "h":
            if self.text[self.at] == "u":  # a run of nulls
                self.at += 1
                items.extend([None] * int(self._digits(signed=False)))
                continue
            items.append(self.value())
        self.at += 1  # past 'h'
        return items


# ----------------------------------------------------------------------
# reading it out of the bundle
# ----------------------------------------------------------------------


def _literal(source: str) -> str:
    """The manifest's JSON, lifted out of the single-quoted JS string holding it."""
    try:
        start = source.index(OPENER)
    except ValueError:
        raise ManifestError(
            "No asset manifest in the bundle: expected a JSON literal starting "
            f"{OPENER!r} inside ManifestResources.init."
        ) from None

    at = start
    while True:
        at = source.index("'", at + 1)
        # A quote is the end of the string unless it is itself escaped.
        backslashes = 0
        while source[at - 1 - backslashes] == "\\":
            backslashes += 1
        if backslashes % 2 == 0:
            return source[start:at]


def read_manifest(source: bytes) -> list[Asset]:
    """Every asset the game ships, in the order the manifest lists them.

    Raises:
        ManifestError: If the manifest is missing, does not hold asset records,
            or contains a serialised form this does not understand.
    """
    text = source.decode("utf-8", "replace")
    document = json.loads(_literal(text).replace("\\'", "'"))
    serialised = document.get("assets")
    if not isinstance(serialised, str):
        raise ManifestError("The manifest has no 'assets' field.")

    records = Unserializer(serialised).value()
    if not isinstance(records, list) or not records:
        raise ManifestError("The manifest's 'assets' field is not a non-empty array.")

    assets: list[Asset] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ManifestError(f"Asset {index} is {type(record).__name__}, not a record.")
        try:
            identifier = record["id"]
            kind = record["type"]
        except KeyError as missing:
            raise ManifestError(f"Asset {index} has no {missing} field.") from None
        if not isinstance(identifier, str) or not isinstance(kind, str):
            raise ManifestError(f"Asset {index} has a non-string id or type.")
        if kind not in KINDS:
            raise ManifestError(
                f"Asset {index} ({identifier}) has kind {kind!r}, which OpenFL did "
                "not have when this was written. Check what it means before adding "
                "it to KINDS."
            )
        group = record.get("pathGroup")
        if record.get("position") is None and group is None:
            raise ManifestError(
                f"Asset {index} ({identifier}) is neither packed (no position) nor "
                "a loose file (no pathGroup)."
            )
        assets.append(
            Asset(
                id=identifier,
                kind=kind,
                size=_count(record.get("size")),
                preload=bool(record.get("preload")),
                position=(
                    None if record.get("position") is None
                    else _count(record.get("position"))
                ),
                length=None if group is not None else _count(record.get("length")),
                path_group=tuple(str(p) for p in group) if isinstance(group, list) else (),
            )
        )
    return assets


def _count(value: object) -> int:
    """A manifest number. ``z`` (zero) reads back as ``0``, absent reads as zero."""
    if value is None:
        return 0
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ManifestError(f"Expected a number, got {value!r}.")
    return int(value)
