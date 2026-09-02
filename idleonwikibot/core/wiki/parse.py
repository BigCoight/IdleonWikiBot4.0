"""Reading a wiki page back into the template calls it is written as.

``template.py`` writes these calls and this reads them, and the two are a pair:
what one puts on a page the other has to take off it unchanged, or the round
trip reports an edit nobody made.

**A ``|`` inside ``[[a|b]]`` or ``{{x|y}}`` does not separate parameters.**
Splitting on the character alone cuts ``[[Worlds#D3|Bandit Bob's Hideout]]`` in
half and turns one paragraph into two parameters, one of which is not a
parameter.

**A block parameter's line ends in a newline, and that newline is punctuation
rather than value.** ``|notes=`` followed by the closing braces holds nothing at
all; ``|notes=`` followed by a space holds a single space, which is this
project's way of saying *nobody has written one*. Exactly one trailing newline
is removed and no other whitespace is touched: stripping the value would turn
the second into the first and quietly claim every unwritten note had been
checked. For the same reason nothing here calls ``str.strip`` with an argument,
which takes a set of characters and eats as many of them as it finds.

**A template's name matches the way MediaWiki matches it** -- the first letter
either case, the rest exactly. ``{{npc}}`` and ``{{Npc}}`` are one template on
the wiki and are one here; ``{{npcs}}`` is a different one and does not match.

**Braces are counted and square brackets are not.** Only braces open a call, and
a page carrying one unpaired ``]]`` in a sentence is ordinary; a page carrying
an unclosed ``{{`` is somebody's half-finished edit, and it is raised rather
than guessed past, because taking the rest of the article as the call's body
puts the whole article in a parameter.
"""

from __future__ import annotations

#: The bracket pairs a ``|`` can hide inside. Both are two characters and both
#: nest, so one depth counter serves for the pair.
OPENERS = ("{{", "[[")
CLOSERS = ("}}", "]]")


class Unbalanced(ValueError):
    """A page holding a template call whose braces never close."""


def calls(text: str, name: str) -> list[str]:
    """Every ``{{name ...}}`` body in the page, in page order.

    Nested calls are reached too, so a ``{{Quest}}`` written inside another
    call is found where it sits.

    Args:
        text: The page's wikitext.
        name: The template's name, without braces.

    Returns:
        One entry per call: everything between the opening and closing braces,
        the template's own name included, which is what :func:`parameters` and
        :func:`split` expect.

    Raises:
        Unbalanced: If a call opens and never closes.
    """
    found: list[str] = []
    open_at: list[int] = []
    at = 0
    while at < len(text):
        pair = text[at : at + 2]
        if pair == "{{":
            open_at.append(at)
            at += 2
            continue
        if pair == "}}":
            if not open_at:
                at += 2
                continue
            body = text[open_at.pop() + 2 : at]
            if _named(body, name):
                found.append(body)
            at += 2
            continue
        at += 1
    if open_at:
        raise Unbalanced(f"unclosed template call at character {open_at[0]}")
    return found


def _named(body: str, name: str) -> bool:
    """Whether a call's body belongs to the template ``name``."""
    written = body.split("|", 1)[0].strip()
    if not written or not name:
        return False
    return written[:1].lower() + written[1:] == name[:1].lower() + name[1:]


def split(body: str) -> list[str]:
    """A call's body cut at every ``|`` that is not inside brackets.

    The first entry is the template's own name; the rest are its parameters,
    each still holding its ``name=value`` as written.
    """
    parts: list[str] = []
    current: list[str] = []
    depth, at = 0, 0
    while at < len(body):
        pair = body[at : at + 2]
        if pair in OPENERS:
            depth += 1
            current.append(pair)
            at += 2
            continue
        if pair in CLOSERS:
            depth = max(0, depth - 1)
            current.append(pair)
            at += 2
            continue
        if body[at] == "|" and depth == 0:
            parts.append("".join(current))
            current = []
        else:
            current.append(body[at])
        at += 1
    parts.append("".join(current))
    return parts


def parameters(body: str) -> dict[str, str]:
    """A call's named parameters, by name, with the values as written.

    Positional parameters are not returned: nothing this reads carries one that
    is not also named, and a positional value has no key to file it under.

    Returns:
        The value exactly as the page holds it, less one trailing newline. A
        parameter written twice keeps the last, which is what MediaWiki renders.
    """
    found: dict[str, str] = {}
    for part in split(body)[1:]:
        key, separator, value = part.partition("=")
        if separator:
            found[key.strip()] = value.removesuffix("\n")
    return found


def without_template_names(text: str) -> str:
    """The same text with every template's name removed from its call.

    ``{{ItemDisplay|Chizoar's Cavern Key}}`` and
    ``{{CraftReq|Chizoar's Cavern Key}}`` both become
    ``{{|Chizoar's Cavern Key}}``, so a paragraph that differs because the wiki
    renamed a template can be told apart from one that differs because somebody
    rewrote the sentence. The result is for comparing and is never written to a
    page.
    """
    out: list[str] = []
    at = 0
    while at < len(text):
        if text[at : at + 2] != "{{":
            out.append(text[at])
            at += 1
            continue
        out.append("{{")
        at = _name_end(text, at + 2)
    return "".join(out)


def _name_end(text: str, at: int) -> int:
    """Where a call's name stops: at its first ``|``, newline or closing brace."""
    while at < len(text) and text[at] not in "|\n" and text[at : at + 2] != "}}":
        at += 1
    return at
