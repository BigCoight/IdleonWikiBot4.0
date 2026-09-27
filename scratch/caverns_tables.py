"""Replace hand-written tables on The Caverns' subpages with generated ones.

One subject at a time. A subject lists, per page, each table to replace -- found
by its caption line, which must occur once -- and the module call that draws it
instead. The span replaced runs from the `{|` opening that table to the `|}`
closing it, and nothing else on the page changes.

The dry run renders every page before and after and compares each replaced
table's cells as a reader sees them (tooltips dropped). A cell that reads
differently is printed; the maintainer decides whether the game or the article
was right before anything is written.

    python scratch/caverns_tables.py <subject>          dry run
    python scratch/caverns_tables.py <subject> --draft  dry run on the local module and data,
                                                        unpublished (scribunto-console)
    python scratch/caverns_tables.py <subject> --sandbox --go   write the drafts under the sandbox
    python scratch/caverns_tables.py <subject> --go     write the pages
"""

from __future__ import annotations

import difflib
import html
import pathlib
import re
import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.caverns.page import caverns_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402
from scratch.caverns_calls import SUBJECT as TABLES  # noqa: E402
from scratch.draft_module import Draft  # noqa: E402

#: The extracted sections the draft data is built from.
SECTIONS = pathlib.Path("../IdleonWikiBot4.0/generated/sections")

HUB = "The Caverns"
SANDBOX = "User:BigCoight/sandbox/"

#: Subject -> page -> [(caption line, module call)].
SUBJECTS: dict[str, dict[str, list[tuple[str, str]]]] = {
    "villager-exp": {
        f"{HUB}/Polonai": [("|+ EXP Requirements", "{{#invoke:Caverns|villagerExp|villager=Polonai|from=2|to=31}}")],
        f"{HUB}/Kaipu": [("|+ EXP Requirements", "{{#invoke:Caverns|villagerExp|villager=Kaipu|from=2|to=61}}")],
        f"{HUB}/Cosmo": [("|+ EXP Requirements", "{{#invoke:Caverns|villagerExp|villager=Cosmo|from=2|to=91}}")],
        f"{HUB}/Minau": [("|+ EXP Requirements", "{{#invoke:Caverns|villagerExp|villager=Minau|from=2|to=43}}")],
        f"{HUB}/Bolaia": [("|+ EXP Requirements", "{{#invoke:Caverns|villagerExp|villager=Bolaia|from=2|to=181}}")],
    },
    "layers": {
        f"{HUB}/Shallow Caverns": [("|+ Efficiency and Ore needed per layer", "{{#invoke:Caverns|layers|cavern=0|to=40|resource=Ore|caption=Efficiency and Ore needed per layer}}")],
        f"{HUB}/Glowshroom Tunnels": [("|+ Efficiency and Flies needed per layer", "{{#invoke:Caverns|layers|cavern=1|to=40|resource=Fly|caption=Efficiency and Flies needed per layer}}")],
        f"{HUB}/Underground Overgrowth": [("|+ Efficiency and Wood needed per layer", "{{#invoke:Caverns|layers|cavern=2|to=40|resource=Wood|caption=Efficiency and Wood needed per layer}}")],
    },
    "grids": {
        f"{HUB}/Shallow Caverns": [
            ("|+ Cost of Opals in Gravel", "{{#invoke:Caverns|grid|grid=wellOpals|heads=Opal,Cost|groups=2|caption=Cost of Opals in Gravel}}"),
            ("|+ Score Requirements", "{{#invoke:Caverns|grid|grid=houndOpals|heads=Opal,Score Req|groups=2|caption=Score Requirements|collapsible=yes}}"),
            ("|+ HP of Each Wave", "{{#invoke:Caverns|grid|grid=braveryWaves|heads=Wave,HP|groups=4|caption=HP of Each Wave|collapsible=yes}}"),
            ("|+ Cost for each Ping", "{{#invoke:Caverns|grid|grid=bellPings|heads=Opals gotten so far,Cost|groups=3|caption=Cost for each Ping|collapsible=yes}}"),
        ],
        f"{HUB}/Glowshroom Tunnels": [
            ("|+ Kills Required and Monarch HP", "{{#invoke:Caverns|grid|grid=gloomieOpals|heads=Opals Obtained,Kills,Monarch HP|caption=Kills Required and Monarch HP}}"),
        ],
    },
}
SUBJECTS["tables"] = TABLES  # type: ignore[assignment]
#: A class that starts a table collapsed.
COLLAPSED = re.compile(r"[ \t]*\bmw-collapsed\b")
SUMMARY = "Table drawn from the game's own data by IdleonWikiBot ({module}); text around it unchanged"

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict[str, object]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def table_span(text: str, caption: str) -> tuple[int, int]:
    """Where the table holding `caption` starts and ends, `|}` included."""
    lines = text.split("\n")
    if caption.startswith("after:"):
        heads = [i for i, line in enumerate(lines) if line.strip() == caption[6:]]
        if len(heads) != 1:
            raise SystemExit(f"{caption!r} found {len(heads)} times")
        start = next(i for i in range(heads[0], len(lines)) if lines[i].startswith("{|"))
    else:
        at = [i for i, line in enumerate(lines) if line.strip() == caption]
        if len(at) != 1:
            raise SystemExit(f"{caption!r} found {len(at)} times")
        start = at[0] - 1
    if not lines[start].startswith("{|"):
        raise SystemExit(f"{caption!r} does not follow a table's opening")
    depth, end = 0, start
    for end in range(start, len(lines)):
        if lines[end].startswith("{|"):
            depth += 1
        if lines[end].startswith("|}"):
            depth -= 1
            if depth == 0:
                break
    offset = sum(len(line) + 1 for line in lines[:start])
    stop = offset + sum(len(line) + 1 for line in lines[start : end + 1]) - 1
    return offset, stop


def rebuilt(text: str, tables: list) -> tuple[str, list[str], list[str]]:  # type: ignore[type-arg]
    """The page with each table replaced, the old tables' text, and the calls.

    A builder is given the old table's text and returns the call.
    """
    old, calls = [], []
    for caption, spec in tables:
        start, stop = table_span(text, caption)
        table = text[start:stop]
        call = spec(table) if callable(spec) else spec
        old.append(table)
        calls.append(call)
        text = text[:start] + call + text[stop:]
    return text, old, calls


def cells(rendered: str) -> list[list[str]]:
    """Every table in rendered HTML, as rows of visible cell text."""
    body = re.sub(r'<span class="simple-tooltip[^>]*data-simple-tooltip="[^"]*"', "<span", rendered)
    out = []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S):
        found = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)
        out.append([" ".join(html.unescape(re.sub(r"<[^>]+>", "", c)).split()) for c in found])
    return out


def render(title: str, text: str) -> dict[str, object]:
    got = w._call({"action": "parse", "format": "json", "title": title, "text": text,
                   "contentmodel": "wikitext", "prop": "text|limitreportdata"}, post=True)
    body = got["parse"]["text"]["*"]
    limits = {d["name"]: d.get("0") for d in got["parse"]["limitreportdata"]}
    return {"include": limits.get("limitreport-postexpandincludesize"),
            "errors": body.count('class="error') + body.count("scribunto-error"),
            "bad": body.count("BAD NUMBER") + body.count("1 in INF"), "html": body}


def main() -> None:
    subject = sys.argv[1]
    # Several subjects, comma-separated, are written together, a page's tables at once.
    chosen = [SUBJECTS[name] for name in subject.split(",")]
    pages = {
        title: [t for one in chosen for t in one.get(title, [])]
        for title in dict.fromkeys(t for one in chosen for t in one)
    }
    go = "--go" in sys.argv
    expand = lambda call: call  # noqa: E731
    if "--draft" in sys.argv:
        if go:
            raise SystemExit("--draft only compares; it writes nothing")
        w.log_in(*upload.credentials(None, None))
        source = Source.for_version(Version("1.22", SECTIONS))
        draft = Draft(w, "Module:Caverns", pathlib.Path("wiki/Module_Caverns.lua").read_text("utf-8"),
                      caverns_data(source, "draft").text)
        expand = draft.expand
    plans = {}
    for title, tables in pages.items():
        base = revision(title)
        live = w.read(title) or ""
        new, old, calls = rebuilt(live, tables)
        # Every table on these pages starts expanded; each stays collapsible.
        expanded = len(COLLAPSED.findall(new))
        new = COLLAPSED.sub("", new)
        before = render(title, "\n\n".join(old))
        after = render(title, "\n\n".join(expand(call) for call in calls))
        a, b = cells(str(before["html"])), cells(str(after["html"]))
        differ = [(x, y) for x, y in zip(a, b, strict=False) if x != y]
        shown = new
        for call in calls:
            shown = shown.replace(call, expand(call), 1)
        page_before, page_after = render(title, live), render(title, shown)
        print(f"{title}: rev {base['revid']} by {base['user']}; {len(live.encode())} -> "
              f"{len(new.encode())} bytes; include {page_before['include']} -> "
              f"{page_after['include']}; errors {page_after['errors']}, bad numbers "
              f"{page_after['bad']}; table rows {len(a)} -> {len(b)}, rows reading "
              f"differently {len(differ) + abs(len(a) - len(b))}; collapsed tables expanded {expanded}")
        for x, y in differ if "--every-row" in sys.argv else differ[:5]:
            print(f"    was {x}\n    now {y}")
        for line in list(difflib.unified_diff(live.split("\n"), new.split("\n"), lineterm="", n=0))[2:]:
            if line.startswith(("+", "@@")) or not line.startswith("-|"):
                print("   ", line[:150])
        plans[title] = (base, live, new)
    if not go:
        print("nothing written. Pass --go to write.")
        return
    w.log_in(*upload.credentials(None, None))
    if "--sandbox" in sys.argv:
        for title, (_base, _live, new) in plans.items():
            w.edit(SANDBOX + title, new, "Draft: " + title + " with its tables from the game's data")
            print(f"  wrote {SANDBOX + title}")
        return
    for title, (base, _live, new) in plans.items():
        if revision(title)["revid"] != base["revid"]:
            print(f"  skipped {title}: moved since read")
            continue
        module = re.search(r"#invoke:(\w+)", new)
        w.edit(title, new, SUMMARY.format(module=f"Module:{module[1]}" if module else "a module"))
        assert (w.read(title) or "") == new
        print(f"  wrote {title}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
