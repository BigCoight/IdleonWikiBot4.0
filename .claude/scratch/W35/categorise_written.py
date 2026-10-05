"""Give every written item source with no Category one, and spell its names plainly.

A note drawn on its own row shows its Category in the Type column, and
"Noted by an editor" where it has none. Each `{{ItemWrittenSourceStore}}` call
stored with no Category gets the one `retire_datarow.category` gives it; an
apostrophe stored as an entity (`&#039;`, `&amp;#39;`) is written as itself,
since the link it builds names no page otherwise.

    python categorise_written.py          dry run; a diff under removals/
    python categorise_written.py --go
"""

from __future__ import annotations

import collections
import difflib
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[3]))
sys.path.insert(0, str(HERE.parent))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from remove_written import CALL, closes_at, params  # noqa: E402
from retire_datarow import category, revision, save  # noqa: E402

OUT = HERE.parent / "removals"
SUMMARY = "Item sources: each written source given the kind it is"
ENTITY = re.compile(r"&amp;#39;|&amp;#039;|&#0?39;")


def fixed(call: str) -> str:
    """The call with a Category where it has none, and apostrophes as themselves."""
    out = ENTITY.sub("'", call)
    got = params(out)
    if (got.get("Category") or "None") in ("", "None") and not got.get("Remove"):
        kind = category(got.get("Source", ""), got.get("Link", ""), got.get("SpecialText", ""))
        out = re.sub(r"\|\s*Category\s*=[^|}]*", "", out)
        out = out[:-2].rstrip() + f"|Category={kind}}}}}"
    return out


def main() -> None:
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    if go:
        w.log_in(*upload.credentials(None, None))
    pages, more = set(), {}
    while True:
        got = w._call(dict({"action": "query", "list": "embeddedin",
                            "eititle": "Template:ItemWrittenSourceStore", "eilimit": "500",
                            "einamespace": "0"}, **more))
        pages |= {x["title"] for x in got["query"]["embeddedin"]}
        if "continue" not in got:
            break
        more = got["continue"]
    diffs, refused, kinds, done = [], [], collections.Counter(), 0
    for page in sorted(pages):
        got = revision(w, page)
        if got is None:
            continue
        revid, text = got
        new, at = [], 0
        for match in CALL.finditer(text):
            end = closes_at(text, match.start())
            call = text[match.start():end]
            new += [text[at:match.start()], fixed(call)]
            if fixed(call) != call:
                kinds[params(fixed(call)).get("Category")] += 1
            at = end
        new.append(text[at:])
        result = "".join(new)
        if result == text:
            continue
        diffs += difflib.unified_diff(text.splitlines(), result.splitlines(), page, page, n=0, lineterm="")
        if go:
            if not save(w, page, revid, result, SUMMARY):
                refused.append(f"{page}: moved")
                continue
            done += 1
    OUT.mkdir(exist_ok=True)
    (OUT / "categorise_written.diff").write_text("\n".join(diffs), encoding="utf-8")
    print(f"{len(pages)} pages with notes; {sum(1 for d in diffs if d.startswith('--- '))} to change"
          + (f", {done} written" if go else " (dry run)") + f"; refused: {refused}")
    print(dict(kinds.most_common()))


if __name__ == "__main__":
    main()
