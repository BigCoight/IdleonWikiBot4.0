"""Every place a build's readable code reads a stat formula's term.

The readable code is what ``logic`` exports: each rule (``_rules.json``) and each handler
that reads the game's tables (``_handlers.json``). A term is found by the block, table or
save it names and its literal arguments, as the readable code writes them: a block by its
page's name (``Talent`` for ``GetTalentNumber``), an argument with the name the annotator
puts after it (``EtcBonus("108" = % RESEARCH EXP)``).

What the readable code holds bounds what is found: a handler that reads no table has no
page, and a read by a computed argument names no row.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.terms import Argument, Term
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import walk
from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.core.logic.handlers import (
    decipher_handler,
    find_handlers,
    load_handlers,
    reads_tables,
    ruled_blocks,
)
from idleonwikibot.core.logic.report import RENAME, Decipherer, readable_names
from idleonwikibot.core.logic.rewrite import Rewriter
from idleonwikibot.core.logic.rules import load_rules
from idleonwikibot.core.logic.simplify import simplify

#: What a rule read with its block's shared statements adds to the rule's name.
WHOLE = " (with what its block runs first)"

#: What an event's name takes on where the pages hold another of its name.
OTHER = " (another)"
#: A block called with a row's number: ``_customBlock_Sailing("ArtifactBonus",9``.
_ROW = re.compile(rb'_customBlock_\w+\((?:"[^"]*",)?-?\d')

#: One argument of a written term: a quoted text, a number, or ``·`` for a computed one.
_ARGUMENT = re.compile(r"'(?P<text>(?:[^'\\]|\\.)*)'|(?P<number>-?\d+(?:\.\d+)?)|(?P<computed>·)")
#: How a term writes a table of worked-out totals and a save, and the readable code its tables.
TABLE, SAVE = str(Term("table", "")), str(Term("save", ""))
CACHED = f"cache.{TABLE}"
#: A written term: its name, its bracket, and what the bracket holds.
_WRITTEN = re.compile(rf"(?P<table>{re.escape(TABLE)}|{re.escape(SAVE)})?(?P<name>\w+)(?:[(\[](?P<arguments>.*)[)\]])?$", re.DOTALL)
#: What stands before a term that is no call.
_KINDS: dict[str | None, str] = {TABLE: "table", SAVE: "save"}
#: The name the annotator writes after an argument.
_NOTE = r"(?: = [^\n]*?)?"
#: What a term's text starts with in the readable code, up to its first bracket or dot.
_HEAD = re.compile(rf"\b(?:{re.escape(CACHED)}|{re.escape(SAVE)})?\w+")


def written_term(text: str) -> Term:
    """The term a grant's ``term`` writes (:meth:`Term.__str__`).

    Raises:
        ValueError: If ``text`` is no written term.
    """
    found = _WRITTEN.match(text)
    if found is None:
        raise ValueError(f"not a term: {text!r}")
    arguments: list[Argument] = []
    table: str | None = found["table"]
    written: str | None = found["arguments"]
    for one in _ARGUMENT.finditer(written if written is not None else ""):
        if one["text"] is not None:
            arguments.append(group_of(one, "text").replace("\\'", "'"))
        elif one["number"] is not None:
            value = float(group_of(one, "number"))
            arguments.append(int(value) if "." not in group_of(one, "number") else value)
        else:
            arguments.append(None)
    kind = _KINDS.get(table, "call")
    if kind == "call" and text.endswith("]"):
        # A worn total (``TotalStatsDN[STR]``): the total's stat is the rule's, no key the code writes.
        return Term("table", group_of(found, "name"))
    return Term(kind, group_of(found, "name"), tuple(arguments))


@dataclass(frozen=True, slots=True)
class CodeRead:
    """One place the code reads a term: the rule or handler, and where in its text."""

    place: str
    start: int
    end: int
    #: The place is a handler: a screen or an event, not a rule.
    handler: bool = False


def _order(one: CodeRead) -> tuple[bool, str, int]:
    return one.handler, one.place, one.start


def in_order(reads: Iterable[CodeRead]) -> list[CodeRead]:
    """The reads with the rules first, then the handlers, each by name and place."""
    return sorted(reads, key=_order)


def _said(argument: Argument) -> str:
    """The pattern of one literal argument as the readable code writes it, its note with it."""
    shown = f'"{argument}"' if isinstance(argument, str) else str(argument)
    return re.escape(shown) + _NOTE


def _pattern(term: Term) -> re.Pattern[str]:
    """What ``term`` looks like in the readable code, from its first character to its last bracket."""
    if term.kind == "call":
        arguments = [_said(one) if one is not None else r"[^\n]*?" for one in term.args]
        return re.compile(re.escape(RENAME.get(term.name, term.name)) + r"\(" + ", ".join(arguments) + r"(?=[,)])")
    head = (CACHED if term.kind == "table" else SAVE) + term.name
    steps = [rf"(?:\.{re.escape(one)}\b|\[{_said(one)}\])" if isinstance(one, str) else rf"\[{_said(one)}\]"
             for one in term.args if one is not None]
    return re.compile(re.escape(head) + r"\b" + "".join(steps))


def _readable(code: str, names: dict[str, str]) -> str:
    """A stored rule's code as the logic pages write code, with no names put beside its numbers."""
    source = code.encode()
    root = parse(source).root_node
    body = next(node for node in walk(root) if node.type == "statement_block")
    return simplify(Rewriter(source, rename=RENAME, names=names).rewrite(body, position="statement").text)


def reads_a_row(code: bytes) -> bool:
    """Whether a handler's code calls a block with a row's number, and reads none of the game's tables."""
    return _ROW.search(code) is not None and not reads_tables(code)


@dataclass
class GameCode:
    """A build's readable code, by rule and handler name."""

    texts: Mapping[str, str]
    handlers: frozenset[str] = frozenset()
    _heads: dict[str, list[tuple[str, int]]] = field(default_factory=dict, repr=False)

    @classmethod
    def load(cls, label: str, exported_root: Path) -> GameCode:
        """The code ``logic`` exported for a build.

        Raises:
            FileNotFoundError: If the build's logic was never exported, with the command that writes it.
        """
        rules = {name: one.formula for name, one in load_rules(label, exported_root).items()}
        handlers = {name: one.formula for name, one in load_handlers(label, exported_root).items()}
        return cls({**handlers, **rules}, frozenset(handlers) - frozenset(rules))

    def with_events(self, bundle: bytes, label: str) -> GameCode:
        """This code with each handler that reads a row by its number and no table, which the logic pages leave out."""
        decipherer = Decipherer(label, bundle)
        found = find_handlers(decipherer.tree, bundle, ruled_blocks(decipherer), reads_a_row)
        texts = {one.name if one.name not in self.texts else f"{one.name}{OTHER}": decipher_handler(decipherer, one).formula for one in found}
        return GameCode({**self.texts, **texts}, self.handlers | texts.keys())

    @staticmethod
    def block(term: Term) -> str:
        """The block a call reads, by its name in the readable code."""
        return RENAME.get(term.name, term.name)

    def written(self, term: Term) -> str:
        """A call as the readable code writes it, up to the last argument ``term`` gives, all of them known."""
        said = ", ".join(f'"{one}"' if isinstance(one, str) else str(one) for one in term.args)
        return f"{self.block(term)}({said}"

    def with_formulas(self, formulas: Formulas, wanted: Iterable[str]) -> GameCode:
        """This code with each ``wanted`` stat rule as the ``stat_formulas`` fact holds it, the statements its block
        runs ahead of its branches with it, which the logic pages leave out."""
        names = readable_names()
        texts = {f"{rule}{WHOLE}": _readable(formulas.code(rule), names) for rule in sorted(set(wanted)) if rule in formulas.rules}
        return GameCode({**self.texts, **texts}, self.handlers)

    def _starts(self, head: str) -> list[tuple[str, int]]:
        """Each place a name is written, by the text it starts with."""
        if not self._heads:
            found: dict[str, list[tuple[str, int]]] = defaultdict(list)
            for place, text in self.texts.items():
                for one in _HEAD.finditer(text):
                    found[one.group()].append((place, one.start()))
            self._heads = dict(found)
        return self._heads.get(head, [])

    def reads(self, term: Term) -> list[CodeRead]:
        """Every place the code reads ``term``: the rules first, then the handlers."""
        name = RENAME.get(term.name, term.name) if term.kind == "call" else term.name
        head = {"table": CACHED, "save": SAVE}.get(term.kind, "") + name
        pattern = _pattern(term)
        found: list[CodeRead] = []
        for place, start in self._starts(head):
            read = pattern.match(self.texts[place], start)
            if read is not None:
                found.append(CodeRead(place, start, read.end(), place in self.handlers))
        return in_order(found)

    def reads_of_rule(self, rule: str) -> list[CodeRead]:
        """Every place the code reads the rule ``<block>.<key>`` outside itself: a call by its key, or of a block
        that is one rule."""
        block, _, key = rule.partition(".")
        term = Term("call", block, () if block == key else (key,))
        if block == key:
            head = RENAME.get(block, block)
            whole = [CodeRead(place, start, start + len(head), place in self.handlers)
                     for place, start in self._starts(head) if self.texts[place][start + len(head):][:1] == "("]
            return [one for one in whole if one.place != rule]
        return [one for one in self.reads(term) if one.place != rule]
