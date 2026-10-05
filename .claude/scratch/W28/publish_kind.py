"""W28's later kinds: their sandbox pass, and their publish once the maintainer has gone.

The kind's configuration is `kind<N>.py`: `PAGES` (article -> module drafted for
it), `MODULES` (module -> what changes) and `DATA` (data page -> its subject,
builder, row lists, new fields and fields that change on purpose).

    python .claude/scratch/W28/publish_kind.py 2 sandbox [--write]
        The drafts on `User:BigCoight/sandbox/Calculators/<Article>` (each article's live
        text expanded with them by `render_drafts.py --kind N`, every category
        dropped, so the installed gadget does not take the fields first) and a
        red and green change list on `User:BigCoight/sandbox/Calculators/Changes <N>`.

    python .claude/scratch/W28/publish_kind.py 2 publish [--write]
        The data pages, then the modules. A data page is patched, not
        regenerated, from the build it is on: the live page gains
        the kind's new fields, and its changing fields take their new values, row
        by row in the named lists; every other value of each row must equal the
        new build's (numbers to 1e-12), so the rows are known to line up. A part
        of the page the kind does not touch is left as the live page has it, even
        where the code would now build it differently. A module is written only on
        the revision its draft was built on, last edited by the bot's account, and
        read back as the draft, then copied to `wiki/`.

Without --write each prints its plan and writes nothing. Every revision is
re-read just before its save.
"""

from __future__ import annotations

import difflib
import importlib
import json
import math
import sys
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[2] / "wiki"
SECTIONS = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
ROOT = "User:BigCoight/sandbox/Calculators"
ACCOUNT = "BigCoight"
ROW = {
    "-": 'style="background-color:rgba(220,40,40,0.22)"',
    "+": 'style="background-color:rgba(40,170,60,0.22)"',
    " ": 'style="opacity:0.6"',
}


def norm(text: str) -> str:
    return text.replace("\r\n", "\n").rstrip("\n")


def stem(title: str) -> str:
    return title.replace(":", "_").replace("/", "_").replace(" ", "_")


def newest(directory: Path, title: str, suffix: str) -> tuple[int, Path]:
    found = sorted(directory.glob(f"{stem(title)}.*.{suffix}"), key=lambda path: int(path.name.split(".")[1]))
    return int(found[-1].name.split(".")[1]), found[-1]


def revision(wiki: Wiki, title: str) -> tuple[int | None, str | None]:
    got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user", "rvlimit": "1"})
    revisions = next(iter(got["query"]["pages"].values())).get("revisions")
    return (int(revisions[0]["revid"]), str(revisions[0]["user"])) if revisions else (None, None)


def close(a: Any, b: Any) -> bool:
    return isinstance(a, float | int) and isinstance(b, float | int) and math.isclose(a, b, rel_tol=1e-12)


def same(a: Any, b: Any) -> bool:
    """Equal as parsed values, numbers to 1e-12: the wiki re-lays out a saved JSON page."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b, strict=True))
    return a == b or close(a, b)


def patched(live: dict[str, Any], new: dict[str, Any], lists: tuple[str, ...], added: set[str],
            changing: set[str], match: set[str] | None = None) -> tuple[dict[str, Any], list[str], int]:
    """The live page with the new and changing fields of `new` in its rows; every row whose
    other values (or, given `match`, those fields alone: the name and what the new fields
    are computed from) do not equal the new build's, and how many values change on purpose."""
    out = json.loads(json.dumps(live))
    wrong: list[str] = []
    changed = 0
    for key in lists:
        # `outer.inner`: the rows of each outer row's inner list, outer rows paired in
        # order; `outer[]`: a list of lists, its lists' rows in order.
        nested = key.endswith("[]")
        outer, _, inner = key.removesuffix("[]").partition(".")
        old_rows, new_rows = out.get(outer) or [], new.get(outer) or []
        if len(old_rows) != len(new_rows):
            wrong.append(f"{outer}: {len(old_rows)} rows live, {len(new_rows)} new")
            continue
        if nested:
            if any(len(a) != len(b) for a, b in zip(old_rows, new_rows, strict=True)):
                wrong.append(f"{key}: inner row counts differ")
                continue
            old_rows = [row for group in old_rows for row in group]
            new_rows = [row for group in new_rows for row in group]
        if inner:
            pairs = [(a.get(inner) or [], b.get(inner) or []) for a, b in zip(old_rows, new_rows, strict=True)]
            if any(len(a) != len(b) for a, b in pairs):
                wrong.append(f"{key}: inner row counts differ")
                continue
            old_rows = [row for a, _ in pairs for row in a]
            new_rows = [row for _, b in pairs for row in b]
        for at, (old, one) in enumerate(zip(old_rows, new_rows, strict=True)):
            for field in (match if match is not None else (set(old) | set(one))) - added - changing:
                if not same(old.get(field), one.get(field)):
                    wrong.append(f"{key} row {at} {field}: {old.get(field)!r} -> {one.get(field)!r}")
            for field in added | changing:
                if field in changing and not same(old.get(field), one.get(field)):
                    changed += 1
                if field in one:
                    old[field] = one[field]
    # A new field beside the rows (a per-level table's formula) is the new build's.
    for key in added:
        if key in new and key not in lists:
            out[key] = new[key]
    return out, wrong, changed


def data_pages(kind: Any, wiki: Wiki) -> list[tuple[str, int, str, str]]:
    """Each data page's new text, after its guards: (title, base revid, text, summary line).

    A page is built from the build it is on (its live `_generated.from`), so a
    subject still on an older build gains that build's formulas and does not
    move: moving a subject to a new build is its own decision.
    """
    out = []
    for title, (subject, builder, lists, added, changing, *rest) in kind.DATA.items():
        match = set(rest[0]) if rest else None
        lists = (lists,) if isinstance(lists, str) else tuple(lists)
        base, user = revision(wiki, title)
        if base is None or user != ACCOUNT:
            raise SystemExit(f"{title} is at {base} by {user}: shown to the maintainer first")
        live = json.loads(wiki.read(title) or "{}")
        build = str(live.get("_generated", {}).get("from"))
        if not (SECTIONS / build / "_manifest.json").is_file():
            raise SystemExit(f"{title} is from {build}, whose sections are not here; nothing written")
        source = Source.for_version(Version(build, sections_root=SECTIONS))
        built = getattr(importlib.import_module(f"idleonwikibot.core.wiki.subjects.{subject}"), builder)(
            source, build).text
        page, wrong, changed = patched(live, json.loads(built), lists, set(added), set(changing), match)
        text = json.dumps(page, ensure_ascii=False, indent=1) + "\n"
        if wrong:
            raise SystemExit(f"{title}: changes beyond {sorted(added | changing)}:\n" + "\n".join(wrong[:20]))
        line = f"on {build}, adds {', '.join(sorted(added))}" + (f"; {changed} values of {', '.join(sorted(changing))} change"
                                                    if changed else "")
        out.append((title, base, text, line))
    return out


def modules(kind: Any, wiki: Wiki) -> list[tuple[str, int, str, str]]:
    out = []
    for title, what in kind.MODULES:
        base, path = newest(HERE / "drafts", title, "lua")
        live, user = revision(wiki, title)
        if live != base or user != ACCOUNT:
            raise SystemExit(f"{title} is at {live} by {user}; its draft is on {base}: rebuild it on live")
        out.append((title, base, path.read_text(encoding="utf-8"), what))
    return out


def nowiki(line: str) -> str:
    return "<code><nowiki>" + line.replace("</nowiki>", "&lt;/nowiki>") + "</nowiki></code>" if line else ""


def diff_table(title: str, old: str, new: str, note: str) -> str:
    out = [f"=== [[{title}]] ===", note, '{| class="wikitable" style="width:100%"', "! Line !! Text"]
    a, b = norm(old).split("\n"), norm(new).split("\n")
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


def new_pages(kind: Any, wiki: Wiki) -> list[tuple[str, str, str]]:
    """Pages the kind creates: (title, text, what). A new data page is built on
    1.22; a new module or notes page is its draft under wiki/. Each title must be free."""
    out = []
    source = Source.for_version(Version("1.22", sections_root=SECTIONS))
    for title, (subject, builder) in getattr(kind, "NEW_DATA", {}).items():
        built = getattr(importlib.import_module(f"idleonwikibot.core.wiki.subjects.{subject}"), builder)(source, "1.22")
        out.append((title, built.text, "new, built on 1.22"))
    for title, path in getattr(kind, "NEW_PAGES", {}).items():
        out.append((title, path.read_text(encoding="utf-8"), "new"))
    for title, _text, _what in out:
        if revision(wiki, title)[0] is not None:
            raise SystemExit(f"{title} exists: a new page is created only on a free title")
    return out


def articles(kind: Any, wiki: Wiki) -> list[tuple[str, int, str, str]]:
    """Articles the kind edits: (title, base revid, text, what), each the live text
    with every replacement made once, on a revision last edited by the bot's account."""
    out = []
    for title, replacements in getattr(kind, "ARTICLES", {}).items():
        base, user = revision(wiki, title)
        if base is None or user != ACCOUNT:
            raise SystemExit(f"{title} is at {base} by {user}: shown to the maintainer first")
        text = wiki.read(title) or ""
        for old, new in replacements:
            if text.count(old) != 1:
                raise SystemExit(f"{title} {base} does not hold this exactly once:\n{old}")
            text = text.replace(old, new, 1)
        what = getattr(kind, "ARTICLE_NOTES", {}).get(title) or \
            f"{len(replacements)} hand-written tables replaced by their module's calls"
        out.append((title, base, text, what))
    return out


def put(wiki: Wiki, title: str, text: str, base: int | None, summary: str) -> int:
    payload = {"action": "edit", "title": title, "text": text, "summary": summary, "bot": "1",
               "token": wiki._token or ""}
    if base:
        payload["baserevid"] = str(base)
    else:
        payload["createonly"] = "1"
        if title.endswith(".json"):
            payload["contentmodel"] = "json"
    got = wiki._call(payload, post=True)
    if got.get("edit", {}).get("result") != "Success":
        raise SystemExit(f"refused: {title}: {got}")
    return int(got["edit"].get("newrevid") or base or 0)


def sandbox(kind: Any, number: str, wiki: Wiki, write: bool) -> None:
    import re

    pages = []
    for article in [*kind.PAGES, *getattr(kind, "SANDBOX_EXTRA", [])]:
        text = (HERE / "sandbox" / f"{article.replace('/', ' - ')}.wiki").read_text(encoding="utf-8")
        pages.append((f"{ROOT}/{article}", re.sub(r"\[\[\s*Category\s*:[^\]]*\]\]", "", text, flags=re.I)))
    parts = [f"Calculators, set {number}: what a later go would write. Nothing here changes a live page.", "== Modules =="]
    for title, base, text, what in modules(kind, wiki):
        live = newest(HERE / "live", title, "txt")[1].read_text(encoding="utf-8")
        parts.append(diff_table(title, live, text, f"On {base}: {what}"))
    for title, base, text, what in articles(kind, wiki):
        parts.append(diff_table(title, wiki.read(title) or "", text, f"On {base}: {what}"))
    created = new_pages(kind, wiki)
    if created:
        parts.append("== New pages ==")
        parts += [diff_table(title, "", text, what) for title, text, what in created]
    parts.append("== Data pages ==")
    parts += [f"* [[{title}]] ({base}): {line}" for title, base, _text, line in data_pages(kind, wiki)]
    parts.append("== Drafts ==\n" + "\n".join(f"* [[{ROOT}/{one}]]" for one in [*kind.PAGES, *getattr(kind, "SANDBOX_EXTRA", [])]))
    pages.append((f"{ROOT}/Changes {number}", "\n\n".join(parts)))
    for title, text in pages:
        base, user = revision(wiki, title)
        if base and user != ACCOUNT:
            raise SystemExit(f"{title} was last edited by {user}: shown to the maintainer first")
        print(f"{title}: {len(text.encode('utf-8'))} bytes, base {base or 'new'}")
    if not write:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, text in pages:
        print(title, put(wiki, title, text, revision(wiki, title)[0],
                         "Calculator drafts for costs and bonuses (nothing live changes)"))


def publish(kind: Any, wiki: Wiki, write: bool) -> None:
    # --articles-only: the article edits alone, once the pages they call are live.
    alone = "--articles-only" in sys.argv
    data = [] if alone else data_pages(kind, wiki)
    mods = [] if alone else modules(kind, wiki)
    created = [] if alone else new_pages(kind, wiki)
    # --without-articles: the pages an article would call, ahead of the article's own go.
    edited = [] if "--without-articles" in sys.argv else articles(kind, wiki)
    for title, base, _text, line in data + mods:
        print(f"{title} {base}: {line}")
    for title, text, what in created:
        print(f"{title}: {what}, {len(text.encode('utf-8'))} bytes")
    for title, base, _text, line in edited:
        print(f"{title} {base}: {line}")
    if not write:
        return
    wiki.log_in(*upload.credentials(None, None))
    # New pages first (data, module, notes), so an article never calls a missing one.
    for title, text, _what in created:
        put(wiki, title, text, None, "Calculators: " +
            ("the data the module reads" if title.endswith(".json") else "new page drawn from the bot's data"))
        saved = wiki.read(title) or ""
        if not (same(json.loads(saved), json.loads(text)) if title.endswith(".json") else norm(saved) == norm(text)):
            raise SystemExit(f"{title}: saved text differs from the draft")
        if not title.endswith(".json"):
            (WIKI / f"{stem(title)}.{'lua' if title.startswith('Module:') else 'wiki'}").write_text(
                norm(saved) + "\n", encoding="utf-8", newline="\n")
        print(title, revision(wiki, title)[0])
    for title, base, text, line in data + mods:
        if revision(wiki, title)[0] != base:
            raise SystemExit(f"{title} moved while publishing; stopped before it")
        what = "the cost formulas the calculators read" if title.endswith("data.json") else line
        wiki.edit(title, text, f"Calculators: {what}")
        saved = wiki.read(title) or ""
        if title.endswith("data.json"):
            if not same(json.loads(saved), json.loads(text)):
                raise SystemExit(f"{title}: saved rows differ from the new ones")
        else:
            if norm(saved) != norm(text):
                raise SystemExit(f"{title}: saved text differs from the draft")
            (WIKI / f"{stem(title)}.lua").write_text(norm(saved) + "\n", encoding="utf-8", newline="\n")
        print(title, revision(wiki, title)[0])
    # Articles last: every page they call is in place.
    for title, base, text, line in edited:
        put(wiki, title, text, base, f"Calculators: {line}")
        if norm(wiki.read(title) or "") != norm(text):
            raise SystemExit(f"{title}: saved text differs from the draft")
        print(title, revision(wiki, title)[0])


def main() -> None:
    number, action = sys.argv[1], sys.argv[2]
    sys.path.insert(0, str(HERE))
    kind = importlib.import_module(f"kind{number}")
    wiki = Wiki(DEFAULT_API)
    if action == "sandbox":
        sandbox(kind, number, wiki, "--write" in sys.argv)
    elif action == "publish":
        publish(kind, wiki, "--write" in sys.argv)
    else:
        raise SystemExit(f"no action {action}: sandbox or publish")


if __name__ == "__main__":
    main()
