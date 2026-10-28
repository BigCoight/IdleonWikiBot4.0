"""The earlier compiler's output, rewritten into the forms the code facts read."""

from __future__ import annotations

from idleonwikibot.core.extract import early_output
from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.events.event_boxes import EVENT_BOXES
from idleonwikibot.facts.shapes.values import rows

#: Enough setReserved writes to mark a bundle as early output.
MARK = 'null!=d.Z?q.setReserved("Z",1):q.h.Z=1;' * early_output.EARLY_AT_LEAST


def early(code: str) -> bytes:
    return (MARK + code).encode()


def rewritten(code: str) -> str:
    return normalise(early(code)).decode()


def test_a_minified_build_is_left_as_it_is() -> None:
    code = (
        b"var e=a.engine,t=c.randomFloatBetween(1,100);e.gameAttributes.h.DummyNumber=t;"
    )
    assert not is_early(code)
    assert normalise(code) is code


def test_an_attribute_write_is_the_plain_write() -> None:
    code = 'f(){la=h.randomFloatBetween(1,100),ia=ra.gameAttributes;null!=d.DummyNumber?ia.setReserved("DummyNumber",la):ia.h.DummyNumber=la,x()}'
    # The write is through an alias of the attributes, which is resolved too.
    assert "ra.gameAttributes.h.DummyNumber=la" in rewritten(code)
    assert "setReserved" not in rewritten(code)


def test_an_attribute_read_by_key_is_the_plain_read() -> None:
    code = 'f(){Ra=(null!=d[fa]?ba.getReserved(fa):ba.h[fa]).getValue("A","B")}'
    assert "Ra=ba.h[fa].getValue" in rewritten(code)


def test_the_cast_to_a_number_is_as_number() -> None:
    cast = (
        'null==Ra?0:"number"==typeof Ra?e.__cast(Ra,k):"number"==typeof Ra&&(0|Ra)===Ra?e.__cast(Ra,m):'
        '"boolean"==typeof Ra?e.__cast(Ra,l)?1:0:"string"==typeof Ra?parseFloat(Ra):parseFloat(g.string(Ra))'
    )
    assert f"ya={'c.asNumber(Ra)'}" in rewritten(f"f(){{ya={cast}}}")


def test_a_var_declaration_is_an_assignment() -> None:
    assert "{oa=b.engine,ua=1;" in rewritten("f(){var oa=b.engine,ua=1;}")
    # After an `if` condition too (2022-09-21's Phone Box).
    assert "if(x)_n=1;else" in rewritten("f(){if(x)var _n=1;else _n=2}")


def test_an_alias_of_this_reads_as_this_in_its_function() -> None:
    code = (
        "z={_open:function(){var n=this;q.add(function(e){"
        'n._TRIGGERtext="Xmas2021",n._customEvent_OpenEventBox(),n.actor.x()})},'
        '_other:function(n){n._TRIGGERtext="kept"}};'
    )
    out = rewritten(code)
    assert (
        'this._TRIGGERtext="Xmas2021",this._customEvent_OpenEventBox(),n.actor.x()' in out
    )
    # Another function's `n` is not the alias.
    assert 'n._TRIGGERtext="kept"' in out


def test_an_inventory_read_into_a_temporary_is_indexed_in_place() -> None:
    code = (
        'f(){t=b.engine.getGameAttribute("InventoryOrder"),s=n.actor.getValue("ActorEvents_38","_ItemDragID"),'
        '"Quest64"==""+g.string(t[0|(c.asNumber(s))])&&x()}'
    )
    assert (
        'g.string(b.engine.getGameAttribute("InventoryOrder")[0|(c.asNumber(n.actor.getValue('
        in rewritten(code)
    )


def test_the_box_dispatch_skips_a_not_this_box_test() -> None:
    # The early output tests the boxes it is not, then the one it is.
    order = 'a.engine.getGameAttribute("InventoryOrder")[0|c.asNumber(this.actor.getValue("ActorEvents_38","_ItemDragID"))]'
    source = (
        'z["scripts.ActorEvents_38"]=ma,ma.__name__="scripts.ActorEvents_38",'
        "ma.prototype=E(ta.prototype,{_use:function(){"
        f'if("Quest49"!=""+h.string({order}))if("Quest64"==""+h.string({order}))'
        'this._TRIGGERtext="Xmas2021",this._customEvent_OpenEventBox()},'
        '_customEvent_OpenEventBox:function(){"Xmas2021"==this._TRIGGERtext&&(e=a.engine,'
        "t=c.randomFloatBetween(1,100),e.gameAttributes.h.DummyNumber=t,"
        '50>a.engine.getGameAttribute("DummyNumber")?a.engine.gameAttributes.h.DummyText2="Pearl4":'
        'a.engine.gameAttributes.h.DummyText2="PremiumGem")}});'
    ).encode()
    boxes = rows(EVENT_BOXES.read(parse(source).root_node, source), "boxes")
    assert [(one["box"], one["trigger"]) for one in boxes] == [("Quest64", "Xmas2021")]


def test_an_attribute_alias_from_a_path_is_written_through() -> None:
    # 2022-09-21's Phone Box: `rn=a.engine.gameAttributes;rn.h.DummyText2="Quest50"`.
    code = 'f(){if(x){rn=a.engine.gameAttributes;rn.h.DummyText2="Quest50";}}'
    assert 'a.engine.gameAttributes.h.DummyText2="Quest50"' in rewritten(code)
