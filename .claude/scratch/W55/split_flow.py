"""One-off move: the value-flow helpers of core/bonuses/stacking.py into core/bonuses/flow.py."""
import pathlib

src = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = src.read_text(encoding="utf-8")

prop_start = t.index("def _property(node: Node, source: bytes) -> str:")
prop_end = t.index("def _divides(node: Node, source: bytes) -> bool:")
block_start = t.index("@dataclass(frozen=True, slots=True)\nclass _Names:")
block_end = t.index("def _number(node: Node | None) -> bool:")
prop = t[prop_start:prop_end]
block = t[block_start:block_end]
assert prop_end <= block_start
t = t[:prop_start] + t[prop_end:block_start] + t[block_end:]

block = block.replace('''def _reads_of(walk: _Walk, local: str) -> list[Node]:
    """Every read of ``local``; for an entry, the reads of its field by a
    computed key too."""
    found = list(walk.reads.get(local, []))
    if local.startswith("DNSM.") and local.endswith("]"):
        found += walk.reads.get(local.split("[", 1)[0] + "[*]", [])
    return found''', '''def _reads_of(reads: Mapping[str, list[Node]], local: str) -> list[Node]:
    """Every read of ``local``; for an entry, the reads of its field by a
    computed key too."""
    found = list(reads.get(local, []))
    if local.startswith("DNSM.") and local.endswith("]"):
        found += reads.get(local.split("[", 1)[0] + "[*]", [])
    return found''')
assert "_Walk" not in block and "walk." not in block, "flow block still names the walk"
uses_choice = "_in_choice(" in t or block.count("_in_choice(") > 1
if not uses_choice:
    i = block.index("def _in_choice(node: Node) -> bool:")
    j = block.index("def _entry(", i)
    block = block[:i] + block[j:]

flow = '''"""Where a value in a rule's code goes: the locals, ``DNSM`` fields, map
entries and lists it is written to, and every place each is read again.

:mod:`core.bonuses.stacking` follows a term through these to the arithmetic
that finally uses it. A name is what the code reads a value back by:
``DNSM.<field>`` for a field whatever alias reads it, ``DNSM.<field>[<key>]``
for an entry of a field's map or list, and the code's own text for a plain
local. A write cuts a plain local's earlier value off only for the reads on
its own paths; a field is never cut off by its own writes (see ``_kinds``).
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import _table_field, _walk
from idleonwikibot.core.extract.code_literals import text_of


''' + prop + block.rstrip() + "\n"
pathlib.Path("idleonwikibot/core/bonuses/flow.py").write_text(flow, encoding="utf-8")

t = t.replace('''from idleonwikibot.core.bonuses.terms import (
    Term,
    _aliases,
    _table_field,
    _walk,
    term_nodes,
)''', '''from idleonwikibot.core.bonuses.flow import (
    _field_locals,
    _local,
    _Names,
    _property,
    _pushes,
    _read_index,
    _reads_of,
    _replaced,
    _write_index,
)
from idleonwikibot.core.bonuses.terms import Term, _aliases, term_nodes''')
t = t.replace("for read in _reads_of(walk, local)", "for read in _reads_of(walk.reads, local)")
src.write_text(t, encoding="utf-8")
