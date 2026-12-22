"""What a stat rule's code says is worked out once per code, and says the same when read back."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.bonuses import rule_readings as module
from idleonwikibot.core.bonuses.rule_readings import RuleReading, rule_readings

ONE = 'function _(){return 1 + (.4 * m._customBlock_B(10) + m._customBlock_C(1)) / 100}'
OTHER = 'function _(){return m._customBlock_C(2) * 3}'


def test_readings_are_read_back_as_they_were_worked_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    first = rule_readings([ONE, OTHER], tmp_path)
    assert first == {ONE: RuleReading.of(ONE), OTHER: RuleReading.of(OTHER)}

    def refuse(_code: str) -> list[object]:
        raise AssertionError("worked out again")

    monkeypatch.setattr(module, "code_terms", refuse)
    assert rule_readings([OTHER, ONE], tmp_path) == first
    with pytest.raises(AssertionError, match="worked out again"):
        rule_readings([ONE], tmp_path)
