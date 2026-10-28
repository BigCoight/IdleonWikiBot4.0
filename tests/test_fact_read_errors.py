"""A fact that raises an extraction error is refused alone; the facts beside it still read."""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import ManifestError
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Seen(Model):
    """A record that only says it was read."""

    seen: bool


def _reads(_root: Node, _source: bytes) -> Record:
    return {"seen": True}


def _breaks(_root: Node, _source: bytes) -> Any:
    raise ManifestError("an asset manifest of an older form")


def _fact(name: str, read: Any) -> Fact[Seen]:
    return Fact(name=name, about=name, at=WHOLE_FILE, read=read, gives=Seen, place=Place("Rules"))


def test_an_extraction_error_refuses_its_fact_and_the_others_still_read() -> None:
    source = b"var a = 1;"
    records, refused = read_facts(parse(source), source, (_fact("breaks", _breaks), _fact("reads", _reads)))
    assert records == {"reads": {"seen": True}}
    assert "older form" in refused["breaks"]
