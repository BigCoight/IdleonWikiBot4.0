"""Signing the bot in, with a refresh token or with email and password, headless.

**Two credential forms.** The client offers Google, email-and-password and
Apple sign-in, and Steam through a custom token minted by a running Steam
client; of those, only email and password signs in from a script with nothing
else running. The game cannot create new accounts, so the bot signs in to an
existing, Google-linked account with the **refresh token** Firebase hands a
signed-in browser. Firebase's token service exchanges it for an ID token that
Firestore accepts for an hour, with the client's public API key. When a file
holds both forms, the refresh token is used.

**One sign-in per run.** The ID token is never kept. When the token service
answers with a different refresh token, :func:`write_back` replaces the
``refresh_token`` line in the credentials file; the file is the one place a
secret lives.

**The credentials follow the wiki uploader's rule** -- a TOML file beside the
checkout, never inside a working tree, refused by
:func:`~idleonwikibot.core.credentials_file.check_safe` when it is somewhere a
secret escapes from -- in a file of its own, :data:`CREDENTIALS`::

    refresh_token = "..."

or ``email`` and ``password``, at the top or under a ``[server]`` table.
**No value is ever printed**, and no message quotes the file.
"""

from __future__ import annotations

import json
import os
import re
import tempfile
import tomllib
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.credentials_file import (
    CredentialsProblem,
    check_safe,
    credentials_home,
)
from idleonwikibot.core.server.firestore import API_KEY, Opener, urlopen

#: What the server credentials file is called, beside the checkout.
CREDENTIALS = "idleon-server-credentials.toml"

#: The environment variable naming a credentials file kept somewhere else.
CREDENTIALS_VAR = "IDLEON_SERVER_CREDENTIALS"

#: Firebase Auth's email-and-password sign-in.
SIGN_IN_URL = (
    f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"
)

#: Firebase's token service: a refresh token for an ID token.
REFRESH_URL = f"https://securetoken.googleapis.com/v1/token?key={API_KEY}"


class SignInRefused(Exception):
    """Firebase Auth did not sign the account in. Carries Google's reason code."""


def credentials_file() -> Path:
    """The file a run reads when none is named: the variable's, else the default."""
    named = os.environ.get(CREDENTIALS_VAR)
    return Path(named) if named else credentials_home(CREDENTIALS)


@dataclass(frozen=True)
class Credentials:
    """What one credentials file holds. ``repr`` shows no value."""

    path: Path
    email: str = field(default="", repr=False)
    password: str = field(default="", repr=False)
    refresh_token: str = field(default="", repr=False)


def read_credentials(path: Path) -> Credentials:
    """The credentials one file holds, checked before it is opened.

    Raises:
        CredentialsProblem: If the file is missing, kept somewhere unsafe, not
            TOML, or holds neither a `refresh_token` nor an `email` and
            `password`. The message names the file and the missing key, never
            a value.
    """
    if not path.is_file():
        raise CredentialsProblem(f"no server credentials file at {path}")
    check_safe(path)
    try:
        # `utf-8-sig`: Windows editors write a byte order mark, which plain
        # UTF-8 keeps glued to the first key.
        found = tomllib.loads(path.read_text(encoding="utf-8-sig"))
    except tomllib.TOMLDecodeError as error:
        raise CredentialsProblem(
            f"{path} is not readable as TOML (at line {getattr(error, 'lineno', '?')})"
        ) from None
    table = found.get("server", found)
    if not isinstance(table, dict):
        raise CredentialsProblem(f"{path}: `server` is not a table")
    held = Credentials(
        path,
        str(table.get("email") or ""),
        str(table.get("password") or ""),
        str(table.get("refresh_token") or ""),
    )
    if held.refresh_token:
        return held
    for key, value in (("email", held.email), ("password", held.password)):
        if not value:
            raise CredentialsProblem(
                f"{path} has no `refresh_token`, and no `{key}` to sign in with"
            )
    return held


def write_back(path: Path, token: str) -> None:
    """Replace the file's ``refresh_token`` line with ``token``, atomically.

    Comments and the other keys stay as they were.

    Raises:
        CredentialsProblem: If the file holds no ``refresh_token`` line.
    """
    text = path.read_text(encoding="utf-8-sig")
    line = re.compile(r"^(\s*refresh_token\s*=\s*).*$", re.MULTILINE)
    if not line.search(text):
        raise CredentialsProblem(f"{path} has no `refresh_token` line to update")
    updated = line.sub(lambda m: f"{m.group(1)}{json.dumps(token)}", text, count=1)
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=path.name, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as out:
            out.write(updated)
        os.replace(name, path)
    except OSError:
        Path(name).unlink(missing_ok=True)
        raise


def refresh(token: str, opener: Opener = urlopen) -> tuple[str, str]:
    """An ID token and the refresh token to keep, from one exchange.

    Raises:
        SignInRefused: With Firebase's reason -- ``TOKEN_EXPIRED``,
            ``INVALID_REFRESH_TOKEN``, ``USER_DISABLED`` -- and an instruction
            to take a fresh token. The token is not in it.
    """
    body = urllib.parse.urlencode(
        {"grant_type": "refresh_token", "refresh_token": token}
    ).encode("utf-8")
    request = urllib.request.Request(  # noqa: S310 -- fixed https host
        REFRESH_URL,
        data=body,
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    status, raw = opener(request)
    try:
        answer = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise SignInRefused(f"HTTP {status}, and the body is not JSON") from None
    fresh = answer.get("id_token") if isinstance(answer, dict) else None
    if status != 200 or not isinstance(fresh, str) or not fresh:
        error = answer.get("error", {}) if isinstance(answer, dict) else {}
        reason = (
            error.get("message", "no reason given") if isinstance(error, dict) else error
        )
        raise SignInRefused(
            f"HTTP {status}: refresh token rejected ({reason}); "
            "take a fresh one from the browser (see docs/commands.md, `server fetch`)"
        )
    rotated = answer.get("refresh_token")
    return fresh, rotated if isinstance(rotated, str) and rotated else token


def id_token(credentials: Credentials, opener: Opener = urlopen) -> str:
    """An ID token for the account: the refresh token if held, else the password.

    A rotated refresh token is written back to the file. If that fails the run
    goes on with the token it has.
    """
    if not credentials.refresh_token:
        return sign_in(credentials.email, credentials.password, opener)
    fresh, kept = refresh(credentials.refresh_token, opener)
    if kept != credentials.refresh_token:
        try:
            write_back(credentials.path, kept)
        except (OSError, CredentialsProblem):
            print(
                "warning: the rotated refresh token could not be saved to "
                f"{credentials.path}; take a fresh one if the next run is refused"
            )
    return fresh


def sign_in(email: str, password: str, opener: Opener = urlopen) -> str:
    """An ID token for the account, from one sign-in request.

    Raises:
        SignInRefused: With Google's reason -- ``INVALID_LOGIN_CREDENTIALS``,
            ``USER_DISABLED``, ``TOO_MANY_ATTEMPTS_TRY_LATER`` and the like.
            The email and password are not in it.
    """
    body = json.dumps(
        {"email": email, "password": password, "returnSecureToken": True}
    ).encode("utf-8")
    request = urllib.request.Request(  # noqa: S310 -- fixed https host
        SIGN_IN_URL,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    status, raw = opener(request)
    try:
        answer = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise SignInRefused(f"HTTP {status}, and the body is not JSON") from None
    token = answer.get("idToken") if isinstance(answer, dict) else None
    if status != 200 or not isinstance(token, str) or not token:
        error = answer.get("error", {}) if isinstance(answer, dict) else {}
        reason = (
            error.get("message", "no reason given") if isinstance(error, dict) else error
        )
        raise SignInRefused(f"HTTP {status}: {reason}")
    return token
