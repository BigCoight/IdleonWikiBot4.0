"""The stat formulas read every block a stat block calls, and a block's fall-through to another."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS, rule_of
from idleonwikibot.facts.shapes.values import table

CODE = (
    'm._customBlock_Holes=function(e,t,i){'
    'return"Cosmo"==e?m._customBlock_Rift("Skill",t,0):m._customBlock_Holes2(e,t,i)};'
    'm._customBlock_Holes2=function(e,t,i){return"Gambit"==e?a.engine.getGameAttribute("Holes")[t]:0};'
    'm._customBlock_Rift=function(e,t,i){return"Skill"==e?2*m._customBlock_Deep(t):0};'
    'm._customBlock_Deep=function(e){return a.engine.getGameAttribute("Rift")[e]};'
    'm._customBlock_Unused=function(e){return"X"==e?1:0};'
)


def _record() -> dict[str, Json]:
    source = CODE.encode("utf-8")
    return table(STAT_FORMULAS.read(parse(source).root_node, source))


def _rules(record: dict[str, Json]) -> set[str]:
    return {f"{block}.{key}" for block, held in table(record, "blocks").items() for key in table(held)}


def test_a_block_a_stat_block_calls_is_read_to_the_last_call() -> None:
    blocks = {rule.partition(".")[0] for rule in _rules(_record())}
    assert {"Holes", "Holes2", "Rift", "Deep"} <= blocks
    assert "Unused" not in blocks


def test_a_key_the_block_hands_on_is_read_in_the_block_it_goes_to() -> None:
    record = _record()
    handed = {block: str(to) for block, to in table(record, "hands_on").items()}
    assert handed == {"Holes": "Holes2"}
    rules = _rules(record)
    assert rule_of(rules, handed, "Holes", "Gambit") == "Holes2.Gambit"
    assert rule_of(rules, handed, "Holes", "Cosmo") == "Holes.Cosmo"
    assert rule_of(rules, handed, "Rift", "Gambit") is None
