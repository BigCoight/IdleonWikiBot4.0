"""Stage 1 for every batch built since batch 3: data pages, modules, notes pages, shared pages and sandboxes.

Every new page is created with `createonly`: a title that exists is refused by
the wiki. A shared page that exists and differs from its local copy is an edit,
built on the live text: it is shown as a diff and sent only with the live
revision unchanged. Afterwards each page is read back and each sandbox is
rendered and scanned for errors, <BAD NUMBER> and "1 in INF".

A subject's sandbox, User:<account>/sandbox/W6 <Subject>, shows each table as
the article types it today beside the call that replaces it, with the same
surroundings (a tab's {{Starsigns/head}}); the live side's store calls are left
out, so the sandbox stores nothing.

    python .claude/scratch/stage1_all.py OUT_DIR            dry run: writes the plan and the pages to OUT_DIR
    python .claude/scratch/stage1_all.py OUT_DIR --go       creates and edits, then verifies
    ... --only=Orion,Poppy                                   only the titles containing one of the words
"""

from __future__ import annotations

import dataclasses
import difflib
import importlib
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
import table_swap  # noqa: E402
from skill_mastery_migrate import STORES, spans  # noqa: E402
from table_swap import Table, call_end, table_spans, template_calls  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SUMMARY = "W6: tables drawn from game data (stage 1: data, modules, notes pages, sandboxes)"
WIKI = ROOT / "wiki"
SECTIONS = ROOT / "generated" / "sections"
BUILD = "1.22"

#: The subjects in the order their batches were built.
SUBJECTS = [
    "bubba", "poppy", "orion", "minehead", "coral_reef", "legend_talents", "zenith_market", "clamworks", "research",
    "farming", "sneaking", "summoning",
    "cooking", "laboratory", "breeding",
    "bonus_ballot", "multi_meritocracy", "equinox", "weekly_battles", "guilds", "upgrade_vault",
    "grimoire", "tesseract",
    "dungeon_items",
    "star_signs",
    "worship",
    "alchemy",
    "windwalker",
]

#: Pages every subject reads, created or brought up to date first.
SHARED = {
    "Module:GameTable": "Module_GameTable.lua",
    "Template:TableNote": "Template_TableNote.wiki",
    "Module:Notes": "Module_Notes.lua",
    "Module:TableNotes": "Module_TableNotes.lua",
}


def local_file(title: str) -> pathlib.Path:
    return WIKI / (title.replace(":", "_").replace(" ", "_") + (".lua" if title.startswith("Module:") else ".wiki"))


def collect(subject: str, data_path: pathlib.Path) -> tuple[str, str, list[Table]]:
    """The subject's (subject, notes page, tables), read from its swap config without running it."""
    table_swap.COLLECT = True
    table_swap.COLLECTED.clear()
    saved = sys.argv
    sys.argv = ["swap", str(data_path), "unused-drafts.json"]
    try:
        module = importlib.import_module(f"swap_{subject}")
        importlib.reload(module)
    finally:
        sys.argv = saved
        table_swap.COLLECT = False
    return table_swap.COLLECTED[-1]


def where(text: str, table: Table) -> tuple[int, int, int, int] | None:
    """(context start, replaced start, replaced end, context end) of a table on its page."""
    if table.literal:
        at = text.find(table.marker)
        return None if at < 0 else (at, at, at + len(table.marker), at + len(table.marker))
    if table.sandbox_context:
        found = where(text, dataclasses.replace(table, sandbox_context=None))
        opener, closer = table.sandbox_context
        at = text.find(opener)
        if found is None or at < 0 or text.find(closer, found[2]) < 0:
            return found
        return at, found[1], found[2], text.find(closer, found[2]) + len(closer)
    if table.region and table.template:
        at = text.find(table.marker)
        if at < 0:
            return None
        close = text.find("\n|}", at)
        calls = [one for one in template_calls(text, table.template)
                 if call_end(text, one.start()) > at and (close < 0 or one.start() < close)]
        if not calls:
            return None
        s, e = calls[0].start(), call_end(text, calls[-1].start())
        if close >= 0 and close < len(text):
            # The run sits in a table opened before it (a tab's head template).
            return min(at, s), s, e, close + 3
        if table.marker.startswith("<div"):
            # The run sits in the div the marker opens (a cauldron's colour).
            end = text.find("</div>", e)
            return at, s, e, (end + len("</div>") if end >= 0 else e)
        return s, s, e, e
    found = [(s, e) for s, e in table_spans(text, table) if table.marker in text[s:e]]
    inner = [(s, e) for s, e in found if not any(o != (s, e) and s <= o[0] and o[1] <= e for o in found)]
    if len(inner) != 1:
        return None
    s, e = inner[0]
    return s, s, e, e


def as_data(text: str) -> object:
    """A JSON page's value with every number a float: the wiki writes a large whole float as an integer."""
    return json.loads(text, parse_int=float)


def vials_row(args: list[str]) -> str:
    """{{Alchemy/vialsrow}}'s row without its {{Usedin/datarow}} store."""
    name, item, score, liquid, text = (args + [""] * 5)[:5]
    return "\n".join(["|-", f"|<h6>{name}</h6>", f"|{{{{ItemDisplay|{item}}}}}",
                      f'| style="text-align:center;" |{score}', f"|{{{{ItemDisplay|{liquid}}}}}", f"| {text}"])


#: Row templates that store as they draw: the sandbox's live side writes their rows plainly.
STORING_ROWS = {"Alchemy/vialsrow": vials_row}

#: Calls that store as they draw (through a row template): the sandbox's live
#: side names them instead of running them.
STORING_CALLS = {
    "{{#invoke:BubbleQuickLook|generateQuickLook}}": "''The live Quick Look, <code><nowiki>"
    "{{#invoke:BubbleQuickLook|generateQuickLook}}</nowiki></code>, reads the article's {{tl|Bubble}} cards and "
    "stores a {{tl|Usedin/datarow}} row per material; it is not run here, so the sandbox stores nothing.''",
}


def without_stores(text: str) -> str:
    for store in reversed(list(STORES.finditer(text))):
        text = text[:store.start()] + text[call_end(text, store.start()):]
    for call, said in STORING_CALLS.items():
        text = text.replace(call, said)
    for template, row in STORING_ROWS.items():
        for call in reversed(template_calls(text, template)):
            end = call_end(text, call.start())
            args = table_swap.split_top(text[call.start() + 2:end - 2], "|")[1:]
            text = text[:call.start()] + row(args) + text[end:]
    return text


def sandbox(w: Wiki, subject: str, notes_page: str, tables: list[Table], module: str) -> str:
    out = [f"W6 stage 1 sandbox for {subject}. Each table as its article types it today (left) beside the "
           f"call that replaces it (right), drawn from [[{module}/data.json]] with the editors' notes from "
           f"[[{notes_page}]]. The left side's store calls are left out.", ""]
    pages: dict[str, str] = {}
    for table in tables:
        text = pages.setdefault(table.page, w.read(table.page) or "")
        found = where(text, table)
        if found is None:
            out += [f"== [[{table.page}]]: {table.name} ==", f"<span class=\"error\">not found: {table.marker}</span>", ""]
            continue
        c0, s, e, c1 = found
        left = without_stores(text[c0:c1])
        right = text[c0:s] + table.call + text[e:c1]
        out += [
            f"== [[{table.page}]]: {table.name} ==",
            '{| style="width:100%"',
            '! style="width:50%" | Live !! New: <code><nowiki>' + table.call + "</nowiki></code>",
            "|-",
            '| style="vertical-align:top" |',
            left,
            '| style="vertical-align:top" |',
            without_stores(right),
            "|}",
            "",
        ]
    return "\n".join(out)


def main() -> None:
    out_dir = pathlib.Path(sys.argv[1])
    go = "--go" in sys.argv
    out_dir.mkdir(parents=True, exist_ok=True)
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    account = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    source = Source.for_version(Version(BUILD, SECTIONS))
    pages: list[tuple[str, str, str]] = []  # (title, text, content model)
    for title, name in SHARED.items():
        pages.append((title, (WIKI / name).read_text(encoding="utf-8"), ""))
    sandboxes = []
    # Batch 3, the task board: its own template and sandbox builder.
    from idleonwikibot.core.wiki.subjects import tasks

    tasks_page = tasks.tasks_data(source, BUILD)
    tasks_data = out_dir / tasks_page.filename
    tasks_data.write_text(tasks_page.text, encoding="utf-8", newline="\n")
    tasks_box_file = out_dir / "sandbox_tasks.wiki"
    subprocess.run([sys.executable, str(HERE / "tasks_sandbox.py"), str(tasks_data), str(tasks_box_file)], check=True)
    pages.append((tasks_page.title, tasks_page.text, "json"))
    for title in ("Module:Tasks", "Template:TasksNote", "Data:Tasks Notes"):
        pages.append((title, local_file(title).read_text(encoding="utf-8"), ""))
    tasks_box = f"User:{account}/sandbox/W6 Tasks"
    pages.append((tasks_box, tasks_box_file.read_text(encoding="utf-8"), ""))
    sandboxes.append(tasks_box)
    for subject in SUBJECTS:
        config = importlib.import_module(f"swap_{subject}_config")
        builder = getattr(importlib.import_module(f"idleonwikibot.core.wiki.subjects.{subject}"), config.BUILDER)
        page = builder(source, BUILD)
        data_path = out_dir / page.filename
        data_path.write_text(page.text, encoding="utf-8", newline="\n")
        name, notes_page, tables = collect(subject, data_path)
        pages.append((page.title, page.text, "json"))
        pages.append((config.MODULE, local_file(config.MODULE).read_text(encoding="utf-8"), ""))
        if not any(t == notes_page for t, _, _ in pages):
            pages.append((notes_page, local_file(notes_page).read_text(encoding="utf-8"), ""))
        # A config's SANDBOXES splits its tables over more than one sandbox, by
        # page, where one would pass the wiki's include size or a template reads
        # the page's name (a cauldron's colour): {title suffix: pages}. A
        # sandbox left with no tables lists the others.
        split = getattr(config, "SANDBOXES", {})
        placed = {page for pages_ in split.values() for page in pages_}
        groups = [(f"W6 {name}", [one for one in tables if one.page not in placed])]
        groups += [(f"W6 {name}{suffix}", [one for one in tables if one.page in pages_])
                   for suffix, pages_ in split.items()]
        for title, group in groups:
            box = f"User:{account}/sandbox/{title}"
            if group:
                text = sandbox(w, name, notes_page, group, config.MODULE)
            else:
                text = "\n".join([f"W6 stage 1 sandboxes for {name}:"] + [
                    f"* [[User:{account}/sandbox/{other}]]" for other, _ in groups[1:]])
            (out_dir / (re.sub(r"[^\w]+", "_", box) + ".wiki")).write_text(text, encoding="utf-8")
            sandboxes.append(box)
            pages.append((box, text, ""))
    got: dict[str, dict] = {}
    titles = [t for t, _, _ in pages]
    for at in range(0, len(titles), 50):
        answer = w._call({"action": "query", "format": "json", "prop": "revisions", "rvprop": "ids|content",
                          "rvslots": "main", "titles": "|".join(titles[at:at + 50])})
        for one in answer["query"]["pages"].values():
            got[one["title"]] = one
    plan = []
    for title, text, model in pages:
        live = got.get(title, {})
        if "missing" in live or not live:
            plan.append(("create", title, text, model, None, ""))
            continue
        rev = live["revisions"][0]
        current = rev["slots"]["main"]["*"]
        same = as_data(current) == as_data(text) if model == "json" else current.rstrip() == text.rstrip()
        if same:
            plan.append(("same", title, text, model, rev["revid"], ""))
        else:
            diff = "".join(difflib.unified_diff(current.splitlines(True), text.splitlines(True), title, title + " (new)"))
            plan.append(("edit", title, text, model, rev["revid"], diff))
    only = next((arg.split("=", 1)[1].split(",") for arg in sys.argv if arg.startswith("--only=")), None)
    if only:
        plan = [one for one in plan if any(word in one[1] for word in only)]
        sandboxes = [box for box in sandboxes if any(word in box for word in only)]
    lines = []
    for kind, title, text, _model, revid, diff in plan:
        lines.append(f"{kind:6} {len(text.encode()):9,} bytes  {title}" + (f"  (rev {revid})" if revid else ""))
        if diff:
            (out_dir / (re.sub(r"[^\w]+", "_", title) + ".diff")).write_text(diff, encoding="utf-8")
    (out_dir / "plan.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"{sum(1 for p in plan if p[0] == 'create')} to create, {sum(1 for p in plan if p[0] == 'edit')} to edit, "
          f"{sum(1 for p in plan if p[0] == 'same')} already as built")
    if not go:
        print("dry run: nothing was sent")
        return
    for kind, title, text, model, revid, _diff in plan:
        if kind == "same":
            continue
        payload = {"action": "edit", "format": "json", "title": title, "text": text, "summary": SUMMARY,
                   "bot": "1", "token": w._token or ""}
        if kind == "create":
            payload["createonly"] = "1"
        else:
            payload["baserevid"] = str(revid)
            payload["nocreate"] = "1"
        if model:
            payload["contentmodel"] = model
        answer = w._call(payload, post=True)
        if answer.get("edit", {}).get("result") != "Success":
            raise SystemExit(f"refused: {title}: {answer}")
        print(f"  {kind}d {title} (rev {answer['edit'].get('newrevid')})")
    for kind, title, text, model, _revid, _diff in plan:
        saved = w.read(title) or ""
        same = as_data(saved) == as_data(text) if model == "json" else saved.rstrip() == text.rstrip()
        print(f"  {'ok' if same else 'DIFFERS'}  {title}")
    for box in sandboxes:
        parsed = w._call({"action": "parse", "format": "json", "page": box, "prop": "text|limitreportdata"})["parse"]
        got_html = parsed["text"]["*"]
        errors = re.findall(r'class="(?:error|scribunto-error)"[^>]*>(.*?)<', got_html)
        size = next((item for item in parsed.get("limitreportdata", [])
                     if item.get("name") == "limitreport-postexpandincludesize"), {})
        print(f"  {box}: errors {len(errors)} {errors[:3]} BAD {got_html.count('BAD NUMBER')} "
              f"INF {got_html.count('1 in INF')} include size {size.get('0')} of {size.get('1')}")


if __name__ == "__main__":
    main()
