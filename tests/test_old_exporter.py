"""Tests for reading a bundle from the older Stencyl exporter (`Z.js`).

It guards every map write against Haxe's `__map_reserved`, an empty object
the minifier renames per build. Binding that name makes the guard take the
same plain write an `N.js` makes; an `N.js`, which has no guard, gets nothing.
"""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.old_exporter import find_map_reserved
from idleonwikibot.core.extract.sections import Extractor

#: The shape of January 2023's `scripts.ItemDefinitions`, shortened.
OLD = (
    "var r=function(){};var d={};"
    "var F=function(){};v['scripts.ItemDefinitions']=F,"
    "F.__name__='scripts.ItemDefinitions',F.make=function(){"
    "var e=new r,a=new r;"
    "null!=d.ID?a.setReserved('ID',7):a.h.ID=7,"
    "null!=d.equip?e.setReserved('equip',a):e.h.equip=a,"
    "F.addNewEquip('Blank',e)};"
)

#: The same in an `N.js`: the writes are made directly.
NEW = (
    "var r=function(){};"
    "var K=function(){};y['scripts.ItemDefinitions']=K,"
    "K.__name__='scripts.ItemDefinitions',K.make=function(){"
    "var e=new r,t=new r;t.h.ID=7,e.h.equip=t,K.addNewEquip('Blank',e)};"
)


def section(source: str) -> object:
    extractor = Extractor(parse(source.encode()))
    (make,) = [d for d in extractor.candidates() if d.name == "make"]
    return extractor.evaluate(make)


class TestTheGuard:
    def test_the_guard_object_is_found_by_its_shape(self) -> None:
        assert find_map_reserved(parse(OLD.encode())) == "d"

    def test_a_renamed_guard_object_is_found_too(self) -> None:
        # April 2021's bundle calls it `c`.
        renamed = OLD.replace("var d={}", "var c={}").replace("null!=d.", "null!=c.")
        assert find_map_reserved(parse(renamed.encode())) == "c"

    def test_an_n_js_has_none(self) -> None:
        assert find_map_reserved(parse(NEW.encode())) is None


class TestTheSameDataEitherWay:
    def test_an_old_bundle_reads_as_the_new_one_does(self) -> None:
        assert section(OLD) == section(NEW)

    def test_the_value_comes_through(self) -> None:
        assert section(NEW) == {"Blank": {"equip": {"ID": 7}, "registeredBy": "Equip"}}
