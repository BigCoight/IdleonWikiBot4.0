"""W23: the four live edits as scripted replacements on the live text. Dry run: prints the diffs."""
import difflib, pathlib, re, sys
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
HERE = pathlib.Path(".claude/scratch/w23_sandbox")

def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

def revinfo(t):
    r = w.revisions([t])[t]
    return r.revid, r.user, r.text

bar = re.search(r"<includeonly>(.*)</includeonly>", (HERE / "TableNotes.wiki").read_text(encoding="utf-8"), re.S)[1]
noinc = re.search(r"<noinclude>(.*)</noinclude>", (HERE / "TableNotes.wiki").read_text(encoding="utf-8"), re.S)[1]

def plan():
    out = {}
    tn = revinfo("Template:TableNotes")
    out["Template:TableNotes"] = (tn, "<includeonly>" + bar + "</includeonly><noinclude>\n" + w_doc(tn[2]) + "</noinclude>")
    box = revinfo("Template:NPCInfobox/Box")
    out["Template:NPCInfobox/Box"] = (box, once(box[2], '<infobox theme="npcinfo">', "{{TableNotes|note=NPCNote}}\n" + '<infobox theme="npcinfo">'))
    ib = revinfo("Module:ItemBox")
    out["Module:ItemBox"] = (ib, once(ib[2], "return frame:preprocess('<infobox>' .. table.concat(out) .. '</infobox>')",
        "return frame:preprocess('{{TableNotes|note=ItemWrittenSourceStore|what=source}}' .. '<infobox>' .. table.concat(out) .. '</infobox>')"))
    en = revinfo("Module:Enemy")
    out["Module:Enemy"] = (en, once(en[2], "local out = { '<infobox><title>", "local out = { '{{TableNotes|note=EnemyNote}}' .. '<infobox><title>"))
    return out

def w_doc(old_text):
    """The template's documentation keeps its place; only the usage block and prose that described the old box change."""
    doc = re.search(r"<noinclude>(.*)</noinclude>", old_text, re.S)[1]
    doc = once(doc, "Says, at the top of an article, that its tables are drawn from game data and\nwhich notes page holds the wiki's own facts about them.",
               "Says, at the top of a page, that its tables are drawn from game data, which notes page or template holds the wiki's own facts about them, and what to do about a wrong value.")
    doc = once(doc, "{{TableNotes|Skill Mastery|Sailing|Caverns|Spelunking}}</pre>",
               "{{TableNotes|Skill Mastery|Sailing|Caverns|Spelunking}}\n{{TableNotes|note=NPCNote}}\n{{TableNotes|note=ItemWrittenSourceStore|what=source}}</pre>")
    doc = once(doc, "| <code>2</code>, <code>3</code>, … ||", "| <code>note</code> || For a page whose note is a template on the page itself: the template's name (<code>NPCNote</code>). Used instead of <code>1</code>.\n|-\n| <code>what</code> || With <code>note</code>: what the template adds, <code>note</code> by default or <code>source</code>.\n|-\n| <code>2</code>, <code>3</code>, … ||")
    return doc

if __name__ == "__main__":
    for title, ((rid, user, old), new) in plan().items():
        print(f"=== {title}  rev {rid} by {user}")
        for line in difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=0):
            print(line[:230])
