"""Read-only: each declared table rendered beside the live module's, as HTML.

    python .claude/scratch/W34/compare.py <Subject> [<sections root>]

The live table is `{{#invoke:<module>|<function>}}` as the article calls it;
the declared one is `{{#invoke:GameTable|table|<Subject>|<table>}}` with
Module:GameTable replaced, through TemplateSandbox, by the local
wiki/Module_GameTable.lua, which reads the subject's data page as the bot
builds it now (injected into the draft, since TemplateSandbox replaces one page
at a time). Saves nothing. Writes compare/<Subject>/<table>.{live,declared,diff}
and prints, per table: same, or the differing lines.
"""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subject import discover  # noqa: E402
from idleonwikibot.core.wiki import subjects as package  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

HERE = Path(__file__).parent
SECTIONS = Path(sys.argv[2] if len(sys.argv) > 2 else
                r"C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
#: The live call each declared table replaces: subject -> table -> (module, function, extra args).
CALLS = {
    "Divinity": {"styles": ("Divinity", "styles", ""), "offerings": ("Divinity", "offerings", ""),
                 "links": ("Divinity", "links", ""), "blessings": ("Divinity", "blessings", "")},
    "ZenithMarket": {"purchases": ("ZenithMarket", "purchases", "")},
    "Research": {"observations": ("Research", "observations", ""), "postyNotes": ("Research", "postyNotes", ""),
                 "shapes": ("Research", "shapes", ""), "lenses": ("Research", "lenses", ""),
                 "grid": ("Research", "grid", "")},
}
#: The page each subject's tables are drawn on, so defaultTitle and the notes read as there.
PAGE = {"Divinity": "Divinity", "ZenithMarket": "Zenith Market", "Research": "Research"}


def main() -> None:
    name = sys.argv[1]
    subject = next(one for one in discover(package) if one.__name__ == name)
    payload = subject(Source.for_version(Version("1.22", SECTIONS)), "1.22").payload()
    w = Wiki(DEFAULT_API)
    module = Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8")
    load = "local data = mw.loadJsonData('Module:' .. subject .. '/data.json')"
    assert module.count(load) == 1
    demo = json.dumps(payload, ensure_ascii=False)
    assert "]====]" not in demo
    module = module.replace(load, "local data = (" + name + "_DEMO and subject == '" + name + "') and " + name +
                            "_DEMO or mw.loadJsonData('Module:' .. subject .. '/data.json')")
    module = module.replace("local KINDS = {}\n", "local " + name + "_DEMO = mw.text.jsonDecode([====[" + demo +
                            "]====])\nlocal KINDS = {}\n", 1)
    out = HERE / "compare" / name
    out.mkdir(parents=True, exist_ok=True)

    def parse(text, sandbox):
        asked = {"action": "parse", "text": text, "title": PAGE[name], "prop": "text", "contentmodel": "wikitext",
                 "disablelimitreport": "1"}
        if sandbox:
            asked |= {"templatesandboxtitle": "Module:GameTable", "templatesandboxtext": module,
                      "templatesandboxcontentmodel": "Scribunto"}
        return re.sub(r"<!--.*?-->", "", w._call(asked, post=True)["parse"]["text"]["*"], flags=re.S).strip()

    for table, (live_module, function, extra) in CALLS[name].items():
        old = parse("{{#invoke:" + live_module + "|" + function + extra + "}}", False)
        new = parse("{{#invoke:GameTable|table|" + name + "|" + table + extra + "}}", True)
        (out / f"{table}.live.html").write_text(old, encoding="utf-8")
        (out / f"{table}.declared.html").write_text(new, encoding="utf-8")
        errors = len(re.findall(r'class="error"|scribunto-error', new))
        if old == new:
            print(f"{table}: same ({len(old)} bytes), errors {errors}")
            continue
        diff = list(difflib.unified_diff(re.split(r"(?<=>)", old), re.split(r"(?<=>)", new), "live", "declared",
                                         lineterm="", n=0))
        (out / f"{table}.diff").write_text("\n".join(diff), encoding="utf-8")
        changed = [line for line in diff if line[:1] in "+-" and not line.startswith(("+++", "---"))]
        print(f"{table}: DIFFERS ({len(old)} -> {len(new)} bytes, {len(changed)} changed pieces), errors {errors}")
        for line in changed[:12]:
            print("   ", line[:220])


if __name__ == "__main__":
    main()
