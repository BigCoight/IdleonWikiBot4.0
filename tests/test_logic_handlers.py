"""Tests for the handlers that read the game's tables, rendered beside the rules.

Each bundle here is written in the shape the real one has: a behaviour class
named by `__name__` whose prototype holds its handlers, and table reads through
`getGameAttribute("CustomLists").h`.
"""

from __future__ import annotations

import pytest
from conftest import NOT_EXTRACTED

from idleonwikibot.core.cli.resolve import bundle_for
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.runner import MANIFEST
from idleonwikibot.core.logic.handlers import (
    Handler,
    decipher_handler,
    drawing_context,
    find_handlers,
    ruled_blocks,
    tables_read,
)
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import ARCHIVE_ROOT, Archive, MissingArtefact
from idleonwikibot.paths import SECTIONS_ROOT

TABLE = b'a.engine.getGameAttribute("CustomLists").h'


def bundle(*members: bytes) -> bytes:
    """One behaviour class, `scripts.ActorEvents_548`, with these members."""
    return (
        b'Oq.__name__ = "scripts.ActorEvents_548", Oq.prototype = E(ua.prototype, {'
        + b", ".join(members)
        + b"});"
    )


def only(source: bytes, ruled: set[str] | None = None) -> list[Handler]:
    return find_handlers(parse(source), source, ruled or set())


class TestWhichBodiesAreHandlers:
    def test_a_handler_that_reads_a_table_is_named_by_its_class(self) -> None:
        source = bundle(b"init: function () { this._X = " + TABLE + b".ChipDesc.length; }")
        assert [one.name for one in only(source)] == ["ActorEvents_548.init"]

    def test_a_handler_that_reads_no_table_is_left_out(self) -> None:
        source = bundle(b"_event_KILL: function (e) { this._X = 1; }")
        assert only(source) == []

    def test_a_block_the_rule_corpus_renders_stays_a_rule(self) -> None:
        # `ActionBlock` holds a string chain, so it is already rules.
        source = (
            b'w.__name__ = "scripts.ActorEvents_266";'
            b"w._customBlock_ActionBlock = function (e, t) { q.x = " + TABLE + b".A[0]; };"
            b"w._customBlock_MonsterKill = function (e, t) { q.x = " + TABLE + b".A[1]; };"
        )
        found = [one.name for one in only(source, {"ActionBlock"})]
        assert found == ["ActorEvents_266._customBlock_MonsterKill"]

    def test_a_block_that_returns_a_value_is_a_rule(self) -> None:
        source = (
            b'w.__name__ = "scripts.ActorEvents_266";'
            b"w._customBlock_Chips = function (e) { return " + TABLE + b".ChipDesc[e][3]; };"
        )
        assert only(source) == []


class TestTheTablesAHandlerReads:
    def columns(self, body: bytes) -> list[str]:
        source = bundle(b"_event_Click: function (e) {" + body + b"}")
        found = only(source)
        assert len(found) == 1
        return tables_read(found[0].body, source)

    def test_a_literal_index_is_kept_and_a_computed_one_is_a_star(self) -> None:
        assert self.columns(b"this._X = " + TABLE + b".WorshipBASEinfos[0|t][6];") == [
            "WorshipBASEinfos[*][6]"
        ]

    def test_a_read_through_a_field_set_from_the_table_counts(self) -> None:
        # The task board's purchase check: the row is parked in a field and
        # its columns read off the field.
        body = (
            b"this._DummyList = " + TABLE + b".TaskShopDesc[0|s][t],"
            b"q.x >= this._DummyList[6] && q.y < this._DummyList[5] && (this._Z = 1);"
        )
        assert self.columns(body) == [
            "TaskShopDesc[*][*]",
            "TaskShopDesc[*][*][5]",
            "TaskShopDesc[*][*][6]",
        ]

    def test_a_field_written_again_stops_counting(self) -> None:
        body = (
            b"this._L = " + TABLE + b".A[0];"
            b"this._L = [];"
            b"q.x = this._L[4];"
        )
        assert self.columns(body) == ["A[0]"]


class TestTheDrawingContext:
    def test_a_first_parameter_drawn_with_is_the_context(self) -> None:
        source = bundle(b"_event_Draw: function (e, t, i) { e.drawString(" + TABLE + b".A[0], 1, 2); }")
        [handler] = only(source)
        assert drawing_context(handler, source) == "e"

    def test_a_handler_that_does_not_draw_has_none(self) -> None:
        source = bundle(b"_event_Click: function (e) { this._X = " + TABLE + b".A[0]; }")
        [handler] = only(source)
        assert drawing_context(handler, source) is None


# -- the two worked checks, against the 1.22 bundle ---------------------------


@pytest.fixture(scope="module")
def handlers_122() -> tuple[Decipherer, dict[str, Handler]]:
    """1.22's handlers that read the game's tables, found once for the module."""
    if not (SECTIONS_ROOT / "1.22" / MANIFEST).is_file():
        pytest.skip(NOT_EXTRACTED.format(label="1.22"))
    try:
        bundle = bundle_for(Archive(ARCHIVE_ROOT), "1.22").source
    except MissingArtefact:  # pragma: no cover
        pytest.skip("the 1.22 bundle is not archived in this checkout")
    if bundle is None:  # pragma: no cover
        pytest.skip("the 1.22 bundle is not archived in this checkout")
    decipherer = Decipherer("1.22", bundle=bundle.data)
    found = find_handlers(decipherer.tree, decipherer.source, ruled_blocks(decipherer))
    return decipherer, {one.name: one for one in found}


def readers(found: tuple[Decipherer, dict[str, Handler]], column: str) -> list[str]:
    decipherer, handlers = found
    return [
        name
        for name, one in handlers.items()
        if column in tables_read(one.body, decipherer.source)
    ]


@pytest.mark.slow
class TestTheWorkedChecks:
    """What the brief requires the export to answer without the raw bundle."""

    def test_the_chip_repository_rotation_reads_as_the_code_runs(
        self, handlers_122: tuple[Decipherer, dict[str, Handler]]
    ) -> None:
        # Its setup code, `ActorEvents_548.init`: three seeded draws, the
        # re-draw of a slot that repeats the last one, and the correction that
        # runs over all three slots.
        decipherer, handlers = handlers_122
        formula = decipher_handler(decipherer, handlers["ActorEvents_548.init"]).formula
        lines = [line.strip() for line in formula.split("\n")]
        seed = lines.index("FirebaseStorage.makeRandom(round(this._DN1))")
        assert lines[seed + 1] == "this._DN2 = floor(1000 * FirebaseStorage.getRandom())"
        assert "value" not in lines
        # `len - 10 * (1 - d)`, not `(len - 10) * (1 - d)`.
        assert "len(CustomLists.ChipDesc) - 10 * (1 - this._DN5)" in formula
        # The last three-slot loop: the draws are one too, now counted.
        correction = len(lines) - 1 - lines[::-1].index("for i in range(3):")
        assert "this._GenINFO[102][i] = max(1, this._GenINFO[102][i] - 10)" in lines[
            correction : correction + 6
        ]

    def test_task_8s_columns_are_found_by_their_column(
        self, handlers_122: tuple[Decipherer, dict[str, Handler]]
    ) -> None:
        # A shop's purchase check, read through the field it parks the row in;
        # the worship trial's start; a companion's sprite placement.
        assert "ActorEvents_312._event_" in readers(handlers_122, "TaskShopDesc[*][*][5]")
        assert "ActorEvents_340._event_3" in readers(handlers_122, "WorshipBASEinfos[*][6]")
        assert "ActorEvents_577._customEvent_CompStuff" in readers(
            handlers_122, "CompanionDB[*][5]"
        )
