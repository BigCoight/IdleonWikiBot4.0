"""The handlers that set the Pack Mule Crafter count back to 0."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.account.pack_mule.pack_mule_resets import PACK_MULE_RESETS


def behaviour(name: str, body: str) -> str:
    return f'ActorEvents_9.{name}=function(){{{body}}};'


def read(source: str) -> object:
    data = source.encode()
    return PACK_MULE_RESETS.read(parse(data).root_node, data)


def test_a_handler_that_zeroes_the_count_is_listed_and_one_that_sets_it_is_not() -> None:
    source = (
        'w._customBlock_TaskProgress=function(e,t,i,n){};'
        + behaviour("_event_STORAGECHEST", 'w._customBlock_TaskProgress(0,4,"total",0)')
        + behaviour("_event_ItemCraftcode", 'w._customBlock_TaskProgress(0,4,"total",D.mapCount(m))')
        + behaviour("_event_Other", 'w._customBlock_TaskProgress(0,5,"total",0)')
    )
    assert read(source) == {"handlers": ["_event_STORAGECHEST"]}


def test_no_zeroing_handler_is_refused() -> None:
    source = 'w._customBlock_TaskProgress=function(e,t,i,n){};' + behaviour(
        "_event_ItemCraftcode", 'w._customBlock_TaskProgress(0,4,"total",D.mapCount(m))'
    )
    with pytest.raises(FactNotFound):
        read(source)
