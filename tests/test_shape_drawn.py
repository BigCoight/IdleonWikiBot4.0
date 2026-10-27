"""A screen's drawing, found from a read inside it and run as the game runs it,
over lists the behaviour pushes onto its scratch list in place."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.shapes.drawn import Drawing
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from tests.test_shape_rows_and_pushes import read

#: A behaviour that builds two lists in place and draws a line from them,
#: except where the selected entry is 1.
BUNDLE = (
    'z["scripts.ActorEvents_9"]=ma,ma.__name__="scripts.ActorEvents_9",ma.prototype=E(ta.prototype,{'
    'init:function(){this._GenINFO=[],this._GenINFO[5]=[],this._GenINFO[5].push("A_{"),'
    'this._GenINFO[5].push("B_{"),this._GenINFO[6]=[],this._GenINFO[6].push("X"),this._GenINFO[6].push("Y")},'
    'draw:function(){for(s=0;2>s;)_=s++,this._DummyText="",1==this._GenINFO[2]?this._DummyText+="ONE":'
    'this._DummyText+=y.replace(""+h.string(this._GenINFO[5][_]),"{",""+h.string(this._GenINFO[6][0|c.asNumber(this._GenINFO[2])]))}});'
)


def _drawn(values: dict[str, Any]) -> dict[str, Any]:
    drawing, selected = values["line"], values["selected"]
    return {
        "templates": values["templates"],
        "texts": [drawing.run(line, {selected: pick}) for pick in (0, 1) for line in (0, 1)],
    }


def test_the_drawing_runs_per_line_and_selection_over_the_lists_pushed_onto() -> None:
    record, refused = read(
        Pieces(
            pieces=('$_.replace("" + this._GenINFO[$templates][$line], "{", "" + this._GenINFO[$words][this._GenINFO[$selected]])',),
            holes={"templates": Pushed(onto=True), "line": Drawing(), "words": Pushed(onto=True), "selected": Int()},
            record=_drawn,
        ),
        BUNDLE,
    )
    assert refused == {}
    assert record == {"templates": ["A_{", "B_{"], "texts": ["A_X", "B_X", "ONE", "ONE"]}
