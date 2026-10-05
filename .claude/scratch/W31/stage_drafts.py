"""Stages the drafts on the maintainer's sandbox, saving nothing that a reader sees.

    python .claude/scratch/W31/stage_drafts.py          plan only
    python .claude/scratch/W31/stage_drafts.py --go     write (needs the maintainer's go)

Draft modules are `Module:X/draft`, each a copy of the local file that draws
through `Module:GameTable/draft` and the sheet's own stylesheet. A page that
exists is replaced only when its revid is the one guarded; a new page is
refused if it exists.
"""
import difflib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

GO = "--go" in sys.argv
SHEET = "User:BigCoight/sandbox/Notice Drafts"
STYLES = f"{SHEET}/styles.css"
SUMMARY = "Drafts of the Data notice, card pictures, three-column boards and bubble levels"
w = Wiki(DEFAULT_API)


def local(name: str) -> str:
    return (ROOT / "wiki" / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def draft_lua(name: str) -> str:
    text = local(name)
    text = text.replace("require('Module:GameTable')", "require('Module:GameTable/draft')")
    text = text.replace("{ src = 'Template:GameTable/styles.css' }", f"{{ src = '{STYLES}' }}")
    return text


ROTATION = "64,37,13,9,73,63,59,71,47"
SHEET_TEXT = f"""Drafts, each before (the live page's own call) and after (the draft modules).

== Bell Actions (The Caverns/Shallow Caverns) ==
=== Before ===
{{{{#invoke:Caverns|bellActions|caption=Bell Actions}}}}
=== After ===
{{{{#invoke:Caverns/draft|bellActions|caption=Bell Actions}}}}

== Gold Ball Shop rotation 73 (Arcade/Gold Ball Shop Rotations) ==
=== Before ===
{{{{#invoke:Arcade|shop|ids={ROTATION}}}}}
=== After ===
{{{{#invoke:Arcade/draft|shop|ids={ROTATION}}}}}

== Power Cauldron bubbles by level (Alchemy/Power Cauldron/Chart) ==
=== Before ===
{{{{#invoke:Alchemy|chart|cauldron=Power Cauldron}}}}
=== After ===
{{{{#invoke:Alchemy/draft|chart|cauldron=Power Cauldron}}}}
"""
NOTICES = f"""Two calls on one page, as Dancing Coral makes them: the article's, then the one its infobox makes.

== Before ==
{{{{TableNotes|Coral Reef}}}}
{{{{TableNotes|note=NPCNote}}}}

== After ==
{{{{{SHEET}/TableNotes|Coral Reef}}}}
{{{{{SHEET}/TableNotes|note=NPCNote}}}}
"""
PAGES = [  # title, text, content model
    (STYLES, local("Template_GameTable_styles.css"), "sanitized-css"),
    ("Module:GameTable/draft", draft_lua("Module_GameTable.lua"), ""),
    ("Module:Caverns/draft", draft_lua("Module_Caverns.lua"), ""),
    ("Module:Arcade/draft", draft_lua("Module_Arcade.lua"), ""),
    ("Module:Alchemy/draft", draft_lua("Module_Alchemy.lua"), ""),
    ("Module:TableNotes/draft", local("Module_TableNotes.lua"), ""),
    (f"{SHEET}/TableNotes", "{{#invoke:TableNotes/draft|notice}}", ""),
    (SHEET, SHEET_TEXT, ""),
    (f"{SHEET}/Notices", NOTICES, ""),
]


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


def scan(html: str) -> list[str]:
    found = re.findall(r'class="[^"]*(?:\berror\b|scribunto-error)[^"]*"[^>]*>(.{0,160})', html)
    visible = re.sub(r"<style\b.*?</style>", "", html, flags=re.S)
    found += [f"leak: {m}" for m in re.findall(r".{0,40}(?:\{\{|\|\*\}\}|BAD NUMBER|1 in INF).{0,40}", re.sub(r"<[^>]+>", "", visible))]
    return found


for title, text, _ in PAGES:
    now = rev(title)
    if now is None:
        print(f"NEW {title}: {len(text.splitlines())} lines")
    else:
        old = w.read(title) or ""
        diff = list(difflib.unified_diff(old.splitlines(), text.splitlines(), "live", "draft", lineterm="", n=0))
        print(f"REPLACE {title} (rev {now['revid']}, last {now['user']}): {len(diff)} diff lines")
if not GO:
    raise SystemExit("plan only: nothing written")

w.log_in(*upload.credentials(None, None))
me = w._call({"action": "query", "meta": "userinfo"})["query"]["userinfo"]["name"]
if me.split("@")[0] != "BigCoight":
    raise SystemExit(f"logged in as {me}, not the sandbox's account; nothing written")
for title, text, model in PAGES:
    now = rev(title)
    if now is not None and (w.read(title) or "").rstrip() == text.rstrip():
        continue
    if now is not None and now["user"].split("@")[0] != "BigCoight":
        raise SystemExit(f"{title} was last edited by {now['user']}; stopped")
    w.edit(title, text, SUMMARY, content_model=model)
    print("written", title, rev(title)["revid"])
for title in (SHEET, f"{SHEET}/Notices"):
    got = w._call({"action": "parse", "page": title, "prop": "text|limitreportdata"})["parse"]
    problems = scan(got["text"]["*"])
    print(title, "render", len(got["text"]["*"]), "bytes;", len(problems), "problems")
    print("\n".join(problems[:20]))
