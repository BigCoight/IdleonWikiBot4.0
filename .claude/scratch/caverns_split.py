"""Split The Caverns into nine subpages and a hub, keeping every word.

Each level-2 section moves to its own subpage verbatim, heading included, so its
anchor resolves there too. The hub keeps the introduction, the level-1
sections, each level-2 heading with its opening paragraph and a
`{{MainArticle}}` line, and `=Hole Bonuses=`. Two substitutions are made and
nothing else:

- `{{PAGENAME}}` in moved text becomes `{{BASEPAGENAME}}`, which is `The Caverns`
  on a subpage;
- a link to `The Caverns#<anchor>` whose content moved names the subpage
  instead. The anchor text is kept as written, resolving or not.

Refused: a section heading missing or found twice, a subpage title already
taken, a store call anywhere in the page, text that does not reassemble into
the live page once the substitutions are undone, or a build that changes when
run on its own output.

    python scratch/caverns_split.py                  dry run: drafts, renders, link counts
    python scratch/caverns_split.py --sandbox --go   write the drafts under the sandbox
    python scratch/caverns_split.py --go             write the subpages, the hub, the links
"""

from __future__ import annotations

import html
import json
import pathlib
import re
import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HUB = "The Caverns"
SANDBOX = "User:BigCoight/sandbox/"
DRAFTS = pathlib.Path("scratch/caverns_drafts")
SUMMARY_SUB = "Section of The Caverns moved to its own page, word for word"
SUMMARY_HUB = "Sections moved to subpages (The Caverns/...), headings and openings kept here"
SUMMARY_LINK = "Link to a section of The Caverns points at the subpage that now holds it"

#: Level-2 heading -> subpage. The level-1 headings stay on the hub.
SECTIONS = {
    "==Polonai, Explorer of the Hole==": "Polonai",
    "==Kaipu, Engineer of Schematics==": "Kaipu",
    "==Cosmo, Conjuror of bonuses==": "Cosmo",
    "==Minau, Taker of Measurements==": "Minau",
    "==Bolaia, Student of Cavern Lore==": "Bolaia",
    "==Shallow Caverns==": "Shallow Caverns",
    "==Glowshroom Tunnels==": "Glowshroom Tunnels",
    "==Underground Overgrowth==": "Underground Overgrowth",
    "==Sentinel Passages==": "Sentinel Passages",
}
LEVEL_ONE = ("=Camp=", "=The Caverns=", "=Hole Bonuses=")
#: A villager's first name -> their subpage.
VILLAGERS = {page.casefold(): page for heading, page in SECTIONS.items() if "," in heading}
#: Anchors the hub keeps.
HUB_ANCHORS = {"camp", "the caverns", "hole bonuses"}
#: The hub is in these only through InfoCavern, which moves with the biomes.
HUB_CATEGORIES = "[[Category:Caverns]][[Category:The Caverns]]"
#: Where an opening paragraph ends.
OPENING_ENDS = ("{|", "<tabber", "=", "{{Info")
STORE = re.compile(r"\{\{\s*(\w+Store|AutolinkTerm|#cargo_store)", re.I)
#: A link target naming a section of the hub: the title as written, and the anchor.
LINK = re.compile(r"(The[ _]Caverns)#([^|\]}\n]*)")

w = Wiki(DEFAULT_API)


def split(live: str) -> tuple[list[str], dict[str, str]]:
    """The hub's own blocks in order, and each subpage's text, verbatim."""
    lines = live.split("\n")
    marks = [at for at, line in enumerate(lines) if line.strip() in SECTIONS or line.strip() in LEVEL_ONE]
    found = [lines[at].strip() for at in marks]
    for heading in [*SECTIONS, *LEVEL_ONE]:
        if found.count(heading) != 1:
            raise SystemExit(f"{heading!r} found {found.count(heading)} times")
    blocks = ["\n".join(lines[: marks[0]])]
    subpages: dict[str, str] = {}
    for start, end in zip(marks, [*marks[1:], len(lines)], strict=True):
        text = "\n".join(lines[start:end])
        heading = lines[start].strip()
        if heading in SECTIONS:
            subpages[SECTIONS[heading]] = text
            blocks.append(text)
        else:
            blocks.append(text)
    return blocks, subpages


def plain(heading: str) -> str:
    """A heading's anchor text: file links dropped, `=` and spaces trimmed."""
    text = re.sub(r"\[\[File:[^\]]*\]\]", "", heading).strip("= \t")
    return " ".join(text.split()).casefold()


def anchors_of(subpages: dict[str, str]) -> dict[str, str]:
    """Every heading and tab label on a subpage -> that subpage."""
    where: dict[str, str] = {}
    for name, text in subpages.items():
        for line in text.split("\n"):
            if line.startswith("="):
                where[plain(line)] = name
            tab = re.match(r"^(?:<tabber>|\|-\|)\s*([^=]+?)\s*=\s*$", line)
            if tab:
                where[tab[1].casefold()] = name
    return where


def target(fragment: str, where: dict[str, str]) -> str | None:
    """The subpage an anchor's content is on, or None if it stays on the hub."""
    name = re.sub(r"^tabber-(tabpanel-)?", "", fragment.strip())
    name = re.sub(r"-\d+$", "", name) if fragment.startswith("tabber-tabpanel-") else name
    name = " ".join(name.replace("_", " ").split()).casefold()
    if name in HUB_ANCHORS:
        return None
    if name in where:
        return where[name]
    # An anchor that resolves nowhere still names a villager: `Bolaia the Cavern
    # Scholar`, `tabber-tabpanel-Polonai`.
    first = name.split(" ")[0].rstrip(",")
    if first in VILLAGERS:
        return VILLAGERS[first]
    raise SystemExit(f"no page for anchor {fragment!r}")


def retarget(text: str, where: dict[str, str]) -> tuple[str, int]:
    """The text with every link to moved content naming its subpage, and how many."""
    count = 0

    def one(m: re.Match[str]) -> str:
        nonlocal count
        page = target(html.unescape(m[2]), where)
        if page is None:
            return m[0]
        count += 1
        return f"{HUB}/{page}#{m[2]}"

    return LINK.sub(one, text), count


def opening(section: str) -> str:
    """A section's heading and its first paragraph."""
    lines = section.split("\n")
    kept = [lines[0]]
    for line in lines[1:]:
        if not line.strip() or line.lstrip().startswith(OPENING_ENDS):
            break
        kept.append(line)
    return "\n".join(kept)


def build(live: str) -> tuple[str, dict[str, str], dict[str, str]]:
    """The hub, the subpages by title, and the anchor map."""
    if STORE.search(live):
        raise SystemExit("a store call is on the page")
    blocks, sections = split(live)
    where = anchors_of(sections)
    subpages = {}
    for name, text in sections.items():
        moved = text.replace("{{PAGENAME}}", "{{BASEPAGENAME}}")
        subpages[f"{HUB}/{name}"] = retarget(moved, where)[0].rstrip("\n") + "\n"
    hub_parts = []
    for block in blocks:
        heading = block.split("\n")[0].strip()
        if heading in SECTIONS:
            name = SECTIONS[heading]
            label = heading.strip("= ")
            hub_parts.append(f"{opening(block)}\n{{{{MainArticle|{HUB}/{name}|{label}}}}}\n")
        else:
            hub_parts.append(block)
    hub = "\n".join(hub_parts).rstrip("\n") + "\n" + HUB_CATEGORIES + "\n"
    return retarget(hub, where)[0], subpages, where


def undo(text: str) -> str:
    """Text with both substitutions reversed, for comparing with the live page."""
    text = text.replace("{{BASEPAGENAME}}", "{{PAGENAME}}")
    return re.sub(re.escape(HUB) + r"/[^#|\]}\n]+#", "The_Caverns#", text)


def check(live: str, hub: str, subpages: dict[str, str]) -> None:
    """Refuse unless every line of the live page is carried, in order."""
    blocks, sections = split(live)
    for name, text in sections.items():
        carried = undo(subpages[f"{HUB}/{name}"]).rstrip("\n")
        if carried != undo(text).rstrip("\n").replace("The Caverns#", "The_Caverns#"):
            raise SystemExit(f"{name}: not carried word for word")
    for block in blocks:
        if block.split("\n")[0].strip() in SECTIONS:
            continue
        if undo(block).replace("The Caverns#", "The_Caverns#") not in undo(hub).replace("The Caverns#", "The_Caverns#"):
            raise SystemExit(f"hub block not kept: {block[:60]!r}")
    again_hub, again_sub, _ = build(live)
    if (again_hub, again_sub) != (hub, subpages):
        raise SystemExit("building twice gives a different result")


def render(title: str, text: str) -> dict[str, object]:
    """Errors, include size and ids of a draft rendered as `title`."""
    got = w._call({"action": "parse", "format": "json", "title": title, "text": text,
                   "contentmodel": "wikitext", "prop": "text|limitreportdata|categories"}, post=True)
    body = got["parse"]["text"]["*"]
    limits = {d["name"]: d.get("0") for d in got["parse"]["limitreportdata"]}
    return {
        "errors": body.count('class="error') + body.count("scribunto-error"),
        "bad": body.count("BAD NUMBER") + body.count("1 in INF"),
        "include": limits.get("limitreport-postexpandincludesize"),
        "ids": set(re.findall(r'id="([^"]+)"', body)),
        "categories": [c["*"] for c in got["parse"]["categories"]],
    }


def linking_pages() -> dict[str, str]:
    """Every page whose text names an anchor of the hub, with that text."""
    titles: set[str] = set()
    keep: dict[str, str] = {}
    while True:
        got = w._call({"action": "query", "format": "json", "list": "backlinks", "bltitle": HUB,
                       "bllimit": "500", "blredirect": "1", **keep})
        for one in got["query"]["backlinks"]:
            titles.add(one["title"])
            titles.update(x["title"] for x in one.get("redirlinks", []))
        if "continue" not in got:
            break
        keep = got["continue"]
    titles.discard(HUB)
    ordered, texts = sorted(titles), {}
    for at in range(0, len(ordered), 50):
        texts.update(w.read_many(ordered[at : at + 50]))
    return {t: x for t, x in texts.items() if x and LINK.search(x)}


def resolving(pages: dict[str, str], ids: dict[str, set[str]]) -> tuple[int, int]:
    """How many anchor links in `pages` land on an id of the page they name."""
    good = total = 0
    for text in pages.values():
        for m in re.finditer(r"(The[ _]Caverns(?:/[^#|\]}\n]+)?)#([^|\]}\n]*)", text):
            page = m[1].replace("_", " ")
            total += 1
            good += html.unescape(m[2]).strip().replace(" ", "_") in ids.get(page, set())
    return good, total


def revision(title: str) -> dict[str, object] | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else None


def main() -> None:
    go, sandbox = "--go" in sys.argv, "--sandbox" in sys.argv
    base = revision(HUB)
    assert base is not None
    live = w.read(HUB) or ""
    hub, subpages, where = build(live)
    check(live, hub, subpages)
    for title in subpages:
        if revision(title) is not None:
            raise SystemExit(f"{title} already exists")
    DRAFTS.mkdir(parents=True, exist_ok=True)
    for title, text in {HUB: hub, **subpages}.items():
        (DRAFTS / (title.replace("/", "__") + ".wiki")).write_text(text, "utf-8", newline="\n")

    before = render(HUB, live)
    after = {title: render(title, text) for title, text in {HUB: hub, **subpages}.items()}
    print(f"{HUB}: rev {base['revid']} by {base['user']}, {len(live.encode())} bytes, "
          f"include {before['include']}, errors {before['errors']}")
    for title, got in after.items():
        text = hub if title == HUB else subpages[title]
        print(f"  {title}: {len(text.encode())} bytes, include {got['include']}, "
              f"errors {got['errors']}, bad numbers {got['bad']}, categories {got['categories']}")
    calls = lambda text: len(re.findall(r"\{\{", text))  # noqa: E731
    print(f"template calls: live {calls(live)}, after {sum(calls(t) for t in [hub, *subpages.values()])} "
          f"(openings copied to the hub and nine MainArticle lines add to it)")
    print(f"store calls: live {len(STORE.findall(live))}, after "
          f"{sum(len(STORE.findall(t)) for t in [hub, *subpages.values()])}")

    pages = linking_pages()
    pages_after = {t: retarget(x, where)[0] for t, x in pages.items()}
    ids_before = {HUB: before["ids"]}
    ids_after = {t: got["ids"] for t, got in after.items()}
    own_before, own_total = resolving({HUB: live}, ids_before)
    own_after, own_total_after = resolving({HUB: hub, **subpages}, ids_after)
    print(f"links from other pages: {len(pages)} pages; resolving before "
          f"{resolving(pages, ids_before)}, after {resolving(pages_after, ids_after)} (good, total)")
    print(f"links on the page itself: before {own_before}/{own_total}, after {own_after}/{own_total_after}")
    for title, text in pages.items():
        n = retarget(text, where)[1]
        print(f"    {title}: {n} link(s) retargeted")
    (DRAFTS / "links.json").write_text(json.dumps(pages_after, indent=1, ensure_ascii=False), "utf-8")
    if not go:
        print("nothing written. --sandbox --go writes the drafts under the sandbox; --go writes the pages.")
        return

    w.log_in(*upload.credentials(None, None))
    if sandbox:
        # A sandbox page is not filed: the hub's categories stay off its copy.
        for title, text in {HUB: hub.replace(HUB_CATEGORIES + "\n", ""), **subpages}.items():
            if "--only-hub" in sys.argv and title != HUB:
                continue
            w.edit(SANDBOX + title, text, "Draft of the split of The Caverns")
            print(f"  wrote {SANDBOX + title}")
        return
    for title, text in subpages.items():
        if revision(title) is not None:
            raise SystemExit(f"{title} appeared")
        w.edit(title, text, SUMMARY_SUB)
        print(f"  created {title}")
        time.sleep(0.5)
    if revision(HUB)["revid"] != base["revid"]:  # type: ignore[index]
        raise SystemExit(f"{HUB} moved; the subpages are written, the hub is not")
    w.edit(HUB, hub, SUMMARY_HUB)
    print(f"  wrote {HUB}")
    local = {p["title"]: p["file"] for p in json.loads(pathlib.Path("wiki/_pages.json").read_text("utf-8"))}
    for title, text in pages_after.items():
        if text == pages[title]:
            continue
        now = w.read(title) or ""
        if now != pages[title]:
            print(f"  skipped {title}: changed since read")
            continue
        w.edit(title, text, SUMMARY_LINK)
        print(f"  retargeted {title}")
        if title in local:
            path = pathlib.Path("wiki", local[title])
            assert path.read_text("utf-8").rstrip("\n") == now.rstrip("\n"), f"{path} is not the live page"
            path.write_text(w.read(title) or "", "utf-8", newline="\n")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
