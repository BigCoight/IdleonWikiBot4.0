"""Measure every event kind in every archived build, in release order (read only).

For each of the archive's bundles, and the build's generated sections, it reads:

- the `Event_*` answers of `x._customBlock_RunCodeOfType` (the running event);
- the minigame odds string pushed into `ActorEvents_670._GenINFO`, and the
  minigame selector (`_GenINFO[213]` in 1.22);
- the minigame prize chains: every Event Point award (`OLA[310] += n`) in
  `ActorEvents_670`, with the items and balls given beside it;
- the event shop lineup literal (`"10 7 53 …".split(" ")`) and
  `NinjaInfo[39]`;
- the event box dispatch (item -> trigger -> function) in `ActorEvents_38`,
  and each trigger branch of `_customEvent_OpenEventBox`, `2`, `3`: its draw,
  its items and a hash of its text;
- the `MonsterDrops` tables named after events.

Writes OUT/editions.json and prints each kind only where it changes.

Usage: python w3_event_editions.py OUT [--root ROOT]
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0"
)
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

EVENT_KEYS = [
    "Event_Game_Name", "Event_BoxDrop", "Event_BoxDropNAME", "Event_BigPetName",
    "Event_EndedSentence", "Event_InProgSentence", "Event_SpectacularPetType",
    "Event_SpectacularPetCost",
]
OLA = r'a\.engine\.getGameAttribute\("OptionsListAccount"\)'
EP_AWARD = re.compile(OLA + r"\[310\]=Math\.round\(c\.asNumber\(" + OLA + r"\[310\]\)\+(\d+)\)")
GIVE = re.compile(r'_customBlock_GiveItem\("(\w+)",(\d+)')
OLA_ADD = re.compile(OLA + r"\[(\d+)\]=Math\.round\(c\.asNumber\(" + OLA + r"\[\1\]\)\+([\d.e]+)\)")
ODDS = re.compile(r'"((?:\d+(?:\.\d+)?%,){3,}\d+(?:\.\d+)?%)"')
SELECTOR = re.compile(
    r"this\._GenINFO\.push\((\d+)\),this\._GenINFO\.push\(0\),this\._GenINFO\.push\(0\),"
    r"this\._GenINFO\.push\(\[\]\),this\._GenINFO\[(\d+)\]\.push\(0\)"
)
LINEUP = re.compile(r'this\._GenINFO\.push\("((?:\d+ ){7,}\d+)"\.split\(" "\)\)')
DISPATCH = re.compile(
    r'"(\w+)"==""\+h\.string\(a\.engine\.getGameAttribute\("InventoryOrder"\)\[0\|this\._ItemDragID\]\)'
    r'\)\??\(?this\._TRIGGERtext="(\w+)",this\._customEvent_(OpenEventBox\d?)\(\)'
)
STATUS = re.compile(r'_customBlock_eventStatus=function\(\)\{return(.{0,400}?)\?"On":"NahOff"\}')
# The monster kill that drops the event box: the level gate before the daily
# cap, the one-in-N roll, and the item dropped.
BOX_DROP = re.compile(
    r'"On"==""\+\w\._customBlock_eventStatus\(\)(.{0,300}?)&&50>c\.asNumber\(' + OLA + r'\[29\]\)'
    r'(.{0,400}?)&&\(?\w\._customBlock_DropSomething\(("\w+"|""\+\w\._customBlock_RunCodeOfType\("Event_BoxDrop"\))'
)
BRANCH = re.compile(r'(?:else )?if\("(\w+)"==this\._TRIGGERtext\)')
ITEM = re.compile(r'DummyText2="(\w+)"')
FAMILY = re.compile(r'DummyText2=""?\+?"(\w+)"\+(?:h\.string\()?c\.randomInt\((\d+),(\d+)\)')
DRAW = re.compile(r"c\.randomFloatBetween\(([\d.]+),([\d.]+)\)")


def label_of(directory: str) -> str:
    return next(Path(ROOT, "archive", directory).glob("*.md")).stem


def release_key(label: str) -> tuple[int, str]:
    m = re.fullmatch(r"1\.(\d\d)([a-z]?)", label)
    assert m, label
    return int(m.group(1)), m.group(2)


def actor_span(s: str, name: str) -> tuple[int, int]:
    # The registry's variable name changes between builds (`z`, `A`).
    start = re.search(r'\w\["scripts\.%s"\]=' % name, s).start()
    # A class's methods are defined after its registration, up to the next one.
    nxt = re.compile(r'\w\["scripts\.\w+"\]=').search(s, start + 20)
    return start, nxt.start() if nxt else len(s)


def function_body(s: str, name: str) -> str:
    start = s.index(f"{name}:function(")
    nxt = re.compile(r",_(?:customEvent|event)_\w+:function\(").search(s, start + len(name) + 10)
    return s[start: nxt.start() if nxt else start + 200000]


def minigame_rows(s: str, lo: int, hi: int) -> list[dict]:
    region = s[lo:hi]
    awards = list(EP_AWARD.finditer(region))
    rows = []
    for n, m in enumerate(awards):
        end = awards[n + 1].start() if n + 1 < len(awards) else m.end() + 600
        # A prize is what is given between this award and the next branch.
        tail = region[m.start(): min(end, m.end() + 700)]
        cut = re.search(r"\):\d+(?:<=|==)|\):\(this\._DN4=|\):\d+==this\._GenINFO", tail)
        tail = tail[: cut.start()] if cut else tail
        before = region[max(0, m.start() - 220): m.start()]
        cond = re.findall(r"(\d+(?:\.\d+)?)(<=|==)(c\.asNumber\(this\._GenINFO\[\d+\]\)|this\._GenINFO\[\d+\](?:\.length)?|Math\.ceil\(i\._DN3\*i\._DN4\))", before)
        rows.append({
            "offset": lo + m.start(),
            "event_points": int(m.group(1)),
            "adds": [(int(k), v) for k, v in OLA_ADD.findall(tail) if k != "310"],
            "items": GIVE.findall(tail),
            "condition": cond[-1] if cond else None,
        })
    return rows


LITERAL = re.compile(r'"[^"]*"|(?<![\w.])\d+(?:\.\d+)?(?:e\d+)?(?![\w.])')


def literals(seg: str) -> list[str]:
    """The string and number literals of a branch, in order: its contents
    without the minifier's names."""
    return LITERAL.findall(seg)


def box_branches(s: str) -> dict[str, dict]:
    """Each trigger's branch in the three open functions.

    A branch opens where a trigger test follows `if(`, `}`, `;`, `,` or `:`;
    `"A"==this._TRIGGERtext||"B"==this._TRIGGERtext` opens one branch for
    both. A test that only overwrites the item (`"B"==this._TRIGGERtext&&(…
    DummyText2=…)`) and the repeat of a test just inside its own branch are
    part of the branch they sit in.
    """
    out: dict[str, dict] = {}
    test = re.compile(r'"(\w+)"==this\._TRIGGERtext')
    for fn in ("_customEvent_OpenEventBox", "_customEvent_OpenEventBox2", "_customEvent_OpenEventBox3"):
        try:
            body = function_body(s, fn)
        except ValueError:
            continue
        starts: list[tuple[int, str]] = []
        for m in test.finditer(body):
            before = body[max(0, m.start() - 4): m.start()]
            after = body[m.end(): m.end() + 45]
            if before.endswith("||"):
                starts[-1] = (starts[-1][0], starts[-1][1] + "|" + m.group(1))
                continue
            if after.startswith("&&(a.engine.gameAttributes.h.DummyText2="):
                continue
            if starts and m.start() - starts[-1][0] < 160 and m.group(1) in starts[-1][1].split("|"):
                continue
            starts.append((m.start(), m.group(1)))
        for n, (at, name) in enumerate(starts):
            seg = body[at: starts[n + 1][0] if n + 1 < len(starts) else len(body)]
            if name in out:
                name = f"{name}#{fn[-1]}"
            out[name] = {
                "function": fn.replace("_customEvent_", ""),
                "sha1": hashlib.sha1(" ".join(literals(seg)).encode()).hexdigest()[:12],
                "literals": literals(seg),
                "length": len(seg),
                "draw": DRAW.findall(seg)[:2],
                "items": sorted(set(ITEM.findall(seg))),
                "families": sorted(set(FAMILY.findall(seg))),
            }
    return out


def section(label: str, name: str):
    path = Path(ROOT, "generated", "sections", label, f"{name}.json")
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("data", data) if isinstance(data, dict) and "data" in data else data


def main() -> None:
    index = json.loads(Path(ROOT, "archive", "index.json").read_text(encoding="utf-8"))["versions"]
    builds = sorted(((label_of(v["directory"]), v["directory"]) for v in index), key=lambda x: release_key(x[0]))
    result = {}
    for label, directory in builds:
        s = gzip.open(Path(ROOT, "archive", "bundles", f"{directory}.js.gz")).read().decode("utf-8")
        lo, hi = actor_span(s, "ActorEvents_670")
        events = {}
        for key in EVENT_KEYS:
            m = re.search(r'"%s"==e(?:\|\|"\w+"==e)?\)return"([^"]*)"' % key, s)
            events[key] = m.group(1) if m else None
        sel = SELECTOR.search(s, lo, hi)
        status = STATUS.search(s)
        drop = BOX_DROP.search(s)
        ninja = section(label, "NinjaInfo")
        drops = section(label, "MonsterDrops") or {}
        result[label] = {
            "directory": directory,
            "events": events,
            "status": status.group(1) if status else None,
            "box_drop": [re.sub(r"[a-z]\._", "_", g) for g in drop.groups()] if drop else None,
            "odds": [(m.start(), m.group(1)) for m in ODDS.finditer(s, lo, hi)],
            "selector": (int(sel.group(1)), int(sel.group(2)) - 3) if sel else None,
            "lineup": [m.group(1) for m in LINEUP.finditer(s, lo, hi)],
            "minigame": minigame_rows(s, lo, hi),
            "dispatch": DISPATCH.findall(s),
            "boxes": box_branches(s),
            "shop": ninja[39] if isinstance(ninja, list) and len(ninja) > 39 else None,
            "drops": {k: v for k, v in drops.items() if re.search(r"event", k, re.I)} if isinstance(drops, dict) else {},
        }
        print(label, "read", flush=True)
    (OUT / "editions.json").write_text(json.dumps(result, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
