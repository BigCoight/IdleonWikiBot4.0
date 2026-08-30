"""Give every token of a rendered rule a kind, once, for every surface.

The rule pages, the changelog and the app's rule browser all draw the same
pseudocode, and each of them wants it coloured. **One classifier answers all
three.** Two implementations of "what is this token" disagree eventually, and
the disagreement is invisible: the page says a name is a shipped table and the
changelog says it is save state, and nothing fails.

So this module answers only *what a token is*, never how it is drawn.
:func:`classify` turns one rendered line into :class:`Piece` values covering it
character for character, and each renderer decides what a :class:`Kind` looks
like -- HTML spans in a document and in the app, ANSI in a terminal.

**A kind it cannot name renders plain.** 5.6% of the corpus is the game's own
parameter letters (`t`, `i`, `s`) and engine residue (`ActorEvents_20`,
`gameAttributes`); guessing at those would be a confident wrong claim about
what a name is, and plain is the honest answer.

**Nothing here is the only thing saying what a token is.** Every kind is
redundant with the text it covers -- `save.` and `cache.` are spelled out on
every read, a string carries its quotes, `then` is the word *then*. A reader
with no colour, on GitHub or otherwise, loses nothing but the speed.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from enum import StrEnum
from html import escape

from idleonwikibot.core.logic.tokens import TOKEN


class Kind(StrEnum):
    """What one piece of a rendered rule is."""

    KEYWORD = "keyword"
    #: This project's own words -- `then`, and `is set` / `is not set` as one
    #: phrase. Decisions 62 and 65 put them on the page; they are not Python
    #: and they are not the game's either.
    OURS = "ours"
    #: A name this project invented: a loop counter renamed `index`, the
    #: compiler's scratch register renamed `temp`, a hoisted read named
    #: `<Container>_entry`. The game's own `t` and `i` are not these.
    INVENTED = "invented"
    SAVE = "save"
    CACHE = "cache"
    TABLE = "table"
    CALL = "call"
    NUMBER = "number"
    STRING = "string"
    #: The name behind a **confirmed** slot -- `Dungeon XP` of
    #: `[71 = Dungeon XP]`. The atlas agreed to it, so it is worth reading and
    #: is drawn to be read.
    ANNOTATION = "annotation"
    #: A name **nobody has confirmed** -- `Meal levels` of `[0 ?Meal levels]`,
    #: and the `ninja` of `floor(?ninja)`. Drawn like a note in the margin,
    #: because that is what it is: not the game's own text, and not yet a fact.
    #: Rendering it as the loudest thing in the read said the opposite.
    PROPOSAL = "proposal"
    #: The `=` or `?` of an annotation. Its own kind because the difference
    #: between a slot the atlas confirmed and a name nobody has agreed to is
    #: the single most important thing on the line, and it is one character.
    MARKER = "marker"
    #: A resolved span of slots, `9..17`.
    SPAN = "span"
    COMMENT = "comment"
    OPERATOR = "operator"
    PUNCTUATION = "punctuation"
    #: Named by nothing above, and drawn as nothing.
    PLAIN = "plain"


@dataclass(frozen=True)
class Piece:
    """A run of one kind. Concatenated, the pieces are the line."""

    kind: Kind
    text: str


#: The language the pages are written in (decision 39), plus `new`, which the
#: rewriter leaves in front of an engine constructor.
KEYWORDS = frozenset(
    {
        "if", "elif", "else", "for", "in", "while", "break", "continue",
        "return", "and", "or", "not", "new",
    }
)

#: Words that are this project's and nobody else's.
OURS_WORDS = frozenset({"then"})

#: The roots a read starts from, and what each one is.
ROOTS = {
    "save": Kind.SAVE,
    "cache": Kind.CACHE,
    "CustomLists": Kind.TABLE,
    "CustomMaps": Kind.TABLE,
}

#: What opens an annotation's slot number. `[54 = BaseBreedChance]` in a
#: subscript, `Talent(1, 26 = CMON OUT CRYSTALS)` in an argument.
_ANNOTATION_OPENS = frozenset("[(,")

#: What closes one.
_ANNOTATION_CLOSES = frozenset("])")

_PUNCTUATION = frozenset("()[],")

#: The one character decision 29 reserved for a note the renderer added. It
#: occurs nowhere in the game's own rendered text, which is why a bare find is
#: enough to split a comment off.
COMMENT_MARK = "#"


def classify(line: str) -> list[Piece]:
    """One rendered line, as pieces covering it character for character.

    The whole line is classified at once because a token's kind depends on its
    neighbours: a name is a call because a `(` follows it, and `set` is ours
    because `is` came before it. Callers that need the line in parts classify
    it whole and then :func:`cut` it, rather than classifying each part.

    Returns:
        Pieces whose texts concatenate back to ``line`` exactly, including
        every space. Adjacent pieces never share a kind.
    """
    mark = line.find(COMMENT_MARK)
    body, comment = (line[:mark], line[mark:]) if mark >= 0 else (line, "")

    found = list(TOKEN.finditer(body))
    kinds = _kinds([m.group(0) for m in found])

    pieces: list[Piece] = []
    at = 0
    for match, kind in zip(found, kinds, strict=True):
        if match.start() > at:
            pieces.append(Piece(Kind.PLAIN, body[at : match.start()]))
        pieces.append(Piece(kind, match.group(0)))
        at = match.end()
    if at < len(body):
        pieces.append(Piece(Kind.PLAIN, body[at:]))
    if comment:
        pieces.append(Piece(Kind.COMMENT, comment))
    return _merge(pieces)


def cut(pieces: Sequence[Piece], lengths: Iterable[int]) -> list[list[Piece]]:
    """Split one line's pieces into runs of the given character lengths.

    A changelog mark covers a slice of the line and does not respect a token:
    half of `cache.DNSM.SailzCR` can be inside a changed run and half outside.
    The line is classified whole -- so the token is still recognised -- and
    then divided here, each half keeping the kind the whole token earned.

    Raises:
        ValueError: If the lengths do not add up to the pieces' own length.
            A run that does not cover the line means the caller and this
            module disagree about what the line is, and drawing something
            plausible over the top of that would hide it.
    """
    remaining = list(pieces)
    out: list[list[Piece]] = []
    for length in lengths:
        run: list[Piece] = []
        want = length
        while want > 0:
            if not remaining:
                raise ValueError("the runs are longer than the line they cover")
            head = remaining[0]
            if len(head.text) <= want:
                run.append(head)
                want -= len(head.text)
                remaining.pop(0)
                continue
            run.append(Piece(head.kind, head.text[:want]))
            remaining[0] = Piece(head.kind, head.text[want:])
            want = 0
        out.append(run)
    if remaining:
        raise ValueError("the runs are shorter than the line they cover")
    return out


def _kinds(tokens: list[str]) -> list[Kind]:
    """A kind per token, from the token and its neighbours."""
    kinds = [_alone(tok, _next(tokens, i)) for i, tok in enumerate(tokens)]
    for start, stop in _annotations(tokens):
        named = Kind.ANNOTATION if tokens[start] == "=" else Kind.PROPOSAL
        for i in range(start, stop):
            if tokens[i] in "=?":
                kinds[i] = Kind.MARKER
            elif tokens[i][:1].isalpha() or tokens[i].startswith("_"):
                kinds[i] = named
    for i, token in enumerate(tokens):
        # A proposed name for a rule's own input -- `floor(?ninja)`. Nobody has
        # agreed to it either, so it recedes the same way.
        if token == "?" and _is_name(_next(tokens, i)):
            kinds[i] = Kind.MARKER
            kinds[i + 1] = Kind.PROPOSAL
    for i in _phrases(tokens):
        kinds[i] = Kind.OURS
    return kinds


def _alone(token: str, following: str) -> Kind:
    """What a token is when nothing around it has spoken yet."""
    if token.startswith('"'):
        return Kind.STRING
    if ".." in token:
        return Kind.SPAN
    if token[:1].isdigit():
        return Kind.NUMBER
    if _is_name(token):
        if token in KEYWORDS:
            return Kind.KEYWORD
        if token in OURS_WORDS:
            return Kind.OURS
        root = token.split(".", 1)[0]
        if "." in token and root in ROOTS:
            return ROOTS[root]
        if _invented(token):
            return Kind.INVENTED
        return Kind.CALL if following == "(" else Kind.PLAIN
    return Kind.PUNCTUATION if token in _PUNCTUATION else Kind.OPERATOR


def _invented(token: str) -> bool:
    """Whether this is a name this package made up rather than read.

    The three families Task 33 introduced, and nothing else: a loop counter
    (`index`, `index2`), the compiler's scratch register (`temp`, `temp2`) and
    a hoisted read (`PlayerDATABASE_entry`, `NjEQ_entry2`). A proposed name
    carries its own `?` and is an annotation, not one of these.
    """
    stem = token.rstrip("0123456789")
    return stem in {"index", "temp"} or stem.endswith("_entry")


def _is_name(token: str) -> bool:
    return token[:1].isalpha() or token[:1] == "_"


def _next(tokens: list[str], index: int) -> str:
    return tokens[index + 1] if index + 1 < len(tokens) else ""


def _annotations(tokens: list[str]) -> list[tuple[int, int]]:
    """Where each `N = Name` or `N ?name` sits, as half-open token ranges.

    An annotation is a slot number and a name written *inside* a subscript or
    an argument list. Requiring the opener is what keeps a plain assignment --
    `save.Thing[0] = 5` -- from reading as one.
    """
    found: list[tuple[int, int]] = []
    for i, token in enumerate(tokens):
        if token not in "=?" or i < 2:
            continue
        if tokens[i - 2] not in _ANNOTATION_OPENS or not tokens[i - 1][:1].isdigit():
            continue
        stop = i
        while stop < len(tokens) and tokens[stop] not in _ANNOTATION_CLOSES:
            stop += 1
        found.append((i, stop))
    return found


def _phrases(tokens: list[str]) -> list[int]:
    """Every token index inside an `is set` or `is not set`.

    One idea gets one kind. Decision 65's cache-miss probe is a single
    question -- *has this been worked out yet* -- and splitting it into two
    keywords and a verb says it is three.
    """
    inside: list[int] = []
    for i, token in enumerate(tokens):
        if token != "is":
            continue
        if tokens[i : i + 3] == ["is", "not", "set"]:
            inside += [i, i + 1, i + 2]
        elif tokens[i : i + 2] == ["is", "set"]:
            inside += [i, i + 1]
    return inside


def _merge(pieces: list[Piece]) -> list[Piece]:
    """Join neighbours of one kind, and close a phrase over its own spaces.

    `is not set` arrives as three tokens with two spaces between them; drawn as
    five pieces the phrase is underlined in three parts. Only a kind that is
    genuinely a phrase closes over a space -- a keyword does not, or `return if`
    would come out as one word.
    """
    out: list[Piece] = []
    phrasing = {Kind.OURS, Kind.ANNOTATION, Kind.PROPOSAL}
    for piece in pieces:
        if out and out[-1].kind == piece.kind:
            out[-1] = Piece(piece.kind, out[-1].text + piece.text)
        elif (
            len(out) >= 2
            and piece.kind in phrasing
            and out[-2].kind == piece.kind
            and out[-1].kind is Kind.PLAIN
            and not out[-1].text.strip()
        ):
            joined = out[-2].text + out[-1].text + piece.text
            out[-2:] = [Piece(piece.kind, joined)]
        else:
            out.append(piece)
    return out


# ----------------------------------------------------------------------
# renderers


#: What each kind is drawn in where there is no stylesheet to reach for --
#: the written pages and the changelog, which are `.md` files a viewer opens
#: directly. **Mid-tones on purpose**: the same hex has to stay legible on a
#: white ground and on a near-black one, because the file does not know which
#: it will be opened on and cannot carry a media query. GitHub strips `style`
#: altogether, which is what the emphasis and the words themselves are for.
INK = {
    Kind.KEYWORD: "#c2255c",
    Kind.OURS: "#c2255c",
    Kind.INVENTED: "#8257e5",
    Kind.SAVE: "#3b82c4",
    Kind.CACHE: "#1f8a5f",
    Kind.TABLE: "#b06a1f",
    Kind.CALL: "#0e8390",
    Kind.STRING: "#8a7500",
    Kind.NUMBER: "#5a6b85",
    Kind.SPAN: "#5a6b85",
    Kind.MARKER: "#d13438",
    Kind.PROPOSAL: "#6e7781",
    Kind.COMMENT: "#6e7781",
    Kind.OPERATOR: "#8b949e",
    Kind.PUNCTUATION: "#8b949e",
}

#: Kinds drawn by weight or slant rather than by hue. `ANNOTATION` is a name in
#: prose sitting inside code and reads as itself; the other two are this
#: project's own words, and the slant is what says so where the hue is gone.
BOLD = frozenset({Kind.ANNOTATION, Kind.SPAN, Kind.MARKER})
ITALIC = frozenset({Kind.OURS, Kind.COMMENT})

#: ANSI for a terminal. Bright variants, because these are read on a dark
#: background as often as a light one and the dim half of the palette
#: disappears on one of them.
ANSI = {
    Kind.KEYWORD: "\x1b[95m",
    Kind.OURS: "\x1b[95;3m",
    Kind.INVENTED: "\x1b[35m",
    Kind.SAVE: "\x1b[94m",
    Kind.CACHE: "\x1b[92m",
    Kind.TABLE: "\x1b[33m",
    Kind.CALL: "\x1b[96m",
    Kind.STRING: "\x1b[33m",
    Kind.NUMBER: "\x1b[37m",
    Kind.SPAN: "\x1b[1;37m",
    Kind.ANNOTATION: "\x1b[1m",
    Kind.MARKER: "\x1b[91;1m",
    Kind.COMMENT: "\x1b[90;3m",
    Kind.OPERATOR: "\x1b[90m",
    Kind.PUNCTUATION: "\x1b[90m",
}

_RESET = "\x1b[0m"

#: Where a table read points, given the section it names. Returning ``None``
#: is how a caller says *this one has no destination* -- the eight sections no
#: repository is built from, and every surface that cannot link at all.
Destination = Callable[[str], str | None]


#: How far back an unmarked piece steps on a page that is marking something.
#: Applied per piece rather than to the block, so a marked run simply does not
#: carry it and inherits the reader's own ink -- which is what keeps this
#: working on a light page and a dark one from the same file.
MUTED = 0.55


def to_document(pieces: Iterable[Piece], muted: bool = False) -> str:
    """Pieces as HTML with the colour written in, for a `.md` page.

    Inline `style` and not a class, because a markdown file carries no
    stylesheet. Nothing is emitted for a piece drawn in nothing, so a plain
    run stays plain text rather than an empty span.

    Args:
        muted: Step the whole run back, for text a changelog is not marking.
            Every piece takes it, an unnamed one included: muting only the
            coloured pieces would leave the game's own `t` and `i` at full
            strength and invert the emphasis the page is trying to make.
    """
    out = []
    for piece in pieces:
        body = escape(piece.text)
        rules = []
        if piece.kind in INK:
            rules.append(f"color:{INK[piece.kind]}")
        if piece.kind in BOLD:
            rules.append("font-weight:600")
        if piece.kind in ITALIC:
            rules.append("font-style:italic")
        if muted and body.strip():
            rules.append(f"opacity:{MUTED}")
        out.append(f'<span style="{";".join(rules)}">{body}</span>' if rules else body)
    return "".join(out)


def to_app(pieces: Iterable[Piece], where: Destination | None = None) -> str:
    """Pieces as HTML with a class per kind, for the app.

    The app has a stylesheet, so the kinds are named rather than coloured here
    and the theme is the app's own. It is also the only surface that can link:
    a table read whose section ``where`` gives a destination for becomes an
    anchor, and one it does not is drawn like any other read.

    A link is never invented. ``where`` returning ``None`` -- for a section no
    repository is built from -- leaves the token unlinked, because a dead link
    is worse than no link.
    """
    out = []
    for piece in pieces:
        body = escape(piece.text)
        if piece.kind is Kind.PLAIN:
            out.append(body)
            continue
        target = (
            where(piece.text.split(".", 1)[1])
            if where is not None and piece.kind is Kind.TABLE and "." in piece.text
            else None
        )
        span = f'<span class="tok-{piece.kind.value}">{body}</span>'
        out.append(f'<a class="tok-link" href="{escape(target)}">{span}</a>' if target else span)
    return "".join(out)


def to_ansi(pieces: Iterable[Piece]) -> str:
    """Pieces as text with ANSI escapes, for a terminal that has colour."""
    return "".join(
        f"{ANSI[piece.kind]}{piece.text}{_RESET}" if piece.kind in ANSI else piece.text
        for piece in pieces
    )
