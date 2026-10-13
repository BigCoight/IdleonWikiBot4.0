"""The notes check's drawn test: each note against the cell the module draws from the game alone.

Every article reading a ``Data:`` notes page is drawn twice through ``action=parse``: as it
stands, and with the notes page emptied (TemplateSandbox: ``templatesandboxtitle`` with empty
text). The blocks that differ are what the notes put on the page against what the game gives.

A ``TableNote`` value fails where it

- **repeats** the cell it replaces: the same words (ratio 0.9 or more) and nothing of the wiki's
  added (no link, template or markup), or
- **differs** from it in its numbers: the note and the game's cell each give numbers and share
  none, a contradiction until it is read by hand. A number inside a label (``S5``, ``W3``) is not
  a number, and a game cell that is a placeholder (``Rank 7``, ``Totem 1``, ``ChestA``) is a
  name the wiki may replace.

Read-only; about fifteen minutes over the wiki's 490 or so reading articles.
"""

from __future__ import annotations

import concurrent.futures
import difflib
import html
import re
import time
from typing import Any

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.notes import note_calls

#: Where a block of a rendered page starts: each cell, card part and line.
BLOCK = re.compile(r"<(?:/?(?:td|th|tr|div|li|p|br|table|caption|h\d|dd|dt)\b)[^>]*>", re.I)
#: Markup that makes a value the wiki's: a link, a template, HTML.
MARKUP = re.compile(r"\[\[|\{\{|<\w|'''|''")
#: Fields that place or style a row rather than say anything.
SKIPPED = {"note", "row", "raw", "hide", "img", "image", "picture", "file", "link", "anchor", "x", "y"}


def drawn_lines(page_html: str) -> list[str]:
    """A rendered page as its visible text, one line per block."""
    text = re.sub(r"<style.*?</style>|<script.*?</script>|<!--.*?-->", "", page_html, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", "", BLOCK.sub("\n", text)))
    return [one for one in (re.sub(r"\s+", " ", raw).strip() for raw in text.split("\n")) if one]


def drawn_cells(wiki: Wiki, notes_page: str, article: str) -> list[tuple[str, str]]:
    """Each replaced block of ``article``: what the notes show, and what the module draws with
    ``notes_page`` emptied."""

    def parse(extra: dict[str, str]) -> list[str]:
        for attempt in range(4):
            try:
                got = wiki._call({"action": "parse", "page": article, "prop": "text", "disablelimitreport": "1",
                                  **extra}, post=bool(extra))
                return drawn_lines(str(got["parse"]["text"]["*"]))
            except Exception:  # noqa: BLE001 -- the edge answers 520 under load; tried again
                if attempt == 3:
                    raise
                time.sleep(5 * (attempt + 1))
        raise AssertionError

    shown = parse({})
    game = parse({"templatesandboxtitle": notes_page, "templatesandboxtext": "",
                  "templatesandboxcontentmodel": "wikitext"})
    return [(" ".join(shown[a1:a2]), " ".join(game[b1:b2]))
            for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, shown, game, autojunk=False).get_opcodes()
            if tag == "replace"]


def words(text: str) -> str:
    """A value as plain words, its markup taken out, for comparing with a drawn cell."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\{\{\s*(?:Numdisplay|Chancedisplay)\s*\|([^|}]*)[^}]*\}\}", r"\1", text, flags=re.I)
    text = re.sub(r"\[\[(?:File|Image):[^\]]*\]\]", " ", text, flags=re.I)
    text = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    for _ in range(3):
        text = re.sub(r"\{\{[^{}|]*\|?([^{}]*)\}\}",
                      lambda m: " ".join(one for one in m.group(1).split("|") if "=" not in one), text)
    text = re.sub(r"<[^>]+>", " ", text).replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    return re.sub(r"[^a-z0-9%.]+", " ", text.lower()).strip()


#: A game cell that is a placeholder rather than a name: a word and a number, or an internal key.
PLACEHOLDER = re.compile(r"^(?:[A-Za-z]+ ?\d+|[A-Z][a-z]+[A-Z]\w*|[a-z]+[A-Z]\w*)$")


def numbers(text: str) -> set[str]:
    """The numbers standing alone in ``text``: not part of a label such as ``S5``."""
    return set(re.findall(r"(?<![a-z0-9.])\d+(?:\.\d+)?(?![a-z0-9])", text))


def drawn_flags(wiki: Wiki, texts: dict[str, str], workers: int = 2) -> list[dict[str, Any]]:
    """Every TableNote value that repeats, or differs in its numbers from, the cell it replaces."""
    jobs = [(page, article) for page, text in texts.items() if page.startswith("Data:") and note_calls(text)[0]
            for article in wiki.embedded_in(page) if ":" not in article]
    cells: dict[str, list[tuple[str, str]]] = {}
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        futures = {pool.submit(drawn_cells, Wiki(DEFAULT_API), page, article): page for page, article in jobs}
        for done in concurrent.futures.as_completed(futures):
            cells.setdefault(futures[done], []).extend(done.result())
    flagged: list[dict[str, Any]] = []
    for page, found in cells.items():
        changed = [(words(shown), game) for shown, game in found]
        for call in note_calls(texts[page])[0]:
            if len(call.args) < 2:
                continue
            for field, value in call.named.items():
                said = words(value)
                if not said or field in SKIPPED or field.endswith("_tip"):
                    continue
                where = [game for shown, game in changed if said in shown]
                if not where:
                    continue
                game = max(where, key=lambda one: difflib.SequenceMatcher(None, said, words(one)).ratio())
                ratio = difflib.SequenceMatcher(None, said, words(game)).ratio()
                one = {"page": page, "template": call.args[0], "row": call.args[1], "field": field,
                       "value": value, "line": call.line, "game": game[:200]}
                if ratio >= 0.9 and not MARKUP.search(value):
                    flagged.append(one | {"test": "drawn", "why": "it repeats the cell the game draws"})
                elif (numbers(said) and numbers(words(game)) and not numbers(said) & numbers(words(game))
                      and not PLACEHOLDER.match(game.strip())):
                    flagged.append(one | {"test": "drawn", "why": "its numbers differ from the cell the game draws"})
    return flagged
