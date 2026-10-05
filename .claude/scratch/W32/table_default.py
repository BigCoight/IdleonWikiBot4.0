"""Table by default on Module:Bonuses and its template's doc; built on live text."""
import difflib, pathlib, sys
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
wt = pathlib.Path(r"C:/Users/AJZul/Desktop/IdleonWork/wt-W32")
CHANGES = {
    "Module:Bonuses": (wt / "wiki/Module_Bonuses.lua", [(
        "    local style = args.style\n    if style == '' then style = nil end\n",
        "    -- A table by default: these lists read better as rows, and a long text\n"
        "    -- with a per-level formula takes less room in a cell than on a card.\n"
        "    local style = args.style\n"
        "    if not style or style == '' then style = 'table' end\n"
        "    if style == 'cards' then style = 'upgrade' end\n"),
        ("--- comma-separated), `title`, `style` (`table` keeps a table), `notes` (a notes",
         "--- comma-separated), `title`, `style` (`cards` draws cards), `notes` (a notes")],
        "Bonus lists draw as a table by default; style=cards draws cards"),
    "Template:BonusModifiers": (wt / "wiki/Template_BonusModifiers.wiki", [(
        "| <code>style</code> || <code>table</code> draws a table instead of cards.",
        "| <code>style</code> || <code>cards</code> draws cards instead of the table.")],
        "Doc: lists draw as a table; style=cards draws cards"),
}
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
plan = {}
for title, (path, edits, summary) in CHANGES.items():
    base = w.revisions([title])[title]
    live = w.read(title)
    new = live
    for old, rep in edits:
        assert new.count(old) == 1, (title, old)
        new = new.replace(old, rep, 1)
    plan[title] = (base.revid, new, summary, path)
    print(f"== {title} (rev {base.revid}, last {base.user})")
    print("".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), n=1)))
if not go:
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
for title, (revid, new, summary, path) in plan.items():
    if w.revisions([title])[title].revid != revid:
        sys.exit(f"{title} moved; stopping")
    w.edit(title, new, summary)
    path.write_text(w.read(title), encoding="utf-8")
    print("saved", title, w.revisions([title])[title].revid)
