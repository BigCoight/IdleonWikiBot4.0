"""Move the Rift's mastery tables onto {{SkillMasteryTable}}, keeping every note.

On each article the typed mastery tables are replaced and nothing else is
touched, apart from one comment added at the top of the page naming the notes
page (decision 293):

    Skill Mastery table (Total Level Req / Bonus)   -> {{SkillMasteryTable|<skill>}}
    Construct Mastery table                          -> {{SkillMasteryTable|Construct}}
    Sneak Mastery table (Bonus Per Mastery)          -> {{SkillMasteryTable|Sneak}}
    The Rift's grid of every skill                   -> {{SkillMasteryTable|all}}

A page is refused, and left as it is, if a removed table holds a Cargo store
call, if the page's store calls differ in number before and after, if building
the result a second time changes it, or if a removed cell's text is neither
drawn by the new table nor listed in EXPECTED_CHANGES.

    python .claude/scratch/skill_mastery_migrate.py DRAWN.json          dry run; diffs under .claude/scratch/skill_mastery_diffs/
    python .claude/scratch/skill_mastery_migrate.py DRAWN.json --go     write

DRAWN.json maps each first argument (Mining, Construct, Sneak, all, ...) to the
wikitext the module draws for it, as the draft run renders it.
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = ("Skill Mastery tables drawn from game data: {{SkillMasteryTable}} "
           "(Module:SkillMastery); editors' notes kept on Data:Skill Mastery Notes")
DIFFS = ROOT / ".claude" / "scratch" / "skill_mastery_diffs"
STORES = re.compile(r"\{\{\s*(Sources/datarow|ItemWrittenSourceStore|\w+Store\b|#cargo_store)", re.I)
COMMENT = ("<!-- The mastery tables on this page are drawn from game data by "
           "Module:SkillMastery. Notes on their lines are kept on "
           "[[Data:Skill Mastery Notes]]; that page says how to add one. -->\n")

#: The skill each article's own table names, where it is not the title.
SKILL = {"Choppin": "Chopping"}

ARTICLES = [
    "Alchemy", "Breeding", "Catching", "Choppin", "Construction", "Cooking", "Divinity",
    "Farming", "Fishing", "Gaming", "Laboratory", "Mining", "Research", "Sailing",
    "Smithing", "Sneaking", "Spelunking", "Summoning", "The Rift", "Trapping", "Worship",
]

#: Removed text the new tables do not draw, each with where the difference is
#: recorded. A removed cell outside this list refuses its page.
EXPECTED_CHANGES = {
    # The game's figure replaces the page's (the report lists it).
    "+10% forge ore capacity": "Smithing 200: the game and The Rift say +25%",
    "+30% drop rarity": "Sneak I: the game says +30% DROP RATE",
    "+100 max lv for talent library": "Construct 1000: the game adds 'in Construction'",
    "haha yea there's no bonus here yet": "Sneak VI-VIII: the game ends the line with a full stop",
    "+25% spelunking exp gain": "Spelunking 150: the game says +25% SPELUNKING EXP",
    "+30% research efficiency": "Research 200 on The Rift: the Research page's +10% is kept (question to the maintainer)",
}


def norm(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = re.sub(r"'''?|\[\[File:[^\]]*\]\]", "", text)
    text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\(''p''\)|\(p\)", "", text.lower())
    text = re.sub(r"\blv\s*[\d,.]+ ?k?:", "", text)
    text = text.replace("spd", "speed").replace("lvl", "lv").replace("level", "lv")
    text = re.sub(r"\btot\b", "total", text).replace("liquid capacity", "liquid cap")
    text = text.replace("1.5x", "1.50x")
    return re.sub(r"\s+", " ", text).strip(" .*")


def spans(text: str) -> list[tuple[int, int]]:
    """Every `{|` ... `|}` table at any depth, as (start, end past `|}`), by start."""
    found, opened = [], []
    for m in re.finditer(r"(?m)^(\{\||\|\})", text):
        if m.group(1) == "{|":
            opened.append(m.start())
        elif opened:
            found.append((opened.pop(), m.end()))
    return sorted(found)


def innermost(text: str, title: str) -> list[tuple[int, int, str]]:
    """The mastery tables to replace: a table holding another mastery table is not one."""
    tagged = [(s, e, which(title, text, s, e)) for s, e in spans(text)]
    tagged = [t for t in tagged if t[2] is not None]
    return [t for t in tagged
            if not any(o is not t and t[0] <= o[0] and o[1] <= t[1] for o in tagged)]


def heading_before(text: str, at: int) -> str:
    heads = re.findall(r"^=+\s*(.*?)\s*=+\s*$", text[:at], re.M)
    return heads[-1] if heads else ""


def which(title: str, text: str, s: int, e: int) -> str | None:
    """The first argument that draws this table, or None if it is not one."""
    table = text[s:e]
    if "Bonus For Account's Skill Lv" in table:
        return "all"
    if "Sneaking Skill Bonus" in table and "Bonus Per Mastery" in table:
        return "Sneak"
    if "Total Level Req" in table and "List of Bonuses" in table:
        if heading_before(text, s).lower().startswith("construct mastery"):
            return "Construct"
        return SKILL.get(title, title)
    return None


def cells(table: str) -> list[str]:
    """A table's data cells as text, each bullet of a grid cell on its own."""
    out = []
    for line in table.split("\n"):
        if line.startswith(("{|", "|}", "|-", "|+", "!")):
            continue
        body = line[1:] if line.startswith("|") else line
        for cell in body.split("||"):
            cell = cell.split("|", 1)[-1] if re.match(r"^\s*(rowspan|colspan|style)", cell) else cell
            cell = cell.lstrip("*").strip()
            if cell and not re.fullmatch(r"\d+|[IVX]+", cell):
                out.append(cell)
    return out


def build(title: str, text: str, drawn: dict[str, str]) -> tuple[str, list[str], list[str]]:
    """The migrated text, the removed cells not drawn, and why a page is refused."""
    refusals: list[str] = []
    changed: list[str] = []
    out = text
    for s, e, arg in reversed(innermost(text, title)):
        table = text[s:e]
        if STORES.search(table):
            refusals.append(f"{arg}: the table holds a store call")
            continue
        new_text = norm(drawn[arg])
        for cell in cells(table):
            n = norm(cell)
            if n and n not in new_text:
                if n in EXPECTED_CHANGES:
                    changed.append(f"{arg}: {cell!r} -> {EXPECTED_CHANGES[n]}")
                else:
                    refusals.append(f"{arg}: removed cell not drawn: {cell!r}")
        call = f"{{{{SkillMasteryTable|{arg}"
        if "mw-collapsed" in table.split("\n", 1)[0]:
            call += "|collapsed=yes"
        out = out[:s] + call + "}}" + out[e:]
    if out != text and not out.startswith(COMMENT):
        out = COMMENT + out
    if len(STORES.findall(out)) != len(STORES.findall(text)):
        refusals.append("store calls differ before and after")
    return out, changed, refusals


def main() -> None:
    drawn_path = pathlib.Path(sys.argv[1])
    go = "--go" in sys.argv
    drawn = {k: v["wikitext"] for k, v in json.loads(drawn_path.read_text(encoding="utf-8")).items()}
    w = Wiki(DEFAULT_API)
    DIFFS.mkdir(parents=True, exist_ok=True)

    def revision(title: str) -> dict[str, object]:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids|user|timestamp", "rvlimit": "1"})
        return next(iter(got["query"]["pages"].values()))["revisions"][0]

    if go:
        w.log_in(*upload.credentials(None, None))
    written = refused = 0
    for title in ARTICLES:
        base = revision(title)
        live = w.read(title) or ""
        new, changed, refusals = build(title, live, drawn)
        again, _, _ = build(title, new, drawn)
        if again != new:
            refusals.append("not idempotent")
        tables = len(re.findall(r"\{\{SkillMasteryTable\|", new)) - len(re.findall(r"\{\{SkillMasteryTable\|", live))
        diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), title, title + " (new)"))
        (DIFFS / (title.replace("/", "_").replace(" ", "_") + ".diff")).write_text(diff, encoding="utf-8")
        print(f"{title:13} rev {base['revid']} by {base['user']:16} tables {tables} "
              f"bytes {len(live)}->{len(new)} stores {len(STORES.findall(live))}->{len(STORES.findall(new))}")
        for one in changed:
            print("    changed  " + one)
        for one in refusals:
            print("    REFUSED  " + one)
        if refusals or not go or new == live:
            refused += bool(refusals)
            continue
        if revision(title)["revid"] != base["revid"]:
            print("    REFUSED  the page moved since it was read")
            refused += 1
            continue
        w.edit(title, new, SUMMARY)
        written += 1
    print(f"written {written}, refused {refused}, dry run {not go}")


if __name__ == "__main__":
    main()
