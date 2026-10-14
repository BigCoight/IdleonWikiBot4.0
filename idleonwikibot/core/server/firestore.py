"""One Firestore document over REST, and its typed values decoded.

Firestore's REST API answers with every value wrapped in its type --
``{"integerValue": "141"}``, ``{"doubleValue": 1.31}``,
``{"arrayValue": {"values": [...]}}`` -- where the web SDK the game uses hands
``firebase.js`` plain JSON. :func:`decode_document` turns the first into the
second, so what a repository or the harness reads is what the game's own code
reads.

**The wrapped form is what gets kept.** It is what the server said: it tells an
integer from a double, and it carries the document's own ``updateTime``. Decoding
is a pure function over it and can be run again; a decoded copy cannot be turned
back.

**An integer arrives as a string**, because Firestore's integers are 64-bit and
JSON's numbers are not. It is decoded to a Python ``int``, which loses nothing;
the web SDK decodes it to a JavaScript number, which is what the game computes
with.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from typing import Any

#: The game's Firebase project, as ``firebase.js`` names it.
PROJECT = "idlemmo"

#: The web API key ``firebase.js`` ships. It identifies the project to Google's
#: APIs and is public by design -- every copy of the game carries it. It
#: authorises nothing on its own: what a request may read is decided by the
#: project's security rules and the ID token sent beside it.
API_KEY = "AIzaSyAU62kOE6xhSrFqoXQPv6_WHxYilmoUxDk"

#: Where a document of the default database is read.
DOCUMENTS_URL = (
    f"https://firestore.googleapis.com/v1/projects/{PROJECT}"
    "/databases/(default)/documents"
)

#: How long one request may take before the run gives up on it.
TIMEOUT = 30.0

#: Sends one request and returns the status and body. The network is reached
#: only through one of these, so a test hands in recorded responses instead.
Opener = Callable[[urllib.request.Request], tuple[int, bytes]]


class ServerError(Exception):
    """The server answered, and the answer was not a document."""


def read_only(opener: Opener) -> Opener:
    """``opener``, refusing any Firestore request that is not a ``GET``.

    The bot only reads. Firebase Auth's own sign-in and token requests go to
    other hosts and pass.
    """

    def guarded(request: urllib.request.Request) -> tuple[int, bytes]:
        host = urllib.parse.urlsplit(request.full_url).hostname
        if host == "firestore.googleapis.com" and request.get_method() != "GET":
            raise ServerError(f"a {request.get_method()} to Firestore: the bot only reads")
        return opener(request)

    return guarded


def url(path: str) -> str:
    """The REST address of one document, ``collection/document``."""
    collection, _, document = path.partition("/")
    if not collection or not document or "/" in document:
        raise ValueError(f"{path!r} is not `collection/document`")
    quoted = "/".join(
        urllib.parse.quote(part, safe="") for part in (collection, document)
    )
    return f"{DOCUMENTS_URL}/{quoted}?key={API_KEY}"


def urlopen(request: urllib.request.Request) -> tuple[int, bytes]:
    """The real network, answering a refusal with its body rather than raising.

    A 403 from Firestore is a JSON body naming the reason, and that reason is
    what gets recorded; ``urllib`` would otherwise raise and drop it.
    """
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:  # noqa: S310 -- fixed https host
            return int(response.status), bytes(response.read())
    except urllib.error.HTTPError as refused:
        return int(refused.code), bytes(refused.read())


def get(path: str, token: str | None, opener: Opener = urlopen) -> tuple[int, Any]:
    """Read one document as the server sends it.

    Args:
        path: ``collection/document``.
        token: A Firebase ID token, or None to read as nobody. Documents the
            security rules keep to signed-in users answer 403 without one.
        opener: The network, or a stand-in for it.

    Returns:
        The HTTP status and the parsed JSON body -- a document on 200, Google's
        error object otherwise. Nothing is decoded here.

    Raises:
        ServerError: If the body is not JSON at all.
    """
    request = urllib.request.Request(url(path), method="GET")  # noqa: S310 -- fixed https host
    if token is not None:
        request.add_header("Authorization", f"Bearer {token}")
    status, body = opener(request)
    try:
        return status, json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ServerError(f"{path}: HTTP {status}, and the body is not JSON") from error


def decode_value(value: dict[str, Any]) -> Any:
    """One typed Firestore value as plain JSON.

    Raises:
        ServerError: On a type this does not know. Firestore also has
            timestamps, references, geo points and bytes; none occurs in the
            documents read, and one that appears is a change to be looked at
            rather than a value to be guessed.
    """
    if len(value) != 1:
        raise ServerError(f"a Firestore value has one type key, not {sorted(value)}")
    ((kind, held),) = value.items()
    if kind == "integerValue":
        return int(held)
    if kind in ("doubleValue", "stringValue", "booleanValue"):
        return held
    if kind == "nullValue":
        return None
    if kind == "arrayValue":
        return [decode_value(one) for one in held.get("values", [])]
    if kind == "mapValue":
        return decode_fields(held.get("fields", {}))
    raise ServerError(f"a Firestore value of type {kind!r}, which nothing here reads")


def decode_fields(fields: dict[str, Any]) -> dict[str, Any]:
    """A document's or a map's fields, each decoded."""
    return {name: decode_value(value) for name, value in fields.items()}


def decode_document(document: dict[str, Any]) -> dict[str, Any]:
    """A whole REST document's fields, as the client SDK's ``data()`` returns them."""
    return decode_fields(document.get("fields", {}))
