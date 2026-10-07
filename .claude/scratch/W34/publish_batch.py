"""Publish a batch of declared subjects, in two phases. Dry run without --go.

    python .claude/scratch/W34/publish_batch.py switch Subject ... [--go]
    python .claude/scratch/W34/publish_batch.py finish Subject ... [--go]

switch: each article's HTML is saved; each data page is sent with _tables
beside the keys its module reads; Module:GameTable is published from the
local draft where it differs from live; every call of the subjects' modules
moves to {{#invoke:GameTable|table|<Subject>|<table>...}}; each article is
purged and compared with its saved HTML.

finish (after the subjects' module_keys are removed): each data page is sent
without the old keys, each old module is cut to a pointer and its local copy
synced, and each article is purged and compared with the saved HTML again.

Every page is built on its live text, refused if its revision moved or its
last editor is not the bot's account, and the run stops at the first failure.
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot import subjects as package  # noqa: E402
from idleonwikibot.core.cli.wiki_update import send_pages  # noqa: E402
from idleonwikibot.core.wiki import update_plan, upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subject import discover  # noqa: E402
from idleonwikibot.core.wiki.update_plan import SENDS, State  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
from check_live_declared import differing  # noqa: E402

HERE = Path(__file__).parent
ACCOUNT = "BigCoight"
phase, names = sys.argv[1], [one for one in sys.argv[2:] if not one.startswith("--")]
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
source = Source.for_version(Version("1.22", Path("generated/sections")))
subjects = [one for one in discover(package) if one.__name__ in names]
assert len(subjects) == len(names), f"not all declared: {names}"
calls = json.load(open(HERE / "live.json", encoding="utf-8"))["invokes"]
# --before=<file> names the baseline of a run that held more subjects than this one.
BEFORE = next((Path(one.split("=", 1)[1]) for one in sys.argv if one.startswith("--before=")),
              HERE / f"before_{'_'.join(names)}.json")
#: --also=A,B: subjects already switched whose data pages this run sends too (a renamed option).
ALSO = next((one.split("=", 1)[1].split(",") for one in sys.argv if one.startswith("--also=")), [])
#: The edit summary of Module:GameTable's save, naming what the draft adds.
SUMMARY = ("Declared tables: tabs and sections, a template a row and paragraph rows, tables drawn after another, "
           "list filters, a tier slider, notes named by several fields, links only to existing pages")


def html(title: str) -> str:
    text = w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"}, post=True)
    return re.sub(r"<!--.*?-->", "", text["parse"]["text"]["*"], flags=re.S).strip()


def articles() -> dict[str, list[tuple[str, str, str]]]:
    """Each article and the calls on it: (module, function, arguments)."""
    out: dict[str, list[tuple[str, str, str]]] = {}
    # Only a declared table's calls move; a function the module keeps stays called there.
    by_name = {one.wiki_name(): one for one in subjects}
    for key, found in calls.items():
        module, function = key.split("|", 1)
        subject = by_name.get(module.replace(" ", ""))
        if subject is None:
            continue
        for page, args in found:
            if subject(source, "1.22").call_for(function, args, page)[0] in subject.tables():
                out.setdefault(page, []).append((module, function, args))
    return out


def guarded(title: str, base: int, text: str, summary: str, built_on_live: bool = False) -> None:
    """Save `text` over `title` at revision `base`; another editor's last edit is
    refused unless the text was built on that live revision."""
    now = w.revisions([title])[title]
    if now.revid != base or (now.user != ACCOUNT and not built_on_live):
        raise SystemExit(f"STOPPED: {title} is rev {now.revid} by {now.user}, planned on {base}")
    if not go:
        print(f"  would save {title} ({len(now.text)} -> {len(text)} bytes): {summary}")
        return
    w.edit(title, text, summary)
    after = w.revisions([title])[title]
    assert after.text.strip() == text.strip(), f"{title}: saved text differs"
    print(f"  saved {title} rev {after.revid}")


def send_data(include_lost: bool) -> None:
    also = [one for one in discover(package) if one.__name__ in ALSO]
    for subject in subjects + also:
        page = subject(source, "1.22").page()
        live = w.revisions([page.title])[page.title]
        # An --also subject is switched already: its old keys go with it.
        lost = include_lost or subject in also
        entry = update_plan.classify(page, live, "1.22", w.account, (), (), (page.title,) if lost else ())
        print(f"{page.title}: {entry.state.value} -- {entry.note}")
        if entry.state is State.UNCHANGED:
            continue
        if entry.state not in SENDS:
            raise SystemExit(f"STOPPED: {page.title} is {entry.state.value}")
        if go and send_pages(w, [entry], "1.22", scan_all=False):
            raise SystemExit(f"STOPPED after {page.title}")


def compare(saved: dict[str, str]) -> None:
    print("purged", w.purge(list(saved)))
    for article, before in saved.items():
        after = html(article)
        # A parse just after a purge can still be the page's old render: asked again a little later.
        for _ in range(3):
            if after == before:
                break
            time.sleep(30)
            after = html(article)
        errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', after))
        print(f"  {article}: {'same HTML' if after == before else 'HTML DIFFERS'}; errors {errors}")


if go:
    w.log_in(*upload.credentials(None, None))
plan = articles()
if phase == "switch":
    # The first run's HTML is the baseline; a run that stopped is resumed against it.
    if BEFORE.exists():
        saved = json.loads(BEFORE.read_text(encoding="utf-8"))
    else:
        saved = {article: html(article) for article in plan}
        BEFORE.write_text(json.dumps(saved), encoding="utf-8")
    # --articles resumes a run whose data pages are saved: the step is skipped.
    if "--articles" not in sys.argv:
        send_data(include_lost=False)
    module = w.revisions(["Module:GameTable"])["Module:GameTable"]
    draft = Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8")
    if module.text.strip() != draft.strip():
        # Every table already drawn by the generic call must draw the same with the
        # draft, but this run's subjects, whose data pages it has just sent.
        changed = differing(w, draft, allowed={one.wiki_name() for one in subjects} | set(ALSO))
        if changed:
            raise SystemExit("STOPPED: the draft draws these live tables differently:\n  " + "\n  ".join(changed))
        guarded("Module:GameTable", module.revid, draft,
                SUMMARY)
    for article, found in plan.items():
        live = w.revisions([article])[article]
        text = live.text
        for module_name, function, args in found:
            old = "{{#invoke:" + module_name + "|" + function + args + "}}"
            subject = next(one for one in subjects if one.wiki_name() == module_name.replace(" ", ""))
            table, declared_args = subject(source, "1.22").call_for(function, args, article)
            new = "{{#invoke:GameTable|table|" + subject.wiki_name() + "|" + table + declared_args + "}}"
            # A page a stopped run already switched is left as it is.
            if text.count(old) == 0 and text.count(new) == 1:
                continue
            assert text.count(old) == 1, (article, old, text.count(old))
            text = text.replace(old, new)
        if text == live.text:
            print(f"  {article}: already switched")
            continue
        data = ", ".join(sorted({f"Module:{one[0].replace(' ', '')}/data.json" for one in found}))
        # The call is replaced in the live text just read: another editor's last edit stays.
        guarded(article, live.revid, text, f"Tables drawn by Module:GameTable from {data}", built_on_live=True)
    if go:
        compare(saved)
elif phase == "finish":
    saved = {article: html for article, html in json.loads(BEFORE.read_text(encoding="utf-8")).items() if article in plan}
    send_data(include_lost=True)
    for subject in subjects:
        title = f"Module:{subject.wiki_name()}"
        now = w.revisions([title])[title]
        # A module keeping functions of its own is cut to them (kept_modules.py),
        # from the revision it was cut from; the others become pointers.
        kept = HERE / f"kept_{subject.wiki_name()}.lua"
        if kept.exists():
            base = int((HERE / f"kept_{subject.wiki_name()}.rev").read_text(encoding="utf-8"))
            guarded(title, base, kept.read_text(encoding="utf-8"),
                    f"Its declared tables drawn by Module:GameTable from Module:{subject.wiki_name()}/data.json; "
                    "the functions that draw no table rows kept", built_on_live=True)
            if go:
                (Path("wiki") / f"Module_{subject.wiki_name()}.lua").write_text(w.read(title) or "", encoding="utf-8")
            continue
        tables = ", ".join(subject.tables())
        text = (f"-- {subject.wiki_name()}'s tables are declared on Module:{subject.wiki_name()}/data.json, which "
                f"IdleonWikiBot\n-- writes from the game's own files, and drawn by Module:GameTable: an article calls\n"
                f"-- #invoke:GameTable|table|{subject.wiki_name()}|<table>, the tables being {tables}.\n"
                f"-- This module draws nothing; its tables are the data page's.\nreturn {{}}\n")
        guarded(title, now.revid, text,
                f"Tables drawn by Module:GameTable from Module:{subject.wiki_name()}/data.json")
        if go:
            local = Path("wiki") / f"Module_{subject.wiki_name()}.lua"
            local.write_text(w.read(title) or "", encoding="utf-8")
    # --no-compare: the articles are compared afterwards by recompare.py.
    if go and "--no-compare" not in sys.argv:
        compare(saved)
if not go:
    print("dry run; nothing written")
