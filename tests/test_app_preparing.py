"""Slow values made in the background: a request is answered "preparing", a command waits."""

from __future__ import annotations

import threading
import time

import pytest

from idleonwikibot.core.app import preparing


def _slow(seconds: float, value: object) -> object:
    time.sleep(seconds)
    return value


def test_outside_a_request_the_value_is_waited_for() -> None:
    # A command or a test calling the same code must get the value, not an
    # exception meant for a page.
    preparing.forget("t-wait")
    assert preparing.ready("t-wait", 1, "slow", lambda: _slow(0.8, "made")) == "made"


def test_a_request_is_answered_preparing_and_finds_the_value_later() -> None:
    preparing.forget("t-request")
    with preparing.answering(), pytest.raises(preparing.Preparing, match="slow thing"):
        preparing.ready("t-request", 1, "slow thing", lambda: _slow(1.5, "made"))
    time.sleep(2)
    with preparing.answering():
        assert preparing.ready("t-request", 1, "slow thing", lambda: "not again") == "made"


def test_a_value_made_quickly_is_answered_in_the_same_request() -> None:
    preparing.forget("t-quick")
    with preparing.answering():
        assert preparing.ready("t-quick", 1, "quick", lambda: "made") == "made"


def test_a_making_that_holds_the_interpreter_starts_after_the_answer() -> None:
    # A bundle's parse holds the interpreter: started at once, the request
    # that asked for it would wait for it anyway.
    preparing.forget("t-holds")
    started = threading.Event()

    def make() -> str:
        started.set()
        return "made"

    with preparing.answering(), pytest.raises(preparing.Preparing):
        preparing.ready("t-holds", 1, "parse", make, holds=True)
    assert not started.is_set()
    assert started.wait(5)


def test_one_value_per_family_is_held() -> None:
    preparing.forget("t-family")
    assert preparing.ready("t-family", "1.21", "a", lambda: "old") == "old"
    assert preparing.ready("t-family", "1.22", "a", lambda: "new") == "new"
    assert preparing.ready("t-family", "1.21", "a", lambda: "old again") == "old again"


def test_a_failed_making_is_raised_once_and_then_tried_again() -> None:
    preparing.forget("t-fail")

    def broken() -> str:
        raise KeyError("no such build")

    with pytest.raises(KeyError, match="no such build"):
        preparing.ready("t-fail", 1, "a", broken)
    assert preparing.ready("t-fail", 1, "a", lambda: "made") == "made"
