"""Each system's own page against the bonus list: does the page draw the bonus's
per-level value, and does it give the same value at levels 1, 10 and 100? Reads
the live pages through the API (parse); writes nothing to the wiki. The report
goes to .claude/context/state/bonus-pages-audit.md and its rows to
bonus-pages-audit.json beside this script."""
import collections, html as H, json, pathlib, re

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

wt = pathlib.Path(__file__).parents[3]
data = json.loads((wt / "generated/exported/1.22/wiki/Bonuses-data.json").read_text(encoding="utf-8"))
LEVELS = (1, 10, 100)


def value(curve: dict, level: float, form: str = "value") -> float | None:
    kind = curve.get("kind")
    level = level + float(curve.get("offset") or 0)
    per, base = float(curve.get("per") or 0), float(curve.get("base") or 0)
    x1, x2, every = float(curve.get("x1") or 0), float(curve.get("x2") or 0), float(curve.get("every") or 1)
    if kind in ("add", "addDecay"):
        out = base + per * level
    elif kind == "decay":
        out = base + x1 * level / (x2 + level)
    elif kind == "decayMulti":
        out = 1 + x1 * level / (x2 + level)
    elif kind == "intervalAdd":
        out = x1 + level // x2 if x2 else x1
    elif kind == "addRising":
        out = x1 * level + x2 * level * (level + 1) / 2
    elif kind == "cheaper":
        out = 100 * (1 - 1 / (1 + per * level / 100))
    elif kind == "power":
        out = per ** level
    elif kind == "ceil":
        out = (per or 1) * -(-level // every)
    elif kind == "double":
        out = per * level * 2 ** (level // every)
    elif kind == "charm":
        out = min(x1 + x2 * level / (50 + level), x2) + x2 * level / (900 + level)
    else:
        return None
    if form == "multi":
        return 1 + out / 100
    if form == "plusone":
        # A page that writes the multiplier as "(1 + {0.01 per level})": the curve's hundredth.
        return out / 100
    return out


def spans(row_html: str) -> list[dict]:
    out = []
    for attrs in re.findall(r'<span class="gt-per"([^>]*)>', row_html):
        found = dict(re.findall(r'data-([a-z0-9]+)="([^"]*)"', attrs))
        out.append({k: (float(v) if re.fullmatch(r"-?[\d.e+-]+", v) else H.unescape(v)) for k, v in found.items()})
    return out


def agrees(theirs: dict, form: str, ours: dict) -> bool:
    """The page's curve gives the list's value at every one of LEVELS."""
    for level in LEVELS:
        a, b = value(theirs, level, str(theirs.get("form", "value"))), value(ours, level, form)
        if a is None or b is None or abs(a - b) > 1e-6 * max(1, abs(b)):
            return False
    return True


def plain(text: str) -> str:
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", text))).strip().lower()


by_system: dict[str, list[tuple[str, dict]]] = collections.defaultdict(list)
for name, bonus in data["bonuses"].items():
    if any(key in bonus for key in ("curve", "secondCurve")) and bonus.get("page"):
        by_system[bonus["system"]].append((name, bonus))

w = Wiki(DEFAULT_API)


def pages_of(bonuses: list[tuple[str, dict]]) -> list[str]:
    """The system's link page and every page a search finds its rows on."""
    found = [bonuses[0][1]["page"]]
    names = list(dict.fromkeys((b.get("item") or n).split(" (")[0] for n, b in bonuses))
    for name in [one for one in names if len(one) > 5][:3]:
        hits = w._call({"action": "query", "list": "search", "srsearch": f'"{name}"', "srlimit": "8",
                        "formatversion": "2"})["query"]["search"]
        found += [one["title"] for one in hits if not one["title"].startswith(("Changelog", "User:", "Data:"))]
    return list(dict.fromkeys(found))[:12]


texts: dict[str, tuple[str, list[str]]] = {}
rows_out, pages_out = [], []
for system, bonuses in sorted(by_system.items()):
    page = ", ".join(pages_of(bonuses))
    text, modules = "", []
    for one_page in page.split(", "):
        if one_page not in texts:
            try:
                parsed = w._call({"action": "parse", "formatversion": "2", "page": one_page, "prop": "text|templates",
                                  "disablelimitreport": "1"}, post=True)["parse"]
                texts[one_page] = (parsed["text"], sorted({t["title"] for t in parsed.get("templates", [])
                                                         if t["title"].startswith("Module:")}))
            except Exception:  # a missing page
                texts[one_page] = ("", [])
        text += texts[one_page][0]
        modules += texts[one_page][1]
    modules = sorted(set(modules))
    # The page in units: a table row or a card (GameTable's `gt-item`).
    cuts = sorted({m.start() for m in re.finditer(r'<tr[\s>]|class="gt-item|<aside class="portable-infobox', text)} | {len(text)})
    trs = [text[a:b] for a, b in zip(cuts, cuts[1:])]
    counts = collections.Counter()
    for name, bonus in bonuses:
        base = (bonus.get("item") or name).split(" (")[0]
        key = plain(base)
        # The row by the bonus's name, or by the game's text with its marks out
        # (a page may name a row by its effect: Arcade's "Total Accuracy").
        said = plain(re.sub(r"[{}$<>@&*\[\]]|^\+", " ", bonus.get("text", "")))
        fragment = max(re.split(r"\s*[%x\d.]+\s*|\s{2,}", said), key=len, default="") if said else ""
        named = [tr for tr in trs if key and key in plain(tr)]
        worded = [tr for tr in trs if len(fragment) >= 8 and fragment in plain(tr)]
        matches = [tr for tr in named if tr in worded] or named + worded
        ours = [("value", bonus["curve"])] if "curve" in bonus else []
        if "secondCurve" in bonus:
            ours.append(("value", bonus["secondCurve"]))
        if "curve" in bonus:
            ours.append(("multi", bonus["curve"]))
            ours.append(("plusone", bonus["curve"]))
        if "dollarCurve" in bonus:
            ours.append(("value", bonus["dollarCurve"]))
        if not matches:
            status = "no row"
        else:
            theirs = [one for tr in matches for one in spans(tr)]
            if not theirs:
                status = "no per-level"
            else:
                same = any(agrees(t, form, o) for t in theirs for form, o in ours)
                status = "same" if same else "differs"
        counts[status] += 1
        theirs_seen = [one for tr in matches for one in spans(tr)][:3] if matches else []
        rows_out.append({"page": page, "system": system, "bonus": name, "status": status,
                         "ours": [o for _, o in ours][:2], "theirs": theirs_seen})
    pages_out.append({"system": system, "page": page, "modules": modules, "bonuses": len(bonuses),
                      "boxes": text.count("gtc-field"), **counts})
    print(f"{system} [{page}]: {dict(counts)}")

(pathlib.Path(__file__).parent / "bonus-pages-audit.json").write_text(
    json.dumps({"pages": pages_out, "rows": rows_out}, indent=1, ensure_ascii=False), encoding="utf-8")
