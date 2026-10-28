"""Which code a fact reads: sliced by its reader, and kept in its record."""

from __future__ import annotations

from pydantic import RootModel
from tree_sitter import Node

from idleonwikibot.core.coverage.fact_reads import FactReads, spellings, trace_facts
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.repos._core.places import Place

SOURCE = b'function f(){return [5, 15, 25, 40]}function g(){return [7, 8, 9, 10]}'


class _Numbers(RootModel[dict[str, list[float]]]):
    pass


def _numbers(node: Node) -> list[Node]:
    if node.type == "number":
        return [node]
    return [one for child in node.named_children for one in _numbers(child)]


def _keeps_f(root: Node, source: bytes) -> Record:
    # Reads every number in the file, keeps only `f`'s.
    seen = [float(text_of(one, source)) for one in _numbers(root)]
    return {"f": [one for one in seen if one in (5, 15, 25, 40)]}


KEEPS_F = Fact(name="keeps_f", about="", at=WHOLE_FILE, read=_keeps_f, gives=_Numbers, place=Place("Rules"))


def _spans(source: bytes, function: int) -> list[tuple[int, int]]:
    node = parse(source).root_node.named_children[function]
    return [(one.start_byte, one.end_byte) for one in _numbers(node)]


def test_a_fact_reads_what_it_sliced_and_kept() -> None:
    traced = trace_facts(parse(SOURCE), SOURCE, (KEEPS_F,))
    assert traced.reader_of(_spans(SOURCE, 0), SOURCE) == "keeps_f"


def test_slicing_without_keeping_is_a_search_not_a_read() -> None:
    # The reader slices `g`'s numbers too; its record holds none of them.
    traced = trace_facts(parse(SOURCE), SOURCE, (KEEPS_F,))
    assert traced.reader_of(_spans(SOURCE, 1), SOURCE) is None


def test_keeping_a_value_without_slicing_it_is_not_a_read() -> None:
    # A record holding `100` holds a value half the bundle's literals share.
    reads = FactReads(kept={"common": {"5.0", "15.0", "25.0", "40.0"}})
    assert reads.reader_of(_spans(SOURCE, 0), SOURCE) is None


def test_a_packed_string_is_spelt_as_each_of_its_numbers() -> None:
    assert {"15.0", "250.0"} <= spellings('"0 1 5 10 15 250"')
    # A digit inside a name is not a number of its own.
    assert "1.0" not in spellings('"Grasslands1"')
