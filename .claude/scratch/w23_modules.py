"""W23: the compact notice as the last row of the item and enemy infoboxes, run as a draft.

Reads the live Module:ItemBox and Module:Enemy, adds one row, and evaluates the
draft with scribunto-console (nothing is saved). The row calls the sandbox's
TableNotes. Prints the rendered infobox's last row and scans for errors.
"""
import re, sys
sys.path.insert(0, ".claude/scratch"); sys.path.insert(0, ".")
from draft_module import Draft
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
TN = "User:BigCoight/sandbox/W23/TableNotes"

def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

def row(note, kind=""):
    return "'<data><default>{{" + TN + "|form=compact|note=" + note + (kind) + "}}</default></data>'"

item = once(w.read("Module:ItemBox"),
    "return frame:preprocess('<infobox>' .. table.concat(out) .. '</infobox>')",
    "return frame:preprocess('<infobox>' .. table.concat(out) .. " + row("ItemWrittenSourceStore", "|what=source") + " .. '</infobox>')")
enemy = once(w.read("Module:Enemy"), "out[#out + 1] = '</infobox>'",
    "out[#out + 1] = " + row("EnemyNote") + "\n    out[#out + 1] = '</infobox>'")

def raw(text):
    """The draft returns its wikitext unexpanded: the console turns an <infobox> into a strip marker."""
    return once(text, "frame:preprocess(", "(", ) if text.count("frame:preprocess(") == 1 else text.replace("return frame:preprocess(", "return (")

def show(label, module, text, call, title):
    text = text.replace("return frame:preprocess(", "return (")
    # Module:ItemBox reads no JSON; Draft wants one data page, so give Enemy its live one.
    d = Draft.__new__(Draft); d.wiki, d.title, d.content, d.token = w, module, text, ""
    out = d.expand(call)
    html = w._call({"action": "parse", "text": out, "title": "User:BigCoight/sandbox/W23/" + title,
                    "contentmodel": "wikitext", "prop": "text"}, post=True)["parse"]["text"]["*"]
    body = re.sub(r"<style.*?</style>|<!--.*?-->", "", html, flags=re.S)
    print(label, "error:", 'class="error"' in html, "| row present:", "Drawn from game data" in body)
    i = body.find("Drawn from game data")
    print("   ", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "|", body[max(0, i - 40): i + 400])))

show("item Copper Ore", "Module:ItemBox", item, "{{#invoke:ItemBox|render|1=Copper}}", "CopperOre")
show("enemy Frog", "Module:Enemy", enemy, "{{#invoke:Enemy|infobox|enemy=Frog}}", "Frog")
