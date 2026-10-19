"""Check the Help:Bot Data pages against the live wiki. Writes nothing.

Reads the local copies in wiki/ and, through api.php:

* compares every documented parameter with the live template's source, both ways;
* checks that every linked page and every named template exists;
* checks that no example calls a store or note template outside <pre>/<nowiki>;
* renders each page with action=parse and scans it for errors.

    wiki-check help
"""

from __future__ import annotations

import re
from pathlib import Path

from idleonwikibot.core.wiki.client import Wiki

FOLDER = Path(__file__).resolve().parents[3] / "wiki"
PAGES = {
    "Help:Bot Data": "Help_Bot_Data.wiki",
    "Help:Bot Data/Notes": "Help_Bot_Data_Notes.wiki",
    "Help:Bot Data/Sources": "Help_Bot_Data_Sources.wiki",
    "Help:Bot Data/Tables": "Help_Bot_Data_Tables.wiki",
}
#: A parameter the live template reads that the pages leave undocumented on
#: purpose: an alias of one that is documented.
ALIASES = {
    "name": "1", "color": "colour", "number": "1",
    "2": "the unnamed form of collapsed, described in prose",
}
CODES = re.compile(r"^\s*((?:<code>[^<]+</code>(?:,\s*)?)+)")

def names(cell: str) -> list[str]:
    """Parameter names a cell opens with: ``<code>a</code>, <code>b</code>``."""
    found = CODES.match(cell)
    return re.findall(r"<code>([^<]+)</code>", found.group(1)) if found else []


def documented(text: str, page: str) -> dict[str, set[str]]:
    """Template -> parameters documented for it, from headings and index rows."""
    out: dict[str, set[str]] = {}
    for block in re.split(r"\n(?===+ )", text):
        head = re.match(r"=+ (?:\{\{tl\|(\w+)\}\}|(Parameters)) =+", block)
        if not head:
            continue
        template = head.group(1) or "ItemWrittenSourceStore"
        rows = re.split(r"\n\|-\n", block.split("{|", 1)[1]) if "{|" in block else []
        for row in rows[1:]:
            cells = re.split(r"\n\| |\s\|\|\s", "\n" + row.strip("\n|}"))
            first = next((c for c in cells if c.strip()), "")
            out.setdefault(template, set()).update(names(first))
    for row in re.split(r"\n\|-\n", text):
        cells = re.split(r"\n\| |\s\|\|\s", "\n" + row)
        cells = [c for c in cells if c.strip()]
        tpl = re.match(r"\s*\{\{tl\|(\w+)\}\}\s*$", cells[0]) if cells else None
        if not tpl or len(cells) < 3:
            continue
        for cell in cells[1:]:
            for part in cell.split("<br>"):
                out.setdefault(tpl.group(1), set()).update(names(part))
    return out


class Check:
    """The checks against one wiki, and the problems they found."""

    def __init__(self, wiki: Wiki) -> None:
        self.wiki = wiki
        self.problems: list[str] = []

    def fail(self, message: str) -> None:
        self.problems.append(message)
        print("FAIL", message)

    def live_names(self, template: str) -> tuple[set[str], set[str]]:
        """(every name the source mentions, names the includeonly part reads)."""
        source = self.wiki.read(f"Template:{template}") or ""
        whole = {n.strip() for n in re.findall(r"\{\{\{([^|}{]+)", source)}
        inc = source.split("<includeonly>", 1)[1] if "<includeonly>" in source else source
        read = {n.strip() for n in re.findall(r"\{\{\{([^|}{]+)", inc)}
        doc = source.split("<noinclude>", 1)[1] if "<noinclude>" in source else ""
        for row in re.split(r"\n\|-\n", doc):
            cells = re.split(r"\n\| |\s\|\|\s", "\n" + row)
            cells = [c for c in cells if c.strip()]
            if cells:
                whole.update(names(cells[0]))
        return whole, read


    def check_parameters(self, texts: dict[str, str]) -> None:
        merged: dict[str, set[str]] = {}
        for page, text in texts.items():
            for template, params in documented(text, page).items():
                merged.setdefault(template, set()).update(params)
        print(f"{len(merged)} templates documented")
        for template, params in sorted(merged.items()):
            whole, read = self.live_names(template)
            for missing in sorted(params - whole):
                self.fail(f"{template}: documents <code>{missing}</code>, live source has no such parameter")
            for extra in sorted(read - params - set(ALIASES)):
                self.fail(f"{template}: live source reads {extra!r}, the pages do not document it")


    def check_links(self, texts: dict[str, str]) -> None:
        titles: set[str] = set()
        for text in texts.values():
            clean = re.sub(r"<(pre|nowiki)>.*?</\1>", "", text, flags=re.S)
            for target in re.findall(r"\[\[:?([^\]|#]+)", clean):
                titles.add(target.strip())
            titles.update(f"Template:{t}" for t in re.findall(r"\{\{tl\|(\w+)\}\}", clean))
        titles = {t for t in titles if not t.startswith(("Special:", "File:"))}
        titles -= set(PAGES)
        missing: list[str] = []
        ordered = sorted(titles)
        for at in range(0, len(ordered), 40):
            got = self.wiki._call({"action": "query", "titles": "|".join(ordered[at : at + 40])})
            for page in got["query"]["pages"].values():
                if "missing" in page:
                    missing.append(page["title"])
        for title in missing:
            self.fail(f"linked page does not exist: {title}")
        print(f"{len(titles)} linked titles, {len(missing)} missing")


    def check_anchors(self, texts: dict[str, str]) -> None:
        heads = {
            page: {m.strip() for m in re.findall(r"^=+ (.+?) =+\s*$", text, flags=re.M)}
            for page, text in texts.items()
        }
        for page, text in texts.items():
            for target, anchor in re.findall(r"\[\[(Help:Bot Data[^\]|#]*)#([^\]|]+)", text):
                if anchor.strip() not in heads.get(target.strip(), set()):
                    self.fail(f"{page}: no heading {anchor!r} on {target}")
            for anchor in re.findall(r"\[\[#([^\]|]+)", text):
                if anchor.strip() not in heads[page]:
                    self.fail(f"{page}: no heading {anchor!r} on the page itself")


    def check_no_stores(self, texts: dict[str, str]) -> None:
        for page, text in texts.items():
            clean = re.sub(r"<(pre|nowiki)>.*?</\1>|<!--.*?-->", "", text, flags=re.S)
            for call in re.findall(r"\{\{\s*(\w+(?:Note|Store))\s*[|}]", clean):
                self.fail(f"{page}: calls {call} outside a code block, which would store a row")


    def check_render(self, texts: dict[str, str]) -> None:
        for page, text in texts.items():
            got = self.wiki._call(
                {"action": "parse", "text": text, "title": page, "prop": "text|categories",
                 "contentmodel": "wikitext", "disablelimitreport": "1"},
                post=True,
            )
            html = got["parse"]["text"]["*"]
            cats = [c["*"] for c in got["parse"]["categories"]]
            bad = [w for w in ('class="error"', "scribunto-error", "BAD NUMBER", "1 in INF")
                   if w in html]
            # Braces left in the text, outside the code the pages show on purpose.
            plain = re.sub(r"<(pre|code)[ >].*?</(pre|code)>", "", html, flags=re.S)
            # A heading such as `{{ItemTable}}` puts its name in the contents list
            # and in attributes; strip the tags, then those names.
            plain = re.sub(r"\{\{\w+\}\}", "", re.sub(r"<[^>]+>", "", plain))
            bad += [w for w in ("{{", "}}", "|*}}") if w in plain]
            print(f"{page}: {len(html):,} bytes rendered, categories {cats}, errors {bad}")
            if bad or cats:
                self.fail(f"{page}: render problems {bad} {cats}")


def run(wiki: Wiki) -> int:
    """Check the local help pages against the live wiki; exit status."""
    texts = {t: (FOLDER / f).read_text(encoding="utf-8") for t, f in PAGES.items()}
    check = Check(wiki)
    check.check_parameters(texts)
    check.check_links(texts)
    check.check_anchors(texts)
    check.check_no_stores(texts)
    check.check_render(texts)
    print("PASS" if not check.problems else f"{len(check.problems)} problem(s)")
    return 1 if check.problems else 0
