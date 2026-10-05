"""The rewrite of every Skillingbonus table, built on the live text; sends nothing.

For each page: the new text, the notes to write (by notes page), and counts.
"""
import json, pathlib, re, sys
from collections import Counter, defaultdict

here = pathlib.Path(__file__).parent
sys.path.insert(0, str(here))
from stats_map import STATS  # noqa: E402

live = json.loads((here / "live.json").read_text(encoding="utf-8"))["texts"]
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))
B, S = data["bonuses"], data["stats"]
pass2 = {(o["page"], o["table"], o["nm"]): o for o in json.loads((here / "pass2.json").read_text(encoding="utf-8"))}
check = {(o["page"], o["table"], o["nm"]): o for o in json.loads((here / "check.json").read_text(encoding="utf-8"))["rows"]}

HEAD = re.compile(r"\{\{\s*(?:[Tt]emplate:)?[Ss]killingbonus/head\s*(?:\|([^}]*))?\}\}")
SHARED = "Data:Skilling Bonus Notes"


def norm(text):
    return re.sub(r"[^a-z0-9]", "", text.replace("&#039;", "'").lower())


def parse_rows(body):
    out = []
    for chunk in re.split(r"\n\|-[^\n]*", body)[1:]:
        chunk = chunk.strip()
        if not chunk.startswith("|"):
            out.append(None)
            continue
        cells = [c.strip() for c in re.split(r"\|\|", chunk[1:])]
        if len(cells) < 3:
            cells = [c.strip() for c in re.split(r"\n\|", "\n" + chunk) if c.strip()]
        while len(cells) < 3:
            cells.append("")
        out.append((cells[0], cells[1], "||".join(cells[2:])))
    return out


import namefn as N  # noqa: E402

plans = {}
tally = Counter()
notes = defaultdict(list)
for title, text in live.items():
    if not text or title.startswith("User:") or not HEAD.search(text):
        continue
    subpage = title.startswith("Template:Skillingbonus")
    page_key = title.replace("Template:Skillingbonus/", "SB/")
    pipes = text.count("{{!}}")
    work = text
    new = work
    for m in reversed(list(HEAD.finditer(work))):
        heading = (m.group(1) or "").strip()
        ends = [i for i in (work.find("\n|}", m.end()), work.find("\n{{!}}}", m.end())) if i >= 0]
        if ends:
            stop = min(ends)
            end = stop + (3 if work.startswith("\n|}", stop) else 7)
        else:
            stop = end = len(work)
        block = work[m.start():end]
        rows = parse_rows(work[m.end():stop].replace("{{!}}", "|"))
        list_title = heading or title.split("/")[-1]
        stats = STATS.get((page_key, heading), [])
        fed = {n for s in stats for n in S[s]["bonuses"]}
        extra, wiki_only = [], []
        for cells in rows:
            if cells is None:
                continue
            nm = N.name(cells[0])
            key = (title, heading, nm)
            o = check.get(key) or {}
            chosen = o.get("bonus") if o.get("how") in ("name", "name+stat") else ""
            p2 = pass2.get(key)
            if not chosen and p2 and p2["pass2"] == "data name":
                chosen = p2["found"]
            if chosen:
                if chosen not in fed and chosen not in extra:
                    extra.append(chosen)
                tally["game row"] += 1
            elif p2 and p2["pass2"] == "system in stat" and stats:
                tally["drawn by its system"] += 1
            else:
                wiki_only.append((nm, cells))
                tally["note"] += 1
        args = [f"title={list_title}"]
        if stats:
            args.append("stat=" + ", ".join(stats))
            if heading.startswith("General ") and page_key in ("SB/Agility", "SB/Strength", "SB/Wisdom"):
                args.append("part=flat")
                fed = {n for n in fed if n not in set(S[stats[0]].get("percent", []))}
            elif heading.startswith("Percentage ") and page_key in ("SB/Agility", "SB/Strength", "SB/Wisdom"):
                args.append("part=percent")
                fed = set(S[stats[0]].get("percent", []))
        extra = [n for n in extra if n not in fed]
        if extra:
            args.append("bonuses=" + ", ".join(extra))
        if subpage:
            args.append(f"notes={SHARED}")
        call = "{{BonusModifiers|" + "|".join(args) + "}}"
        new = new[:m.start()] + call + new[end:]
        target = SHARED if subpage else f"Data:{title} Notes"
        seen = Counter()
        for nm, (name_cell, cat, desc) in wiki_only:
            seen[nm] += 1
            key_name = nm if seen[nm] == 1 else f"{nm} ({seen[nm]})"
            notes[target].append("{{TableNote|%s|%s|name=%s|system=%s|text=%s}}" % (
                list_title, key_name, name_cell, cat, desc.replace("\n", " ")))
    if pipes:
        # Inside {{#if:}} the template's pipes are its own; only the tables' {{!}} went.
        pass
    plans[title] = {"old": text, "new": new, "converted_pipes": pipes}
print(dict(tally))
print("pages", len(plans), "notes pages", {k: len(v) for k, v in notes.items()})
(here / "plan.json").write_text(json.dumps({"pages": plans, "notes": notes}, ensure_ascii=False, indent=1), encoding="utf-8")
