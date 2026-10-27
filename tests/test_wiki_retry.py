"""A wiki call the server answers with a 5xx is tried again where a repeat is safe, and only there."""

from __future__ import annotations

import io
import json
import urllib.error

import pytest

from idleonwikibot.core.wiki import client
from idleonwikibot.core.wiki.client import Wiki, WikiError


class _Answers:
    def __init__(self, failures: int, code: int = 500) -> None:
        self.failures = failures
        self.code = code
        self.calls = 0

    def open(self, request, timeout=None):
        self.calls += 1
        if self.calls <= self.failures:
            raise urllib.error.HTTPError(request.full_url, self.code, "error", {}, None)
        return io.BytesIO(json.dumps({"query": {}}).encode())


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch) -> None:
    monkeypatch.setattr(client, "RETRY_WAITS", (0.0, 0.0, 0.0))


def _wiki(answers: _Answers) -> Wiki:
    return Wiki(api="https://wiki.invalid/api.php", _opener=answers)


def test_a_read_survives_a_passing_server_error() -> None:
    answers = _Answers(failures=2)
    assert _wiki(answers)._call({"action": "query"}) == {"query": {}}
    assert answers.calls == 3


def test_a_lasting_server_error_still_raises() -> None:
    answers = _Answers(failures=10)
    with pytest.raises(WikiError):
        _wiki(answers)._call({"action": "query"})
    assert answers.calls == len(client.RETRY_WAITS) + 1


def test_a_client_error_is_not_retried() -> None:
    answers = _Answers(failures=1, code=403)
    with pytest.raises(WikiError):
        _wiki(answers)._call({"action": "query"})
    assert answers.calls == 1


@pytest.mark.parametrize("action", sorted(client.UNREPEATABLE))
def test_an_action_unsafe_to_repeat_is_tried_once(action: str) -> None:
    answers = _Answers(failures=1)
    with pytest.raises(WikiError):
        _wiki(answers)._call({"action": action}, post=True)
    assert answers.calls == 1


def test_a_cargo_rebuild_never_asks_for_a_staging_table() -> None:
    from idleonwikibot.core.wiki.client import Refused

    answers = _Answers(failures=0)
    with pytest.raises(Refused):
        _wiki(answers)._call({"action": "cargorecreatetables", "template": "ItemDataStore", "createReplacement": "0"}, post=True)
    assert answers.calls == 0
