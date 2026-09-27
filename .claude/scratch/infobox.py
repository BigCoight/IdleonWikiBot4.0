"""Reading a rendered PortableInfobox into label/value pairs.

The box nests: a row inside a horizontal group sits deeper than one at the top
level, so matching a row by its closing tags misses the nested ones. This walks
the tags instead, which does not care how deep a row is.
"""

from __future__ import annotations

import html as H
import re
from html.parser import HTMLParser


class Box(HTMLParser):
    """Every label, value and header of the first infobox on a page, in order."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[tuple[str, str]] = []
        self.title = ""
        self._depth = 0
        self._inside = False
        self._what: str | None = None
        self._text: list[str] = []
        self._label = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = dict(attrs).get("class") or ""
        if tag == "aside" and "portable-infobox" in classes:
            self._inside, self._depth = True, 0
        if not self._inside:
            return
        self._depth += 1
        for mark, what in (("pi-data-label", "label"), ("pi-data-value", "value"),
                           ("pi-title", "title"), ("pi-header", "header")):
            if mark in classes and self._what is None:
                self._what, self._text, self._close = what, [], self._depth
                return

    def handle_endtag(self, tag: str) -> None:
        if not self._inside:
            return
        if self._what is not None and self._depth == self._close:
            said = re.sub(r"\s+", " ", "".join(self._text)).strip()
            if self._what == "title":
                self.title = said
            elif self._what == "label":
                self._label = said
            elif self._what == "header":
                self._label = ""
            else:
                self.rows.append((self._label, said))
                self._label = ""
            self._what = None
        self._depth -= 1
        if tag == "aside" and self._depth <= 0:
            self._inside = False

    def handle_data(self, data: str) -> None:
        if self._what is not None:
            self._text.append(data)


def read(page: str) -> tuple[str, dict[str, str]]:
    """The box's title, and its rows keyed by label.

    A row with no label of its own -- the card stars are a row per star, the
    label being the star's picture -- is keyed by its position instead, so two
    boxes can still be compared row for row.
    """
    box = Box()
    box.feed(page)
    out: dict[str, str] = {}
    blank = 0
    for label, value in box.rows:
        if not label:
            blank += 1
            label = f"(unlabelled {blank})"
        while label in out:
            label += " "
        out[label] = H.unescape(value)
    return box.title, out
