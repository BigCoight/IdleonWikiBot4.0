"""The notation a wiki page is written in.

MediaWiki pages are template calls -- ``{{npc|world=Blunder Hills}}`` -- and the
templates on the wiki decide which parameters are legal. **A parameter a template
does not know is dropped silently when the page renders**, so an invented one
reads exactly like a working one; every parameter written here has to be one the
reference pages already use.

Two shapes cover every page this project writes. A *block* call puts one
parameter per line and is what an infobox is; an *inline* call puts positional
values on one line and is what a table row is. Both are built here rather than by
concatenating strings at each call site, so the one rule that is easy to get
wrong -- when a parameter is left out entirely -- is written once.

**A falsy value means the parameter is not written at all.** That is not tidiness:
on the wiki an empty parameter and an absent one render differently, and the
templates were built against pages where the absent ones were absent.
"""

from __future__ import annotations

from collections.abc import Container, Iterable

#: A value the game writes for "nothing here" in a column that holds a number as
#: text. It is not zero and not empty, so it survives the falsy test and would
#: otherwise reach the page as the literal ``00``.
BLANK = "00"

#: One parameter: its name, and what it is set to. The value is rendered with
#: `str`, so a caller passing a model has already decided how it reads.
Parameter = tuple[str, object]


def _keep(value: object) -> bool:
    return bool(value) and value != BLANK


def parameters(
    rows: Iterable[Parameter],
    *,
    separator: str = "=",
    always: Container[str] = (),
) -> str:
    """Render parameters one per line, leaving out the ones with no value.

    Args:
        rows: Name and value pairs, in the order the page shows them.
        separator: What sits between name and value. The wiki's own pages use
            ``" = "`` for a few parameters and ``"="`` for the rest, and the
            difference is preserved rather than normalised, so that a page this
            project writes and a page a person edited compare cleanly.
        always: Parameters written even when they have no value. A template that
            lays a row out around a parameter shifts what follows when it is
            absent, which is a different thing from an infobox leaving a field
            off, and the two are told apart here rather than at each call site.
    """
    return "".join(
        f"|{name}{separator}{value}\n"
        for name, value in rows
        if _keep(value) or name in always
    )


def block(
    name: str,
    rows: Iterable[Parameter],
    *,
    lead: Parameter | None = None,
    always: Container[str] = (),
) -> str:
    """One template call written over several lines, as an infobox is.

    Args:
        name: The template's name, without braces.
        rows: Its parameters, one per line, in page order.
        lead: A parameter that sits on the opening line rather than its own, the
            way ``{{Quest|name=...`` does. Written even when its value is empty,
            because it is what identifies the call.
        always: Parameters written even when empty, as for :func:`parameters`.

    Returns:
        The call, ending in a newline after the closing braces.
    """
    head = "{{" + name
    if lead is not None:
        head += f"|{lead[0]}={lead[1]}\n"
    else:
        head += "\n"
    return head + parameters(rows, always=always) + "}}\n"


def inline(name: str, *values: object) -> str:
    """One template call on a single line with positional values, as a row is."""
    body = "|".join(str(value) for value in values)
    return "{{" + name + (f"|{body}" if body else "") + "}}"


def table(head: str, rows: Iterable[str]) -> str:
    """A wiki table: an opening template, its rows, and the closing ``|}``.

    The closing marker is wiki syntax rather than a template, which is why it is
    written here and not by the caller: a page that loses it swallows everything
    after it into the table.
    """
    return head + "".join(rows) + "|}\n"
