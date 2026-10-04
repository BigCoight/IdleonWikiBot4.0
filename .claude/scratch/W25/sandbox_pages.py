"""Build W25's sandbox test of the eleven drafted calculator templates.

Each draft is copied to `User:BigCoight/sandbox/W25 Calculators/Template/<Name>`;
each test page calls those copies with the real arguments the articles pass:
written in the article (Prayer, Stampdata, FamilyBonus), printed by a module's
raw=1 (Alchemy's bubbles, Guilds' bonuses), queried from Cargo as
Template:TalentTable does (Squire's talents), or taken from a draft of the
module run in scribunto-console with its template call turned into text
(ItemSections' stamps, statues and foods; PostOffice's shipments; Farming's
market). The four cauldron pages also carry the settings box as page fields.
Nothing is written here: the pages land in .claude/scratch/W25/sandbox/.

    python .claude/scratch/W25/sandbox_pages.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
OUT = HERE / "sandbox"
WIKI = HERE.parents[2] / "wiki"
ROOT = "User:BigCoight/sandbox/W25 Calculators"
TEMPLATES = {
    "ItemStampBonus": WIKI / "Template_ItemStampBonus.wiki",
    "ItemStatueBonus": WIKI / "Template_ItemStatueBonus.wiki",
    "ItemGoldenFoodBonus": WIKI / "Template_ItemGoldenFoodBonus.wiki",
    "Boxdata": HERE / "Template_Boxdata.draft.wiki",
    **{n: HERE / "drafts" / f"Template_{n}.wiki"
       for n in ("Talent", "FamilyBonus", "Guildbonus", "Prayer", "Stampdata", "FarmUpg", "Bubble")},
}
CAULDRONS = ["Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron"]
HEAD = ("W25 sandbox test of the GameCalculator calculators: the draft of [[Template:{name}]] "
        "(copy at [[{root}/Template/{name}]]) with the arguments {source}. "
        "Compare with {compare}.\n\n")


def copy_of(name: str) -> str:
    return f"{ROOT}/Template/{name}"


def pointed(text: str, *names: str) -> str:
    """Calls to the named templates turned into calls to their sandbox copies."""
    for name in names:
        text = re.sub(r"\{\{\s*" + re.escape(name) + r"\s*(?=[|\n}])", "{{" + copy_of(name), text, flags=re.I)
    return text


def calls_in(text: str, name: str) -> list[str]:
    """Every top-level {{name ...}} call in a page's text, whole."""
    out, at = [], 0
    pattern = re.compile(r"\{\{\s*" + re.escape(name) + r"\s*[|\n}]", re.I)
    while (m := pattern.search(text, at)) is not None:
        depth, i = 0, m.start()
        while i < len(text):
            if text.startswith("{{", i):
                depth, i = depth + 1, i + 2
            elif text.startswith("}}", i):
                depth, i = depth - 1, i + 2
                if depth == 0:
                    break
            else:
                i += 1
        out.append(text[m.start():i])
        at = i
    return out


class Console:
    """A module draft evaluated in scribunto-console (needs a login; saves nothing)."""

    def __init__(self, wiki: Wiki) -> None:
        self.wiki = wiki
        got = wiki._call({"action": "query", "format": "json", "meta": "tokens"})
        self.token = got["query"]["tokens"]["csrftoken"]

    def run(self, title: str, content: str, question: str) -> str:
        got = self.wiki._call({"action": "scribunto-console", "format": "json", "title": title, "content": content,
                               "question": question, "token": self.token, "clear": "1"}, post=True)
        if got.get("type") != "normal":
            raise SystemExit(f"{title}: {got.get('message') or got}")
        return str(got["print"] + got["return"])


#: Lua that turns a template call into its text and keeps it.
SERIALISE = """
local W25calls = {}
p.W25calls = W25calls
local function W25call(name, args)
    local keys = {}
    for k in pairs(args) do keys[#keys + 1] = k end
    table.sort(keys, function(a, b) return tostring(a) < tostring(b) end)
    local parts = { '{{' .. name }
    for _, k in ipairs(keys) do parts[#parts + 1] = k .. '=' .. tostring(args[k]) end
    local text = table.concat(parts, '\\n|') .. '\\n}}'
    W25calls[#W25calls + 1] = text
    return text
end
"""


def module_calls(console: Console, module: str, live: str, replace: tuple[str, str], question: str) -> str:
    old, new = replace
    if live.count(old) != 1:
        raise SystemExit(f"{module}: not exactly once: {old}")
    content = live.replace(old, new, 1)
    # After `local p = {}`: the modules run under strict, so the calls hang off p.
    content = content.replace("local p = {}", "local p = {}\n" + SERIALISE, 1)
    return console.run(module, content, question)


def item_calls(console: Console, wiki: Wiki, template: str) -> str:
    """Module:ItemSections' calls for every article using `template`, each named after its item."""
    live = wiki.read("Module:ItemSections") or ""
    # render ends in its one frame:preprocess; without it the calls come back as text.
    if live.count("return frame:preprocess(") != 1:
        raise SystemExit("Module:ItemSections: its render no longer ends as expected")
    content = live.replace("return frame:preprocess(", "return (", 1)
    out = []
    for page in wiki.embedded_in(f"Template:{template}", "0"):
        # The article calls {{ItemSections}} bare and the module reads its title;
        # in the console the item is named by its internal name instead.
        got = wiki._call({"action": "cargoquery", "format": "json", "tables": "ItemData", "fields": "InternalName",
                          # Stored text holds &#039; for an apostrophe (the wiki guide's Cargo rules).
                          "where": 'Name="' + page.replace("'", "&#039;") + '"', "limit": "1"})
        if not got["cargoquery"]:
            raise SystemExit(f"{page}: no ItemData row")
        internal = got["cargoquery"][0]["title"]["InternalName"]
        text = console.run("Module:ItemSections", content,
                           "=p.render(mw.getCurrentFrame():newChild{title = 'Draft', args = { [1] = "
                           + json.dumps(internal) + " }})")
        for call in calls_in(text, template):
            out.append("=== [[" + page + "]] ===\n" + call[:-2].rstrip() + "\n|name=" + page + "\n}}")
    return "\n\n".join(out)


def talent_calls(wiki: Wiki, tab: str) -> str:
    got = wiki._call({"action": "cargoquery", "format": "json", "tables": "TalentTabs,Talents",
                      "join_on": "TalentTabs.TalentId=Talents.TalentId",
                      "fields": "Talents.Name=Name,Talents.Description=Description,Talents.Form1=Form1,Talents.X1=X1,"
                                "Talents.X2=X2,Talents.Form2=Form2,Talents.Y1=Y1,Talents.Y2=Y2,Talents.Cooldown=Cooldown,"
                                "Talents.ActionTime=ActionTime,Talents.ManaCost=ManaCost",
                      "where": f"UPPER(TalentTabs.Tab)=UPPER('{tab}') AND Talents.Name LIKE '_%'",
                      "order_by": "TalentTabs.Position", "limit": "50"})
    keys = {"Name": "name", "Description": "textArr", "Form1": "form1", "X1": "x1", "X2": "x2", "Form2": "form2",
            "Y1": "y1", "Y2": "y2", "Cooldown": "cooldown", "ActionTime": "actiontime", "ManaCost": "manacost"}
    calls = []
    for row in got["cargoquery"]:
        fields = row["title"]
        lines = [f"|{keys[k]}={fields.get(k) or ''}" for k in keys]
        calls.append("{{" + copy_of("Talent") + "\n" + "\n".join(lines) + "\n}}")
    return '<div class="TalentFlex GenericFlex">\n' + "\n".join(calls) + "\n</div>"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    console = Console(wiki)
    OUT.mkdir(exist_ok=True)
    pages: dict[str, str] = {}
    for name, path in TEMPLATES.items():
        pages[copy_of(name)] = path.read_text(encoding="utf-8")

    def page(title: str, name: str, source: str, compare: str, body: str) -> None:
        pages[f"{ROOT}/{title}"] = HEAD.format(name=name, root=ROOT, source=source, compare=compare) + body

    for name, title in (("ItemStampBonus", "Stamps"), ("ItemStatueBonus", "Statues"), ("ItemGoldenFoodBonus", "Golden Foods")):
        page(title, name, "Module:ItemSections passes on each item's page", "each item's own page",
             pointed(item_calls(console, wiki, name), name))
    po = module_calls(console, "Module:PostOffice", wiki.read("Module:PostOffice") or "",
                      ("frame:expandTemplate { title = 'Boxdata', args = args }", "W25call('Boxdata', args)"),
                      # from/to as the article passes them: `#` of loaded JSON is 0.
                      "=(function() p.calculator(mw.getCurrentFrame():newChild{title='Draft', args={['from']='1', ['to']='99'}}) "
                      "return table.concat(p.W25calls, '\\n\\n') end)()")
    page("Post Office", "Boxdata", "Module:PostOffice's calculator passes", "[[Post Office/calculator]]", pointed(po, "Boxdata"))
    market = []
    for which in ("day", "night"):
        market.append(module_calls(console, "Module:Farming", wiki.read("Module:Farming") or "",
                                   ("frame:expandTemplate { title = 'FarmUpg', args = args }", "W25call('FarmUpg', args)"),
                                   "=(function() p.marketCalc(mw.getCurrentFrame():newChild{title='Draft', args={market='"
                                   + which + "'}}) return table.concat(p.W25calls, '\\n') end)()"))
    page("Farm Market", "FarmUpg", "Module:Farming's marketCalc passes", "[[Farming/Market]]",
         '<div class="GenericFlex">\n' + pointed("\n".join(market), "FarmUpg") + "\n</div>")
    guilds = wiki._call({"action": "expandtemplates", "format": "json", "formatversion": "2", "prop": "wikitext",
                         "text": "{{#invoke:Guilds|bonuses|raw=1}}", "title": "Guild Bonuses"})["expandtemplates"]["wikitext"]
    page("Guild Bonuses", "Guildbonus", "Module:Guilds passes", "[[Guild Bonuses]]",
         '<div class="GenericFlex">\n' + pointed(guilds, "Guildbonus") + "\n</div>")
    prayers = "\n".join(calls_in(wiki.read("Prayers") or "", "Prayer"))
    page("Prayers", "Prayer", "written on [[Prayers]]", "[[Prayers]]", '<div class="GenericFlex">\n' + pointed(prayers, "Prayer") + "\n</div>")
    stampdata = []
    for article in wiki.embedded_in("Template:Stampdata", "0"):
        stampdata += ["=== [[" + article + "]] ===\n" + c for c in calls_in(wiki.read(article) or "", "Stampdata")]
    page("Stampdata", "Stampdata", "written on the two stamp pages (the heading shows this page's name, as the template uses PAGENAME)",
         "[[Apple Stamp]] and [[Smartas Smithing Stamp]]", pointed("\n\n".join(stampdata), "Stampdata"))
    family = []
    for article in ("Squire", "Warrior", "Shaman", "Journeyman", "Wind Walker"):
        family += ["=== [[" + article + "]] ===\n" + c for c in calls_in(wiki.read(article) or "", "FamilyBonus")]
    page("Family Bonus", "FamilyBonus", "written on five class pages (decay, intervalAdd, decayMulti, one with no talent box)",
         "each class's page", pointed("\n\n".join(family), "FamilyBonus"))
    page("Talents", "Talent", "Template:TalentTable queries for Squire", "[[Squire]]", talent_calls(wiki, "Squire"))
    for cauldron in CAULDRONS:
        article = (HERE / "drafts" / f"Alchemy_{cauldron.replace(' ', '_')}.wiki").read_text(encoding="utf-8")
        bubbles = wiki._call({"action": "expandtemplates", "format": "json", "formatversion": "2", "prop": "wikitext",
                              "text": "{{#invoke:Alchemy|bubbles|cauldron=" + cauldron + "|raw=1}}",
                              "title": "Alchemy/" + cauldron})["expandtemplates"]["wikitext"]
        body = article.replace("{{#invoke:Alchemy|bubbles|cauldron=" + cauldron + "}}", pointed(bubbles, "Bubble"), 1)
        if body == article:
            raise SystemExit(f"{cauldron}: the bubbles call was not found")
        body = body.replace("{{TableNotes|Alchemy}}\n", "", 1)
        page(cauldron, "Bubble", "Module:Alchemy passes, and the article's settings box as page fields",
             "[[Alchemy/" + cauldron + "]]", body)
    for title, text in pages.items():
        (OUT / (title.replace(ROOT + "/", "").replace("/", "_").replace(" ", "_") + ".wiki")).write_text(
            text, encoding="utf-8", newline="\n")
    (OUT / "_titles.json").write_text(json.dumps(sorted(pages), indent=1), encoding="utf-8")
    print(len(pages), "pages", file=sys.stderr)


if __name__ == "__main__":
    main()
