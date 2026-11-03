"""The clicks shape: the regions a map binds a click to, the pictures an actor type's click tests, and the menus they open."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import remembering
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.scene_clicks import Clicks

#: One map behaviour and one actor behaviour, declared as the bundle declares them.
BUNDLE = """
Sa=function(){},Sa.__name__="scripts.SceneEvents_3",Sa.prototype=E(ca.prototype,{
  init:function(){this.addListener(c.getRegion(6).whenMousedOver,w(this,this._event_Anvil)),
    this.addListener(c.getRegion(0).whenMousedOver,w(this,this._event_Portal1)),
    this.addListener(c.engine.whenMouseReleased,w(this,this._event_Clicked))},
  _event_Anvil:function(e){5==e&&(a.engine.gameAttributes.h.MenuType=.1,a.engine.gameAttributes.h.MenuType2=2,o.MenuType=7)},
  _event_Portal1:function(e){5==e&&(o.MenuType=3)},
  _event_Clicked:function(){}});
Ab=function(){},Ab.__name__="scripts.ActorEvents_358",Ab.prototype=E(ta.prototype,{
  _event_release:function(){if("Vote"==this.actor.getAnimation())a.engine.gameAttributes.h.MenuType2=66;
    else if("Owl"==this.actor.getAnimation()||"Kangaroo"==""+this.actor.getAnimation())x();
    else 1==b()&&("Toucan"==this.actor.getAnimation()?y():z())}});
"""


def _record() -> dict[str, Json]:
    raw = BUNDLE.encode()
    with remembering():
        record = Clicks()(parse(raw).root_node, raw)
    assert isinstance(record, dict)
    return record


def test_a_region_is_bound_to_its_handler_and_the_menu_the_handler_opens() -> None:
    assert _record()["regions"] == {"3": [{"region": 6, "handler": "_event_Anvil", "menu": 0.1, "menu2": 2},
                                       {"region": 0, "handler": "_event_Portal1", "menu": None, "menu2": None}]}


def test_each_picture_the_release_handler_tests_is_clickable_by_if_or_chain_or_conditional() -> None:
    assert _record()["actors"] == {"358": {"Vote": {"menu": None, "menu2": 66}, **dict.fromkeys(
        ("Owl", "Kangaroo", "Toucan"), {"menu": None, "menu2": None})}}
