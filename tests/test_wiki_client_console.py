"""The client's Scribunto console: a draft module run without saving it."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import pytest

from idleonwikibot.core.wiki.client import Wiki, WikiError


@dataclass
class FakeConsole(Wiki):
    """Answers the console from ``answer`` and records what was posted."""

    answer: dict[str, Any] = field(default_factory=dict)
    sent: list[dict[str, str]] = field(default_factory=list)

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        self.sent.append(data | {"posted": str(post)})
        return self.answer


def test_console_posts_the_draft_and_returns_print_then_return() -> None:
    wiki = FakeConsole("https://example.org/api.php", answer={"type": "normal", "print": "a\n", "return": "b"})
    wiki._token = "t"
    said = wiki.console("Module:X", "return {}", "=p")
    assert said == "a\nb"
    sent = wiki.sent[0]
    assert sent["action"] == "scribunto-console" and sent["posted"] == "True"
    assert (sent["title"], sent["content"], sent["question"], sent["token"]) == ("Module:X", "return {}", "=p", "t")


def test_console_refuses_without_a_login_and_raises_the_wikis_error() -> None:
    wiki = FakeConsole("https://example.org/api.php", answer={"type": "error", "message": "Lua error: boom"})
    with pytest.raises(WikiError, match="not logged in"):
        wiki.console("Module:X", "", "=1")
    assert wiki.sent == []
    wiki._token = "t"
    with pytest.raises(WikiError, match="boom"):
        wiki.console("Module:X", "", "=1")
