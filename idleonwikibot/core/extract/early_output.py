"""The game's earlier compiler output, rewritten into the forms the code facts read.

Builds to January 2023 were compiled unminified (40 to 51 MB); from February
2023 the bundle is minified (16 MB on its first day). Every code fact is
written for the minified form. **The two differ in how they write things, not
in what the code does**: the same branch of the same box rolls the same draw
against the same thresholds in both. This rewrites the earlier forms into the
later ones, so a fact reads an early build as it reads a current one:

=============================  ==================================================
Earlier output                 Rewritten as
=============================  ==================================================
``null!=d.X?G.setReserved(     ``G.h.X=V``, the plain attribute write
"X",V):G.h.X=V``
``null!=d.X?G.getReserved(     ``G.h.X``
"X"):G.h.X``, and the same
with a key variable
the six-way cast of a value    ``c.asNumber(R)``
to a number
``var a=X,b=Y``                ``a=X,b=Y``
``n=this`` and ``n._X`` in     ``this._X``: the alias of ``this`` a closure keeps
the function declaring it
an attribute read into a       the attribute indexed in place, within the
temporary, then indexed        statement
``G=E.gameAttributes`` then    ``E.gameAttributes.h.X=``, to the end of the block
``G.h.X=``
=============================  ==================================================

**Only an early build is rewritten**, told by its `setReserved` writes: every
early capture holds tens of thousands and no minified one holds any. Each
rewrite matches its whole form, with the parts that must agree checked by back
reference, so text that only resembles one is left alone. The result must parse
as cleanly as the input did, or nothing is rewritten.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches
from idleonwikibot.core.extract.locate import parse

#: How the earlier output writes a game attribute, and how many writes mark a
#: build as early. A minified build holds none.
EARLY_MARK, EARLY_AT_LEAST = b'.setReserved("', 100

#: A name, starting where a name can start and at most 31 characters long. The
#: bundle embeds long runs of letters (encoded data); an unbounded name would be
#: rescanned from every position in such a run, which takes the pass from
#: seconds to tens of minutes.
_ID = r"(?<![\w$])[A-Za-z_$][\w$]{0,30}"
_PATH = rf"{_ID}(?:\.{_ID}){{0,8}}"

#: (name, pattern, replacement), applied in this order.
REWRITES: tuple[tuple[str, re.Pattern[str], str], ...] = (
    (
        "set-reserved",
        re.compile(
            rf'null!={_ID}\.({_ID})\?({_PATH})\.setReserved\("\1",'
            r"([^():]*?(?:\([^()]*\))?[^():]*?)\):\2\.h\.\1=\3(?=[,;)}])"
        ),
        r"\2.h.\1=\3",
    ),
    (
        "get-reserved",
        re.compile(rf'null!={_ID}\.({_ID})\?({_PATH})\.getReserved\("\1"\):\2\.h\.\1'),
        r"\2.h.\1",
    ),
    (
        "get-reserved-key",
        re.compile(
            rf"\(null!={_ID}\[({_ID})\]\?({_PATH})\.getReserved\(\1\):\2\.h\[\1\]\)"
        ),
        r"\2.h[\1]",
    ),
    (
        "set-reserved-key",
        re.compile(
            rf"null!={_ID}\[({_ID})\]\?({_PATH})\.setReserved\(\1,({_ID})\):\2\.h\[\1\]=\3"
        ),
        r"\2.h[\1]=\3",
    ),
    (
        "as-number",
        re.compile(
            rf'null==({_ID})\?0:"number"==typeof \1\?{_ID}\.__cast\(\1,{_ID}\):'
            rf'"number"==typeof \1&&\(0\|\1\)===\1\?{_ID}\.__cast\(\1,{_ID}\):'
            rf'"boolean"==typeof \1\?{_ID}\.__cast\(\1,{_ID}\)\?1:0:'
            rf'"string"==typeof \1\?parseFloat\(\1\):parseFloat\({_ID}\.string\(\1\)\)'
        ),
        r"c.asNumber(\1)",
    ),
    ("var", re.compile(r"(?<=[;{}()])var (?=[A-Za-z_$])"), ""),
    # T=X.engine.getGameAttribute("A"),S=Y.actor.getValue(..)<test>T[0|(c.asNumber(S))]
    #   -> the test indexes the attribute itself, as the minified form does
    (
        "indexed-attribute",
        re.compile(
            rf'({_ID})=({_ID}\.engine\.getGameAttribute\("[^"]+"\)),({_ID})=({_PATH}\.getValue\([^()]*\))'
            r"([,;][^;{}]{0,60}?)\1\[0\|\(c\.asNumber\(\3\)\)\]"
        ),
        r"\1=\2,\3=\4\5\2[0|(c.asNumber(\4))]",
    ),
    # G=E.gameAttributes;..G.h.X=  ->  E.gameAttributes.h.X=  (within 400 characters,
    #   in the same block)
    (
        "attribute-alias",
        re.compile(rf"({_ID})=({_PATH})\.gameAttributes([,;][^{{}}]{{0,400}}?)\b\1\.h\."),
        r"\1=\2.gameAttributes\3\2.gameAttributes.h.",
    ),
)

#: The most times one rewrite is repeated over the text.
PASSES = 10

#: The functions a ``this`` alias is scoped to.
FUNCTIONS = ("function_expression", "function_declaration", "method_definition")


def is_early(source: bytes) -> bool:
    """Whether ``source`` is the earlier compiler's output."""
    return source.count(EARLY_MARK) >= EARLY_AT_LEAST


def normalise(source: bytes) -> bytes:
    """``source`` in the minified forms if it is early output; otherwise unchanged.

    Raises nothing: if the rewritten text does not parse as cleanly as the
    original, the original is returned, since a fact reading broken text would
    refuse more than it reads.
    """
    if not is_early(source):
        return source
    text = source.decode("utf-8")
    for _name, pattern, replacement in REWRITES:
        # A rewrite can uncover another of its own kind (several writes through
        # one alias); it is repeated until it finds none.
        for _ in range(PASSES):
            text, found = pattern.subn(replacement, text)
            if not found:
                break
    rewritten = _this_aliases(text.encode("utf-8"))
    if parse(rewritten).root_node.has_error and not parse(source).root_node.has_error:
        return source
    return rewritten


def counts(source: bytes) -> dict[str, int]:
    """How often each rewrite matches ``source``: for a report, not for reading."""
    text = source.decode("utf-8")
    return {name: len(pattern.findall(text)) for name, pattern, _ in REWRITES}


def _this_aliases(source: bytes) -> bytes:
    """``n._X`` as ``this._X`` within the function that sets ``n=this``.

    A closure cannot use ``this``, so the earlier output keeps it in a variable;
    the facts match ``this._TRIGGERtext`` and the like. Only members starting
    with ``_`` are rewritten -- a behaviour's own fields -- so a variable that
    happens to share the alias's name elsewhere is untouched.
    """
    tree = parse(source)
    edits: list[tuple[int, int]] = []
    for found in matches(
        tree.root_node,
        "((assignment_expression left: (identifier) @alias right: (this)) @set)",
    ):
        alias = source[found["alias"].start_byte : found["alias"].end_byte]
        scope = _enclosing_function(found["set"])
        if scope is None:
            continue
        for use in matches(
            scope,
            "((member_expression object: (identifier) @object property: (property_identifier) @field))",
        ):
            name = source[use["object"].start_byte : use["object"].end_byte]
            field = source[use["field"].start_byte : use["field"].end_byte]
            if name == alias and field.startswith(b"_"):
                edits.append((use["object"].start_byte, use["object"].end_byte))
    out = bytearray(source)
    for start, end in sorted(set(edits), reverse=True):
        out[start:end] = b"this"
    return bytes(out)


def _enclosing_function(node: Node) -> Node | None:
    parent = node.parent
    while parent is not None and parent.type not in FUNCTIONS:
        parent = parent.parent
    return parent
