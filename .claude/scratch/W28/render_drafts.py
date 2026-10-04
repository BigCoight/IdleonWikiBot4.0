"""Render W28's three Part 1 drafts on their articles, saving nothing.

For each draft (Upgrade Vault, Arcade, Emperor), the subject module's draft is
sent through TemplateSandbox with `Module:GameTable`'s draft inline in place of
its require and the subject's new `data.json` inline in place of its
`mw.loadJsonData` (the wiki allows no module in user space, and TemplateSandbox
takes one page). The article's live text is expanded with it
(`expandtemplates`) and parsed (`parse`), and the parse is scanned for errors
and leaked braces. Writes, under `sandbox/`:

- `<Article>.wiki`: the expanded text, categories dropped but the gadget's --
  what a sandbox page would hold;
- `<Article>.html`: the parse.

    python .claude/scratch/W28/render_drafts.py [--kind N]

``--kind N`` renders `kind<N>.py`'s articles instead of the first kind's.
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import arcade, boss, upgrade_vault
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
DRAFTS = HERE / "drafts"
OUT = HERE / "sandbox"
SECTIONS = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
GADGET_CATEGORY = "Pages using gadget GameCalculator"

#: Article -> (module drafted for it, its data builder).
PAGES = {
    "Upgrade Vault": ("Module:UpgradeVault", upgrade_vault.upgrade_vault_data),
    "Arcade": ("Module:Arcade", arcade.arcade_data),
    "Emperor": ("Module:Bosses", boss.boss_data),
}


def draft(title: str) -> str:
    stem = title.replace(":", "_")
    found = sorted(DRAFTS.glob(f"{stem}.*.lua"), key=lambda path: int(path.name.split(".")[1]))
    return found[-1].read_text(encoding="utf-8")


def combined(module: str, data_json: str) -> str:
    """The module's draft with GameTable's draft and its data inline."""
    text = draft(module)
    gametable = draft("Module:GameTable")
    require = "require('Module:GameTable')"
    count = text.count(require)
    if count < 1:
        raise SystemExit(f"{module} does not require Module:GameTable")
    text = text.replace(require, "GAMETABLE_DRAFT()")
    load = f"mw.loadJsonData('{module}/data.json')"
    if text.count(load) != 1:
        raise SystemExit(f"{module} does not load its data once")
    text = text.replace(load, "mw.text.jsonDecode(DATA_DRAFT)")
    return ("local DATA_DRAFT = [==[" + data_json + "]==]\n"
            "local GAMETABLE_CACHE\nlocal function GAMETABLE_DRAFT()\n"
            "    if not GAMETABLE_CACHE then GAMETABLE_CACHE = (function()\n" + gametable +
            "\n    end)() end\n    return GAMETABLE_CACHE\nend\n" + text)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    wiki = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", sections_root=SECTIONS))
    pages, raw = PAGES, {}
    if "--kind" in sys.argv:
        sys.path.insert(0, str(HERE))
        kind = importlib.import_module("kind" + sys.argv[sys.argv.index("--kind") + 1])
        pages, raw = kind.PAGES, getattr(kind, "RAW", {})
    for article, (module, builder) in pages.items():
        data_json = builder(source, "1.22").text
        module_text = combined(module, data_json)
        live = wiki.read(article)
        got = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": article, "text": live,
                          "prop": "wikitext", "templatesandboxtitle": module,
                          "templatesandboxtext": module_text, "templatesandboxcontentmodel": "Scribunto"},
                         post=True)
        expanded = got["expandtemplates"]["wikitext"]
        if article in raw:
            # Rows drawn through an infobox template: the sandbox keeps the template
            # calls (the module's raw=1 output), as an expanded <infobox> reads no
            # parameters.
            call = raw[article]
            calls = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": article,
                                "text": call[:-2] + "|raw=1}}", "prop": "wikitext",
                                "templatesandboxtitle": module, "templatesandboxtext": module_text,
                                "templatesandboxcontentmodel": "Scribunto"}, post=True)["expandtemplates"]["wikitext"]
            if live.count(call) != 1:
                raise SystemExit(f"{article} does not call {call} once")
            expanded = live.replace(call, calls)
        kept = re.sub(r"\[\[\s*Category\s*:(?!\s*" + re.escape(GADGET_CATEGORY) + r")[^\]]*\]\]", "", expanded)
        (OUT / f"{article.replace('/', ' - ')}.wiki").write_text(kept, encoding="utf-8", newline="\n")
        parsed = wiki._call({"action": "parse", "formatversion": "2", "title": article, "text": live,
                             "prop": "text", "disablelimitreport": "1", "templatesandboxtitle": module,
                             "templatesandboxtext": module_text, "templatesandboxcontentmodel": "Scribunto"},
                            post=True)["parse"]["text"]
        (OUT / f"{article.replace('/', ' - ')}.html").write_text(parsed, encoding="utf-8", newline="\n")
        body = re.sub(r"<style[^>]*>.*?</style>", "", parsed, flags=re.S)
        print(json.dumps({
            "article": article,
            "errors": parsed.count('class="error"') + parsed.count("scribunto-error"),
            "leaked": len(re.findall(r"\{\{|\}\}|\|\*\}\}", body)),
            "level boxes": parsed.count('class="gt-level"'),
            "cost lines": parsed.count('class="gt-calc-cost"'),
            "fills": parsed.count("gt-per"),
            "at boxes": parsed.count('class="gt-at '),
            "gadget category": GADGET_CATEGORY in expanded,
        }))


if __name__ == "__main__":
    main()
