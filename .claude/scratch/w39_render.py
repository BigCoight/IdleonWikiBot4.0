"""Trap Data drawn by the draft Module:Trapping, rendered against the live wiki. Read-only.

    python .claude/scratch/w39_render.py [--html DIR]

Each trap page and the Trapping article is parsed with the draft standing in for
Module:Trapping (TemplateSandbox), the hand table replaced by {{ItemSections}}.
Reports each render's rows and its scan; --html writes each render to DIR.
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_Trapping.lua").read_text(encoding="utf-8")
HAND = re.compile(r'\{\| class="wikitable mw-collapsible sortable" id="Trap Efficiency"\n\|\+Trap Data\n.*?\n\|\}\n?', re.S)
HAND_PAGES = ["Cardboard Traps", "Silkskin Traps", "Wooden Traps", "Natural Traps", "Steel Traps",
              "Meaty Traps", "Forbidden Traps", "Containment of the Zrgyios", "Prehistoric Traps"]
OTHERS = ["Royal Traps", "Egalitarian Traps", "Trapping"]


def converted(title: str, live: str) -> str:
    if title not in HAND_PAGES:
        return live
    assert len(HAND.findall(live)) == 1, title
    return HAND.sub("{{ItemSections}}\n", live, count=1)


def scan(html: str) -> dict[str, int]:
    return {"error": html.count('class="error"'), "scribunto": html.count("scribunto-error"),
            "bad number": html.count("BAD NUMBER"), "1 in INF": html.count("1 in INF"),
            "{{": html.count("{{"), "}}": html.count("}}"), "UNIQ": html.count("UNIQ")}


def render(title: str, text: str) -> str:
    got = w._call({"action": "parse", "format": "json", "title": title, "text": text,
                   "contentmodel": "wikitext", "prop": "text", "disablelimitreport": "1",
                   "templatesandboxtitle": "Module:Trapping", "templatesandboxtext": LUA,
                   "templatesandboxcontentmodel": "Scribunto"}, post=True)
    return str(got["parse"]["text"]["*"])


def live(title: str) -> str:
    """A page's wikitext; empty for a page that does not exist."""
    return w.read(title) or ""


def log_in() -> None:
    """Log in as the bot, from the maintainer's credentials file."""
    name, password = upload.credentials(None, None)
    assert name and password, "no credentials"
    w.log_in(name, password)


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[sys.argv.index("--html") + 1]) if "--html" in sys.argv else None
    for title in HAND_PAGES + OTHERS:
        html = render(title, converted(title, live(title)))
        tables = re.findall(r'<table class="wikitable sortable gt-table.*?</table>', html, re.S)
        rows = sum(t.count("<tr") - 1 for t in tables)
        print(f"{title}: tables {len(tables)}, tier rows {rows}, {scan(html)}")
        if out:
            out.mkdir(parents=True, exist_ok=True)
            (out / (title.replace(' ', '_') + ".html")).write_text(html, encoding="utf-8")
