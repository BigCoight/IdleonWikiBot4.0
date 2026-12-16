"""Every number `health` prints that no other guard holds stays at or under its limit, and a limit is not loose.

The limits are the guard tests' exception lists and `core/tools/checks/ratchets.toml`.
A number that rose is fixed; a number that fell lowers its limit in the same branch.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.checks import health

pytestmark = pytest.mark.guard


@pytest.mark.scan
def test_no_ratchet_is_over_its_limit() -> None:
    over = [f"{r.name}: {r.measured} > {r.limit}" for r in health.held_rows() if not r.holds]
    assert not over, "a ratchet rose; fix the cause:\n" + "\n".join(over)


@pytest.mark.lists
def test_a_limit_above_the_measured_number_is_lowered() -> None:
    loose = [f"{r.name}: {r.measured} < {r.limit}" for r in health.held_rows() if r.loose]
    assert not loose, "lower these limits in ratchets.toml:\n" + "\n".join(loose)
