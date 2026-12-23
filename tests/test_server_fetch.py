"""Reading the game's server: decoding, signing in, the fetch, the snapshot, the command.

Nothing here reaches the network. The ``_vars`` document and the ``_TOURNAMENT``
refusal are the server's own answers, recorded on 2026-09-28 and kept in
``archive-server/``. **A successful ``_TOURNAMENT`` read has never been
recorded** -- it needs the bot account -- so :data:`TOURNAMENT_DOCUMENT` is
constructed to the shape ``firebase.js`` reads, and says so.
"""

from __future__ import annotations

import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.cli import main
from idleonwikibot.core.credentials_file import CredentialsProblem
from idleonwikibot.core.server import auth, fetch, firestore, snapshot
from idleonwikibot.core.server.bridge import TOURNAMENT, VARS
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT

#: The first snapshot: `_vars` answered anonymously, `_TOURNAMENT` refused.
RECORDED = SERVER_ARCHIVE_ROOT / "2026-09-28T2320Z.json"

#: Constructed, not recorded: the fields `firebase.js` reads from the
#: tournament document, wrapped as Firestore's REST API wraps them.
TOURNAMENT_DOCUMENT: dict[str, Any] = {
    "name": "projects/idlemmo/databases/(default)/documents/_TOURNAMENT/_TOURNAMENT",
    "updateTime": "2026-09-29T00:00:00Z",
    "fields": {
        "S": {"integerValue": "3"},
        "T": {"integerValue": "5"},
        "I": {"arrayValue": {"values": [{"integerValue": "1"}, {"integerValue": "2"}]}},
        "B": {
            "arrayValue": {"values": [{"integerValue": "100"}, {"integerValue": "200"}]}
        },
        "A": {
            "arrayValue": {"values": [{"integerValue": "90"}, {"integerValue": "100"}]}
        },
        "C": {"booleanValue": False},
    },
}


def recorded() -> snapshot.Snapshot:
    return snapshot.load(RECORDED)


class Server:
    """A stand-in for the network, answering from recorded bodies and keeping every request."""

    def __init__(self, token: bool = True) -> None:
        self.requests: list[urllib.request.Request] = []
        self.token = token
        held = recorded().documents
        self.bodies: dict[str, tuple[int, Any]] = {
            VARS: (200, held[VARS].document),
            TOURNAMENT: (403, {"error": held[TOURNAMENT].error}),
        }

    def __call__(self, request: urllib.request.Request) -> tuple[int, bytes]:
        self.requests.append(request)
        address = request.full_url
        if "signInWithPassword" in address:
            answer = (
                {"idToken": "token-1"}
                if self.token
                else {"error": {"message": "INVALID_LOGIN_CREDENTIALS"}}
            )
            return (200 if self.token else 400), json.dumps(answer).encode()
        for path, (status, body) in self.bodies.items():
            if address.startswith(firestore.url(path).split("?")[0] + "?"):
                if path == TOURNAMENT and request.get_header("Authorization"):
                    return 200, json.dumps(TOURNAMENT_DOCUMENT).encode()
                return status, json.dumps(body).encode()
        raise AssertionError(f"an unexpected request: {address}")


# -- decoding ------------------------------------------------------------------


def test_a_recorded_document_decodes_to_what_the_client_sdk_hands_firebase_js() -> None:
    fields = recorded().decoded()[VARS]
    assert len(fields) == 78
    # An integer arrives as a string and a double as a number; both come out
    # as the numbers the game computes with.
    assert fields["GameVERSION"] == 141
    assert fields["A_MineHP"] == 1.01
    assert fields["HappyHours"][:3] == [10000, 40000, 80000]


def test_a_value_of_a_type_nothing_reads_is_refused_rather_than_guessed() -> None:
    with pytest.raises(firestore.ServerError):
        firestore.decode_value({"timestampValue": "2026-09-29T00:00:00Z"})


def test_a_path_that_is_not_collection_and_document_is_refused() -> None:
    with pytest.raises(ValueError):
        firestore.url("_vars")


# -- signing in ----------------------------------------------------------------


def test_the_credentials_file_holds_an_email_and_a_password(tmp_path: Path) -> None:
    path = tmp_path / auth.CREDENTIALS
    # A byte order mark, as every Windows editor writes one.
    path.write_text(
        '﻿[server]\nemail = "bot@example.com"\npassword = "p"\n', encoding="utf-8"
    )
    held = auth.read_credentials(path)
    assert (held.email, held.password, held.refresh_token) == ("bot@example.com", "p", "")


class TokenService:
    """A fake token service: answers an exchange, or rejects it."""

    def __init__(self, answer: dict[str, Any], status: int = 200) -> None:
        self.answer, self.status = answer, status
        self.requests: list[urllib.request.Request] = []

    def __call__(self, request: urllib.request.Request) -> tuple[int, bytes]:
        self.requests.append(request)
        assert "securetoken.googleapis.com" in request.full_url
        return self.status, json.dumps(self.answer).encode()


def refresh_file(tmp_path: Path, extra: str = "") -> Path:
    path = tmp_path / auth.CREDENTIALS
    path.write_text(f'# kept\n{extra}refresh_token = "old-secret"\n', encoding="utf-8")
    return path


def test_a_refresh_token_is_exchanged_and_wins_over_a_password(tmp_path: Path) -> None:
    path = refresh_file(tmp_path, 'email = "a@b.c"\npassword = "p"\n')
    held = auth.read_credentials(path)
    service = TokenService({"id_token": "id-1", "refresh_token": "old-secret"})
    assert auth.id_token(held, service) == "id-1"
    assert b"grant_type=refresh_token" in bytes(service.requests[0].data or b"")  # type: ignore[arg-type]
    assert path.read_text(encoding="utf-8").count("old-secret") == 1


def test_a_rotated_refresh_token_is_written_back_keeping_the_file(tmp_path: Path) -> None:
    path = refresh_file(tmp_path, 'email = "a@b.c"\n')
    service = TokenService({"id_token": "id-1", "refresh_token": "new-secret"})
    auth.id_token(auth.read_credentials(path), service)
    text = path.read_text(encoding="utf-8")
    assert 'refresh_token = "new-secret"' in text
    assert "old-secret" not in text
    assert text.startswith("# kept\n") and 'email = "a@b.c"' in text


def test_a_rejected_refresh_token_says_to_take_a_fresh_one_and_quotes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = refresh_file(tmp_path)
    service = TokenService({"error": {"message": "TOKEN_EXPIRED"}}, status=400)
    with pytest.raises(auth.SignInRefused, match="TOKEN_EXPIRED") as refused:
        auth.id_token(auth.read_credentials(path), service)
    assert "fresh" in str(refused.value)
    assert "old-secret" not in str(refused.value)
    assert "old-secret" not in repr(auth.read_credentials(path))
    out = capsys.readouterr()
    assert "old-secret" not in out.out + out.err


def test_a_file_with_neither_form_names_both(tmp_path: Path) -> None:
    path = tmp_path / auth.CREDENTIALS
    path.write_text('email = "a@b.c"\n', encoding="utf-8")
    with pytest.raises(CredentialsProblem, match="refresh_token"):
        auth.read_credentials(path)


def test_the_client_refuses_a_write_to_firestore() -> None:
    reached: list[str] = []

    def network(request: urllib.request.Request) -> tuple[int, bytes]:
        reached.append(request.full_url)
        return 200, b"{}"

    guarded = firestore.read_only(network)
    for method in ("PATCH", "POST", "DELETE", "PUT"):
        write = urllib.request.Request(firestore.url("_vars/_vars"), method=method)
        with pytest.raises(firestore.ServerError):
            guarded(write)
    guarded(urllib.request.Request(firestore.url("_vars/_vars"), method="GET"))
    guarded(urllib.request.Request(auth.REFRESH_URL, data=b"x", method="POST"))
    assert len(reached) == 2


def test_a_missing_key_is_named_and_no_value_is_quoted(tmp_path: Path) -> None:
    path = tmp_path / auth.CREDENTIALS
    path.write_text('email = "bot@example.com"\n', encoding="utf-8")
    with pytest.raises(CredentialsProblem, match="password") as refused:
        auth.read_credentials(path)
    assert "bot@example.com" not in str(refused.value)


def test_a_credentials_file_inside_a_working_tree_is_refused() -> None:
    # This test file's own directory is inside the checkout's working tree.
    inside = Path(__file__).resolve().parent / auth.CREDENTIALS
    inside.write_text('email = "a"\npassword = "b"\n', encoding="utf-8")
    try:
        with pytest.raises(CredentialsProblem, match="working tree"):
            auth.read_credentials(inside)
    finally:
        inside.unlink()


def test_a_refused_sign_in_carries_the_reason_and_not_the_password() -> None:
    with pytest.raises(auth.SignInRefused, match="INVALID_LOGIN_CREDENTIALS") as refused:
        auth.sign_in("bot@example.com", "secret", opener=Server(token=False))
    assert "secret" not in str(refused.value)


# -- the fetch -----------------------------------------------------------------


def _installed() -> fetch.Installed:
    firebase = snapshot.firebase_path(
        SERVER_ARCHIVE_ROOT, recorded().firebase
    ).read_bytes()
    return fetch.Installed(bundle="ab" * 32, firebase=firebase)


def _now() -> datetime:
    return datetime(2026, 9, 29, 3, 20, 41, tzinfo=UTC)


def test_a_signed_in_run_reads_each_document_once_with_the_token(tmp_path: Path) -> None:
    server = Server()
    taken = fetch.run(
        _installed(), tmp_path, auth.Credentials(tmp_path, "bot@example.com", "p"), server, _now
    )
    addresses = [one.full_url for one in server.requests]
    assert len(addresses) == 1 + len(fetch.DOCUMENTS)
    assert "signInWithPassword" in addresses[0]
    assert all(
        one.get_header("Authorization") == "Bearer token-1" for one in server.requests[1:]
    )
    # Every request is a read.
    assert [one.get_method() for one in server.requests[1:]] == ["GET"] * len(
        fetch.DOCUMENTS
    )
    assert taken.path.name == "2026-09-29T0320Z.json"
    assert taken.snapshot.decoded()[TOURNAMENT]["S"] == 3
    assert (taken.unmapped, taken.gone) == ((), ())


def test_an_anonymous_run_keeps_the_refusal_as_the_server_gave_it(tmp_path: Path) -> None:
    server = Server()
    taken = fetch.run(_installed(), tmp_path, None, server, _now)
    assert not any("signInWithPassword" in one.full_url for one in server.requests)
    refused = taken.snapshot.documents[TOURNAMENT]
    assert (refused.status, refused.document) == (403, None)
    assert refused.error is not None and refused.error["status"] == "PERMISSION_DENIED"
    assert set(taken.snapshot.decoded()) == {VARS}


def test_a_second_run_in_the_same_minute_does_not_replace_the_first(
    tmp_path: Path,
) -> None:
    fetch.run(_installed(), tmp_path, None, Server(), _now)
    with pytest.raises(FileExistsError):
        fetch.run(_installed(), tmp_path, None, Server(), _now)


def test_firebase_js_is_kept_once_per_content(tmp_path: Path) -> None:
    fetch.run(_installed(), tmp_path, None, Server(), _now)
    fetch.run(
        _installed(), tmp_path, None, Server(), lambda: datetime(2026, 9, 30, tzinfo=UTC)
    )
    assert len(list((tmp_path / snapshot.FIREBASE).iterdir())) == 1


def test_a_handler_the_map_does_not_know_is_reported(tmp_path: Path) -> None:
    grown = _installed().firebase + b"E.eWFEd2VO=function(){return 1};"
    taken = fetch.run(fetch.Installed("ab" * 32, grown), tmp_path, None, Server(), _now)
    assert taken.unmapped == ("NewDay",)


# -- the snapshot --------------------------------------------------------------


def test_a_snapshot_reads_back_as_it_was_written(tmp_path: Path) -> None:
    written = snapshot.write(recorded(), tmp_path)
    assert snapshot.load(written) == recorded()


def test_the_newest_snapshot_for_a_bundle_is_that_bundles(tmp_path: Path) -> None:
    older = recorded()
    snapshot.write(older, tmp_path)
    other = snapshot.Snapshot(
        datetime(2027, 1, 1, tzinfo=UTC), "cd" * 32, older.firebase, {}
    )
    snapshot.write(other, tmp_path)
    assert snapshot.newest(tmp_path).bundle == "cd" * 32
    assert snapshot.newest(tmp_path, older.bundle) == older
    with pytest.raises(snapshot.NoSnapshot):
        snapshot.newest(tmp_path, "ef" * 32)


# -- the command ---------------------------------------------------------------


def test_show_describes_the_recorded_snapshot(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["server", "show", "--snapshot", str(RECORDED)]) == 0
    shown = capsys.readouterr().out
    assert "_vars/_vars             : 78 fields" in shown
    assert "_TOURNAMENT/_TOURNAMENT : HTTP 403, PERMISSION_DENIED" in shown
    assert "GameVERSION 141" in shown


def test_fetch_without_credentials_names_the_file_and_reads_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    missing = tmp_path / auth.CREDENTIALS
    code = main(
        [
            "server",
            "fetch",
            "--credentials",
            str(missing),
            "--server-archive",
            str(tmp_path),
        ]
    )
    assert code != 0
    assert str(missing) in capsys.readouterr().err
    assert snapshot.every(tmp_path) == []
