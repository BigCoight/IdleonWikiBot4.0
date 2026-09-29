"""Signing the bot's own account in, with email and password, headless.

**The account is a dedicated one, made for the bot.** The client offers Google,
email-and-password and Apple sign-in, and Steam through a custom token minted by
a running Steam client; of those, only email and password signs in from a
script with nothing else running. It is Firebase Auth's REST sign-in with the
client's public API key, and it answers with an ID token that Firestore accepts
for an hour.

**One sign-in per run, and nothing kept.** A run reads two documents and takes
seconds, well inside the token's hour, so no refresh token is written anywhere:
a token on disk would be a second secret to keep safe, for no run that needs it.

**The credentials follow the wiki uploader's rule** -- a TOML file beside the
checkout, never inside a working tree, refused by
:func:`~idleonwikibot.core.wiki.upload.check_safe` when it is somewhere a
secret escapes from -- in a file of its own, :data:`CREDENTIALS`::

    email = "..."
    password = "..."

or the same two keys under a ``[server]`` table. **Neither value is ever
printed**, and no message quotes the file.
"""

from __future__ import annotations

import json
import os
import tomllib
import urllib.request
from pathlib import Path

from idleonwikibot.core.server.firestore import API_KEY, Opener, urlopen
from idleonwikibot.core.wiki.upload import (
    CredentialsProblem,
    check_safe,
    credentials_home,
)

#: What the server credentials file is called, beside the checkout.
CREDENTIALS = "idleon-server-credentials.toml"

#: The environment variable naming a credentials file kept somewhere else.
CREDENTIALS_VAR = "IDLEON_SERVER_CREDENTIALS"

#: Firebase Auth's email-and-password sign-in.
SIGN_IN_URL = (
    f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"
)


class SignInRefused(Exception):
    """Firebase Auth did not sign the account in. Carries Google's reason code."""


def credentials_file() -> Path:
    """The file a run reads when none is named: the variable's, else the default."""
    named = os.environ.get(CREDENTIALS_VAR)
    return Path(named) if named else credentials_home(CREDENTIALS)


def read_credentials(path: Path) -> tuple[str, str]:
    """The email and password one file holds, checked before it is opened.

    Raises:
        CredentialsProblem: If the file is missing, kept somewhere unsafe, not
            TOML, or lacks either key. The message names the file and the
            missing key, never a value.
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
    email = str(table.get("email") or "")
    password = str(table.get("password") or "")
    for key, value in (("email", email), ("password", password)):
        if not value:
            raise CredentialsProblem(f"{path} has no `{key}`")
    return email, password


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
