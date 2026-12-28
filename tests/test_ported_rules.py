"""The rules the bot ports by hand still read, in the installed build, as the port copied them."""

from __future__ import annotations

import pytest

from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.wiki import ported_rules


def test_the_registry_lists_rules_with_text() -> None:
    rules = ported_rules.declared()
    assert rules
    assert all(texts and all(texts) for _function, _rule, texts in rules)


class _Rule:
    def __init__(self, formula: str) -> None:
        self.formula = formula


class _Stub:
    def decipher(self, function: str, rule: str) -> _Rule:
        if rule == "Gone":
            raise KeyError(rule)
        return _Rule("return 1 + 2")


def test_a_rule_that_lost_its_text_or_its_name_is_reported(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ported_rules, "declared",
        lambda: [("F", "Kept", ["1 + 2"]), ("F", "Changed", ["1 + 3"]), ("F", "Gone", ["x"])],
    )
    found = ported_rules.contradicted(_Stub())  # type: ignore[arg-type]
    assert [one.split(":")[0] for one in found] == ["F.Changed", "F.Gone"]


@pytest.mark.slow
def test_no_installed_rule_contradicts_a_port(real_decipherer: Decipherer) -> None:
    assert ported_rules.contradicted(real_decipherer) == []
    assert ported_rules.contradicted_handlers(real_decipherer) == []
