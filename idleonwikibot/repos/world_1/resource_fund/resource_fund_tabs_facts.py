"""The ``resource_fund_tabs`` code fact as a repository of one row, and the funds it closes."""

from __future__ import annotations

from idleonwikibot.facts.world_1.resource_fund.resource_fund_tabs import (
    RESOURCE_FUND_TABS,
    ResourceFundTabs,
)
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ResourceFundTabsFacts(OneRowFacts[ResourceFundTabs]):
    """``resource_fund_tabs``, published as one row: the last tab, and the tabs the screen does not open."""

    source_fact = RESOURCE_FUND_TABS
    key = "resource_fund_tabs"
    place = Place("Resource Fund")


def closed_funds(repository: AnyRepository) -> frozenset[int]:
    """The funds whose tab the screen does not open; none on a build without the fact."""
    tabs = repository.fact(RESOURCE_FUND_TABS)
    return frozenset() if tabs is None else frozenset(tabs.closed)
