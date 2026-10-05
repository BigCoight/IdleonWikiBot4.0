"""Render talent tabs with the draft Module:Talent, saving nothing.

TemplateSandbox takes one page, so `Module:Talent` is the draft and every
other page is live. With ``--data <file>`` the draft reads that talent data in
place of the live `Module:Talent/data.json`. Each call is parsed as its article would hold it (the
article's title given, so a note naming the page is read) and the render is
scanned for errors and leaked braces. Writes each render under `renders/`.

    python .claude/scratch/W37/render_drafts.py [--data <file>] "Barbarian|class=Barbarian" ...
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / "renders"


def render(w: Wiki, title: str, call: str, draft: str) -> str:
    got = w._call({
        "action": "parse", "title": title, "text": call, "prop": "text",
        "templatesandboxtitle": "Module:Talent", "templatesandboxtext": draft,
        "templatesandboxcontentmodel": "Scribunto", "disablelimitreport": "1",
    }, post=True)
    return got["parse"]["text"]["*"]


def scan(html: str) -> dict[str, int]:
    body = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    return {
        "errors": html.count('class="error"') + html.count("scribunto-error"),
        "leaked {{": body.count("{{"),
        "leaked }}": body.count("}}"),
        "BAD NUMBER": html.count("BAD NUMBER"),
        "cards": html.count('class="gt-item'),
        "blocks": html.count("GenericChild"),
        "fills": html.count('class="gt-per"'),
        "level boxes": html.count('id="gtc-field-lvl'),
    }


def main(argv: list[str]) -> int:
    draft = (ROOT / "wiki" / "Module_Talent.lua").read_text(encoding="utf-8")
    if argv[:1] == ["--data"]:
        data = Path(argv[1]).read_text(encoding="utf-8")
        old = "mw.loadJsonData('Module:Talent/data.json')"
        assert draft.count(old) == 1
        draft = draft.replace(old, "mw.text.jsonDecode(" + json.dumps(data, ensure_ascii=False) + ")")
        argv = argv[2:]
    if argv[:1] == ["--sandbox"]:
        # As the sandbox copy draws: the special tabs not held together.
        old = "    if special then\n        talents = {}"
        assert draft.count(old) == 1
        draft = draft.replace(old, "    if false then\n        talents = {}")
        argv = argv[1:]
    w = Wiki(DEFAULT_API)
    OUT.mkdir(exist_ok=True)
    for one in argv:
        title, _, params = one.partition("|")
        call = "{{#invoke:Talent|tab|" + params + "}}"
        html = render(w, title, call, draft)
        name = re.sub(r"[^\w]+", "_", one)
        (OUT / f"{name}.html").write_text(html, encoding="utf-8")
        print(f"{one:45} {scan(html)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
