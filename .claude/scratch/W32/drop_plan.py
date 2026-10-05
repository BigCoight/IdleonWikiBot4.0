"""Drop Rate's five tables as Drop Rate lists cut by each section's systems; sends nothing."""
import json, pathlib, re, sys

here = pathlib.Path(__file__).parent
sys.path.insert(0, str(here))
import namefn as N  # noqa: E402

live = json.loads((here / "live.json").read_text(encoding="utf-8"))["texts"]["Drop Rate"]
data = json.loads((here / "Bonuses-data.json").read_text(encoding="utf-8"))
B, S = data["bonuses"], data["stats"]
DR = S["Drop Rate"]["bonuses"]

EQUIPMENT = ["Helmets", "Shirts", "Pants", "Shoes", "Pendants", "Rings", "Capes", "Tools", "Premium Hats",
             "Nametags", "Keychains", "Items"]
SECTIONS = {
    "Alchemy": ["Alchemy Bubbles", "Sigils"],
    "Talents": ["Talents"],
    "Laboratory": ["Laboratory", "Lab Chips", "Lab Jewels"],
    "Equipment": EQUIPMENT,
}
ELSEWHERE = [s for one in SECTIONS.values() for s in one] + ["Cards", "Card Sets", "Obols"]


def norm(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


by_base = {}
for name, b in B.items():
    by_base.setdefault(norm(b.get("item", name)), []).append(name)


def find(nm):
    for one in (nm, re.sub(r"\s+Sigil$", "", nm)):
        hits = [n for n in by_base.get(norm(one), []) if n in DR] or by_base.get(norm(one), [])
        if len(hits) == 1 or (hits and hits[0] in DR):
            return hits[0]
    return ""


tables = []  # (start, end, section)
for m in re.finditer(r"\{\{Skillingbonus/head\}\}|\{\|[^\n]*", live):
    start = m.start()
    end = live.index("\n|}", start) + 3
    before = live[:start]
    section = re.findall(r"^==\s*([^=]+?)\s*==\s*$", before, re.M)[-1]
    if section in ("Alchemy", "Talents", "Laboratory", "Equipment", "Misc"):
        tables.append((start, end, section))

notes, new = [], live
for start, end, section in reversed(tables):
    block = live[start:end]
    title = f"Drop Rate: {section}"
    if section == "Misc":
        args = [f"title={title}", "stat=Drop Rate", "except=" + ", ".join(ELSEWHERE)]
    else:
        args = [f"title={title}", "stat=Drop Rate", "system=" + ", ".join(SECTIONS[section])]
    rows = re.split(r"\n\|-[^\n]*", block)[1:]
    for chunk in rows:
        chunk = chunk.strip()
        if not chunk.startswith("|") or chunk.startswith("|+") or chunk.startswith("|}"):
            continue
        cells = [c.strip() for c in re.split(r"\|\||\n\|", chunk.lstrip("|")) if c.strip() and c.strip() != "}"]
        if any("colspan" in c for c in cells):
            continue
        cells = [re.sub(r'^rowspan="\d+"\|', "", c) for c in cells]
        name_cell = next((c for c in cells if "[[File:" in c or "{{" in c),
                         next((c for c in cells if "[[" in c), cells[0] if cells else ""))
        nm = N.name(name_cell)
        chosen = find(nm)
        remark = cells[2] if section == "Equipment" and len(cells) > 2 else ""
        if chosen:
            if remark:
                notes.append("{{TableNote|%s|%s|note=%s}}" % (title, chosen, remark))
            continue
        text = cells[-1] if len(cells) > 1 else ""
        notes.append("{{TableNote|%s|%s|name=%s|text=%s%s}}" % (
            title, nm, name_cell, text, f"|note={remark}" if remark else ""))
    new = new[:start] + "{{BonusModifiers|" + "|".join(args) + "}}" + new[end:]

(here / "drop_plan.json").write_text(json.dumps({"new": new, "notes": notes}, ensure_ascii=False, indent=1),
                                     encoding="utf-8")
print(len(notes), "notes")
for one in notes:
    print(" ", one[:150])
for section in list(SECTIONS) + ["Misc"]:
    i = new.find(f"title=Drop Rate: {section}")
    print(new[i - 20:i + 200].replace("\n", " "))
