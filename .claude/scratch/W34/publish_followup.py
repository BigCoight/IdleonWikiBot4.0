"""The three examples' follow-up: each data page republished without the keys
only its old module read (Divinity's links and blessings now declared wide),
then each old module cut to a pointer. Dry run without --go.

Each page is built and guarded as wiki-update builds it; each article is
rendered before and after and the two compared as HTML.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.cli.wiki_update import send_pages  # noqa: E402
from idleonwikibot.core.wiki import update_plan, upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.divinity import Divinity  # noqa: E402
from idleonwikibot.core.wiki.subjects.research import Research  # noqa: E402
from idleonwikibot.core.wiki.subjects.zenith_market import ZenithMarket  # noqa: E402
from idleonwikibot.core.wiki.update_plan import SENDS  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

HERE = Path(__file__).parent
ACCOUNT = "BigCoight"
SUBJECTS = {Divinity: ("Divinity", 102994, "Module_Divinity.lua"),
            Research: ("Research", 102623, "Module_Research.lua"),
            ZenithMarket: ("Zenith Market", 101263, "Module_ZenithMarket.lua")}
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
source = Source.for_version(Version("1.22", Path("generated/sections")))


def html(title: str) -> str:
    text = w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"}, post=True)
    return re.sub(r"<!--.*?-->", "", text["parse"]["text"]["*"], flags=re.S).strip()


if go:
    w.log_in(*upload.credentials(None, None))
before = {article: html(article) for article, _rev, _file in SUBJECTS.values()}
for subject, (article, module_rev, local) in SUBJECTS.items():
    page = subject(source, "1.22").page()
    live = w.revisions([page.title])[page.title]
    entry = update_plan.classify(page, live, "1.22", w.account, (), (), (page.title,))
    print(f"{page.title}: {entry.state.value} -- {entry.note}")
    if entry.state not in SENDS:
        raise SystemExit(f"STOPPED: {page.title} is {entry.state.value}")
    if go and send_pages(w, [entry], "1.22", scan_all=False):
        raise SystemExit(f"STOPPED after {page.title}")
for subject, (article, module_rev, local) in SUBJECTS.items():
    title = f"Module:{subject.wiki_name()}"
    now = w.revisions([title])[title]
    if now.revid != module_rev or now.user != ACCOUNT:
        raise SystemExit(f"STOPPED: {title} is rev {now.revid} by {now.user}")
    text = (HERE / f"pointer_{subject.wiki_name()}.lua").read_text(encoding="utf-8")
    if not go:
        print(f"  would save {title} ({len(now.text)} -> {len(text)} bytes)")
        continue
    w.edit(title, text, f"{article}'s tables are drawn by Module:GameTable from Module:{subject.wiki_name()}/data.json")
    after = w.revisions([title])[title]
    assert after.text.strip() == text.strip()
    Path("wiki", local).write_text(after.text, encoding="utf-8")
    print(f"  saved {title} rev {after.revid}; wiki/{local} synced")
if not go:
    raise SystemExit("dry run; nothing written")
print("purged", w.purge([article for article, _rev, _file in SUBJECTS.values()]))
for article, _rev, _file in SUBJECTS.values():
    after = html(article)
    errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', after))
    wide = len(re.findall(r'class="gt-up[^"]*gt-wide', after))
    print(f"  {article}: {'same HTML' if after == before[article] else 'HTML DIFFERS'}; errors {errors}; wide card blocks {wide}")
