"""The shortcuts a declaration replaces are counted, each with its home; a declared subject and a declared repository hold none."""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.checks import shortcuts

pytestmark = pytest.mark.guard

DECLARED_SUBJECT = '''
class Shop(Subject):
    place = Place("The Caverns")
    costs = Table(ShopRow, key="index", order="index", where="made")
    steps = Values(Sampled((ShopStepRepo,), STEPS, offset=1), key="key", under="grids.steps")
'''

DECLARED_REPOSITORIES = '''
class ShopPriceRepo(PricedRepo):
    place = Place("The Caverns")
    priced = Priced(SHOP, "Cost", over=ShopRowRepo)


class ShopRow(Combined[ShopModel]):
    primary = ShopRowRepo
    joins = (Join(ShopPriceRepo, into="cost"),)
'''


def test_a_declared_subject_and_repository_take_no_shortcut() -> None:
    assert not shortcuts.subject_shortcuts(DECLARED_SUBJECT)
    assert not shortcuts.repository_shortcuts(DECLARED_REPOSITORIES)


def test_each_subject_shortcut_is_told_apart_and_has_a_home() -> None:
    source = '''
class R(Row):
    x: int
class S(Subject):
    t = Table(Repo, key="k", order=lambda one: one.x)
    def rows(self):
        found = self.source.repo(Repo).get("a")
        text = f"{found}" + "x"
        name = 'Holes("GambitPts",777,0)'
        return round(getattr(found, "y")) or "", pending(3)
'''
    found = shortcuts.subject_shortcuts(source)
    assert set(found) == {"copied row", "lambda", "method", "lookup", "formula", "game code", "rounding",
                          "untyped read", "pending"}
    assert set(found) <= set(shortcuts.HOMES)


def test_a_rule_run_by_hand_and_a_declared_kind_with_a_build_are_found() -> None:
    source = '''
class Hand(Repository[M]):
    def build(self):
        for key, one in self.rows.items():
            self.add(key, rule.run(one.index, bindings={"CustomLists": lists}))

class Declared(PricedRepo):
    def build(self):
        pass
'''
    assert shortcuts.repository_shortcuts(source) == {"hand rule": 1, "declared with a build": 1}


def test_the_proofs_repositories_run_no_rule_by_hand() -> None:
    proof = ("fountain_price_repo", "cove_price_repo", "measurement_price_repo", "gambit_points_repo",
             "well_opal_cost_repo", "villager_exp_repo")
    found = shortcuts.scan_repositories()
    assert not [path for path in found if any(path.endswith(f"{one}.py") for one in proof)]
