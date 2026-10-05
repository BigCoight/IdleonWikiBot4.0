"""Three page drafts, their notes, and a red/green Changes page, in the sandbox.

Only User:BigCoight/sandbox/Bonus Lists/... is written. The drafts are the pages'
new text expanded through the draft Module:Bonuses (TemplateSandbox, data
inline), reading their notes from the sandbox copy of the notes.
"""
import difflib, json, pathlib, re, sys
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API

here = pathlib.Path(__file__).parent
wt = pathlib.Path(r"C:/Users/AJZul/Desktop/IdleonWork/wt-W32")
BASE = "User:BigCoight/sandbox/Bonus Lists"
NOTES = f"{BASE}/Notes"
SUMMARY = "Bonus list drafts for review"
ROW = {"-": 'style="background-color:rgba(220,40,40,0.22)"',
       "+": 'style="background-color:rgba(40,170,60,0.22)"', " ": 'style="opacity:0.6"'}

plan = json.loads((here / "plan.json").read_text(encoding="utf-8"))
drop = json.loads((here / "drop_plan.json").read_text(encoding="utf-8"))
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))
lua = (wt / "wiki/Module_Bonuses.lua").read_text(encoding="utf-8")

PAGES = {
    "Template:Skillingbonus/Agility": plan["pages"]["Template:Skillingbonus/Agility"]["new"],
    "Template:Skillingbonus/Mining": plan["pages"]["Template:Skillingbonus/Mining"]["new"],
    "Drop Rate": drop["new"],
}
OLD = {"Template:Skillingbonus/Agility": plan["pages"]["Template:Skillingbonus/Agility"]["old"],
       "Template:Skillingbonus/Mining": plan["pages"]["Template:Skillingbonus/Mining"]["old"],
       "Drop Rate": json.loads((here / "live.json").read_text(encoding="utf-8"))["texts"]["Drop Rate"]}
titles = set()
for text in PAGES.values():
    titles |= set(re.findall(r"title=([^|}]*)", text))
notes = [n for n in plan["notes"]["Data:Skilling Bonus Notes"] if n.split("|")[1] in titles] + drop["notes"]
drafts = {title: text.replace("notes=Data:Skilling Bonus Notes", f"notes={NOTES}") for title, text in PAGES.items()}
drafts["Drop Rate"] = re.sub(r"(\{\{BonusModifiers\|title=Drop Rate: [^}]*)\}\}", rf"\1|notes={NOTES}}}}}", drafts["Drop Rate"])

stats = {"AGI", "Drop Rate"} | {s for t in PAGES.values() for one in re.findall(r"stat=([^|}]*)", t) for s in one.split(", ")}
names = {n for s in stats for n in data["stats"][s]["bonuses"]}
names |= {n.strip() for t in PAGES.values() for one in re.findall(r"bonuses=([^|}]*)", t) for n in one.split(",")}
subset = {"bonuses": {k: v for k, v in data["bonuses"].items() if k in names},
          "stats": {k: v for k, v in data["stats"].items() if k in stats}}
draft_lua = lua.replace("local data = mw.loadJsonData(DATA)",
                        "local data = mw.text.jsonDecode([==[" + json.dumps(subset, ensure_ascii=False) + "]==])")
assert draft_lua != lua

w = Wiki(DEFAULT_API)


def nowiki(line):
    return "<code><nowiki>" + line.replace("</nowiki>", "&lt;/nowiki>") + "</nowiki></code>" if line else ""


def diff_table(title, old, new, note):
    out = [f"=== [[{title}]] ===", note, '{| class="wikitable" style="width:100%"', "! Line !! Text"]
    a, b = old.replace("\r\n", "\n").split("\n"), new.replace("\r\n", "\n").split("\n")
    for group in difflib.SequenceMatcher(None, a, b, autojunk=False).get_grouped_opcodes(2):
        out.append('|-\n| colspan="2" style="opacity:0.6" | …')
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                out += [f"|- {ROW[' ']}\n| {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
                continue
            out += [f"|- {ROW['-']}\n| − {i1 + k + 1} || {nowiki(a[i1 + k])}" for k in range(i2 - i1)]
            out += [f"|- {ROW['+']}\n| + {j1 + k + 1} || {nowiki(b[j1 + k])}" for k in range(j2 - j1)]
    out.append("|}")
    return "\n".join(out)


def put(title, text):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user",
                   "formatversion": "2"})
    page = got["query"]["pages"][0]
    payload = {"action": "edit", "title": title, "text": text, "summary": SUMMARY, "bot": "1",
               "token": w._token or ""}
    if "missing" in page:
        payload["createonly"] = "1"
    else:
        rev = page["revisions"][0]
        if rev["user"] != "BigCoight":
            sys.exit(f"{title} was last edited by {rev['user']}; not overwriting")
        payload["baserevid"] = str(rev["revid"])
    done = w._call(payload, post=True)
    if done.get("edit", {}).get("result") != "Success":
        sys.exit(f"refused: {title}: {done}")
    return done["edit"].get("newrevid")


if "--go" not in sys.argv:
    print(len(notes), "notes;", {t: len(v) for t, v in drafts.items()})
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
notes_text = ("Notes the drafts read: rows the game's data does not name, carried word for word from the "
              "pages they come from, and remarks on rows it does.\n\n{| class=\"wikitable\"\n! List !! Row !! Note\n"
              + "\n".join(notes) + "\n|}\n")
print("notes", put(NOTES, notes_text))
for title, text in drafts.items():
    got = w._call({"action": "expandtemplates", "formatversion": "2", "title": f"{BASE}/{title.split('/')[-1]}",
                   "text": text, "prop": "wikitext", "templatesandboxtitle": "Module:Bonuses",
                   "templatesandboxtext": draft_lua, "templatesandboxcontentmodel": "Scribunto"}, post=True)
    body = re.sub(r"\[\[\s*Category\s*:[^\]]*\]\]", "", got["expandtemplates"]["wikitext"])
    print(title, put(f"{BASE}/{title.split('/')[-1]}", f"Draft of [[{title}]].\n\n" + body))
changes = ["What changes, page by page: each Skillingbonus table becomes a list drawn from the game's stat "
           "formulas ([[Template:BonusModifiers]]). Rows the game's data does not name are kept as notes, "
           f"word for word: see [[{NOTES}]]. Drafts: "
           + ", ".join(f"[[{BASE}/{t.split('/')[-1]}]]" for t in PAGES) + "."]
for title in PAGES:
    changes.append(diff_table(title, OLD[title], PAGES[title], ""))
print("changes", put(f"{BASE}/Changes", "\n\n".join(changes)))
