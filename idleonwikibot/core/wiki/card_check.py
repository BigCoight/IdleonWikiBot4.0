"""Read-only check: what a script can see wrong in the bot's cards.

Renders every article that draws a table through Module:GameTable (or the
pages named with --page) with action=parse, and reports, per card:

  quantity     a quantity written after its item ("Crimson String 1"); the
               style list wants it first ("1x Crimson String")
  placeholder  a leaked template, link or error: {{ }} [[ ]] |*}}, <BAD NUMBER>,
               1 in INF, class="error", scribunto-error
  empty        an empty line or field: an empty paragraph, two line breaks in a
               row, a chip with no value or only a dash
  wide         a table of three columns or fewer drawn at full width
  untitled     a table or board drawn with no title (no caption)
  nameless     an upgrade card whose name is a picture alone, while a field
               holds the row's name (set the picture column's role = 'image')
  unlabelled   a number card's cost or figure in a cell whose label the card
               look hides (running text, or the head or body slot): place the
               column in a labelled slot (card = 'chips', 'fields' or 'foot')

Cards are W19's forms (Template:GameTable/styles.css): upgrade cards
(.gt-item), number cards (rows of .gt-ncards), board cards (.gt-card) and a
plain table's rows (.gt-table). Articles that only draw an item page's
tables (Module:CardTable, Module:ItemUsedIn on 2,000+ items) are sampled.

    wiki-check cards [--page TITLE ...] [--sample N] [--out FILE]

Exit status 1 when anything is reported.
"""

from __future__ import annotations

import collections
import html
import json
import re
from pathlib import Path

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.overrides.constants import bot_parameter

REQUIRE = re.compile(r"require\(\s*['\"]Module:GameTable['\"]\s*\)")
QUANTITY = re.compile(
    # an item's link, then its quantity: "Crimson String 1", "Strung Jewels x5",
    # "Egg x 2 K", "Dead DNA: 4.64 K", "Cosmic Balls 15x"
    # A field's label then its value (a chip, a number card's line) is not one.
    r"</a>(?:</span>)*:?(?:\s|&nbsp;|&#160;)*[x×]?(?:\s|&nbsp;|&#160;)*"
    r"(?:<span(?![^>]*gt-(?:cell-)?value)[^>]*>)?\s*\d[\d.,]*"
    r"(?:\s?(?:K|M|B|T|Q|QQ))?\s*(?:</span>)?\s*x?\s*"
    r"(?:<br\s*/?>|</p>|</div>|</td>|</span>|,|<span typeof|<a\b|$)"
)
PLACEHOLDER = re.compile(r"\{\{|\}\}|\[\[|\]\]|\|\*\}\}|<BAD NUMBER>|&lt;BAD NUMBER&gt;|1 in INF")
ERROR = re.compile(r'class="[^"]*(?:\berror\b|scribunto-error)')
EMPTY = re.compile(r"<p>\s*(?:<br\s*/?>\s*)?</p>|(?:<br\s*/?>\s*){2,}")
CHIP = re.compile(r'<span class="gt-value">(.*?)</span></span>', re.S)
TAG = re.compile(r"<[^>]+>")
CELL = re.compile(r'<td\b[^>]*class="([^"]*)"[^>]*>(.*?)</td>', re.S)
# The cells whose label the card look hides (Template:GameTable/styles.css):
# running text in a table placed by the look, the head and body in one placed
# by slot. A labelled slot shows it, whatever the cell's role.
HIDDEN = re.compile(r"\bgt-(?:long|slot-head|slot-body)\b")
LABELLED = re.compile(r"\bgt-slot-(?:chips|fields|foot)\b")
LABEL = re.compile(r'class="gt-cell-label">(.*?)</span>', re.S)
#: The most a currency's name runs to before its cost: longer is running text.
SHORT = bot_parameter(30, why="a bound of the bot's own check, not a value of the game")
FIGURE = re.compile(r"^[\d.,]+(?:\s?(?:K|M|B|T|Q|QQ))?x?$")


def text(fragment: str) -> str:
    return html.unescape(TAG.sub("", fragment)).strip()


def elements(page: str, tag: str, cls: str) -> list[str]:
    """Each element `<tag class="... cls ...">` with its content, nesting counted."""
    found = []
    opener = re.compile(rf'<{tag}\b[^>]*class="(?:[^"]*\s)?{re.escape(cls)}(?:\s[^"]*)?"[^>]*>')
    any_tag = re.compile(rf"<(/?){tag}\b[^>]*>")
    for start in opener.finditer(page):
        depth = 0
        for one in any_tag.finditer(page, start.start()):
            depth += -1 if one.group(1) else 1
            if depth == 0:
                found.append(page[start.start():one.end()])
                break
    return found


def name_of(card: str) -> str:
    head = re.search(r'class="gt-name">(.*?)</span>\s*</div>', card, re.S)
    return (text(head.group(1)) if head else text(card))[:40]


def check_card(card: str) -> list[tuple[str, str]]:
    found = []
    body = re.sub(r"<style\b.*?</style>", "", card, flags=re.S)
    # Only a link with a name counts: a picture alone (a coin) then its amount
    # is how the game writes a price.
    hit = next((one for one in QUANTITY.finditer(body)
                if text(body[body.rfind("<a ", 0, one.start()):one.start()])), None)
    if hit:
        line = re.split(r"<br\s*/?>|<p>|<td\b[^>]*>", body[:hit.start()])[-1] + hit.group(0)
        found.append(("quantity", text(line)[-60:]))
    visible = text(body)
    if PLACEHOLDER.search(visible) or ERROR.search(body):
        hit = PLACEHOLDER.search(visible)
        found.append(("placeholder", visible[max(0, hit.start() - 30):hit.end() + 30] if hit else "error"))
    if EMPTY.search(body):
        found.append(("empty", "empty line"))
    head = re.search(r'class="gt-name">(.*?)</span>\s*</div>', body, re.S)
    if head and not text(head.group(1)) and re.search(r'class="gt-label">[^<]*Name', body):
        found.append(("nameless", "the name is a chip; the card's name is a picture"))
    for value in CHIP.findall(body):
        # A chip may hold a picture alone (a currency's icon) or a calculator's
        # level box (W25's .gtc-field, an input with no text); both are values.
        if text(value) in ("", "—", "-") and "<img" not in value and "gtc-field" not in value:
            found.append(("empty", "chip without a value"))
    return found


def unlabelled(row: str) -> list[tuple[str, str]]:
    """Each cost or figure in a number card's row drawn without its label."""
    found: list[tuple[str, str]] = []
    for one in CELL.finditer(row):
        classes, cell = str(one.group(1)), str(one.group(2))
        if not HIDDEN.search(classes) or LABELLED.search(classes) or "gt-cell-label" not in cell:
            continue
        label = LABEL.search(cell)
        named = text(str(label.group(1))) if label is not None else ""
        if label is None or not named:
            continue
        value = cell[label.end():]
        # A cost is the cell's value when nothing longer than its currency's
        # name stands before its calculator; running text that carries one
        # keeps its text's look.
        cost = value.find("gt-calc-cost")
        if (cost >= 0 and len(text(value[:value.rfind("<", 0, cost)])) <= SHORT) or FIGURE.match(text(value)):
            found.append(("unlabelled", named))
    return found


def cards(page: str) -> list[tuple[str, str]]:
    """(form, card html) for every card the page's bot tables draw."""
    out = [("upgrade", one) for one in elements(page, "div", "gt-item")]
    out += [("board", one) for one in elements(page, "div", "gt-card")]
    for table in elements(page, "table", "gt-table"):
        form = "numbers" if "gt-ncards" in table[:300] else "table"
        rows = re.findall(r"<tr\b(?![^>]*gt-headrow)[^>]*>.*?</tr>", table, re.S)
        out += [(form, row) for row in rows if "<td" in row]
    return out


def untitled(page: str) -> list[str]:
    """Each bot table or board drawn without a title; a table inside a card is not one."""
    found = []
    inner = " ".join(elements(page, "div", "gt-item"))
    for block in elements(page, "div", "gt-up"):
        if 'class="gt-caption"' not in block[:600]:
            found.append("cards: " + text(block)[:40])
    for table in elements(page, "table", "gt-table"):
        if table in inner:
            continue
        if not re.search(r"<caption[^>]*>.*?\S.*?</caption>", table[:2000], re.S):
            found.append("table: " + text(table)[:40])
    for at in re.finditer(r'<div class="gt-cards(?: gt-cards-compact)?" id="([^"]*)"', page):
        if 'class="gt-caption"' not in page[max(0, at.start() - 400):at.start()]:
            found.append("board: " + at.group(1))
    return found


def wide_tables(page: str) -> list[str]:
    found = []
    for table in elements(page, "table", "gt-table"):
        opening = table[:table.find(">") + 1]
        head = re.search(r"<tr\b[^>]*>(.*?)</tr>", table, re.S)
        columns = len(re.findall(r"<th\b", head.group(1))) if head else 0
        if re.search(r"width:\s*100%", opening) and 0 < columns <= 3:
            caption = re.search(r"<caption[^>]*>(.*?)</caption>", table, re.S)
            found.append(text(caption.group(1))[:40] if caption else f"{columns} columns")
    return found


def pages_drawing(w: Wiki, sample: int) -> list[str]:
    modules: list[str] = []
    more: dict[str, str] = {}
    while True:
        got = w._call({"action": "query", "list": "allpages", "apnamespace": "828", "aplimit": "500", **more})
        modules += [p["title"] for p in got["query"]["allpages"] if not p["title"].endswith((".json", "/sandbox"))]
        if "continue" not in got:
            break
        more = got["continue"]
    texts: dict[str, str | None] = {}
    for at in range(0, len(modules), 50):
        texts.update(w.read_many(modules[at:at + 50]))
    users = sorted(m for m, t in texts.items() if t and REQUIRE.search(t) and m != "Module:GameTable/review")
    pages: set[str] = set()
    for module in users:
        embedding = sorted(p for p in w.embedded_in(module, namespace="0") if not p.startswith("Changelog"))
        pages |= set(embedding if len(embedding) <= 100 else embedding[:sample])
    return sorted(pages)


def run(w: Wiki, pages_asked: list[str] | None, sample: int, out: str | None) -> int:
    """Check the pages (all that draw a GameTable table when none is named); exit status."""
    pages = pages_asked or pages_drawing(w, sample)
    print(len(pages), "pages", flush=True)
    found: dict[str, list[tuple[str, ...]]] = collections.defaultdict(list)
    counted: collections.Counter[str] = collections.Counter()
    for title in pages:
        try:
            page = w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"})["parse"]["text"]["*"]
        except Exception as error:  # noqa: BLE001
            found["placeholder"].append((title, "", f"parse failed: {str(error)[:80]}"))
            continue
        for form, card in cards(page):
            counted[form] += 1
            for kind, detail in check_card(card) + (unlabelled(card) if form == "numbers" else []):
                found[kind].append((title, f"{form}: {name_of(card)}", detail))
        for caption in wide_tables(page):
            found["wide"].append((title, "table", caption))
        for what in untitled(page):
            found["untitled"].append((title, "title", what))
    print("cards:", dict(counted))
    for kind in ("quantity", "placeholder", "empty", "wide", "nameless", "unlabelled", "untitled"):
        hits = found.get(kind, [])
        print(f"\n{kind}: {len(hits)}")
        by_page = collections.Counter(page for page, _, _ in hits)
        for page, count in by_page.most_common():
            first = next(h for h in hits if h[0] == page)
            print(f"  {page}  x{count}  {first[1]}  | {first[2]}")
    if out:
        Path(out).write_text(json.dumps(found, indent=1, ensure_ascii=False), encoding="utf-8")
    return 1 if any(found.values()) else 0
