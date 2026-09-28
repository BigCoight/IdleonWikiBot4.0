"""Move the task board's typed tables onto Module:Tasks.

On each Tasks world page:

    {{Tasks/head|<task>}} ... |}           -> {{#invoke:Tasks|task|world=<w>|position=<p>|caption=<task>}}
    {{Tasks/head|Daily Tasks}} ... |}      -> {{#invoke:Tasks|dailies|world=<w>|caption=Daily Tasks}}
    {{Meritshop/head|Merit Shop}} ... |}   -> {{#invoke:Tasks|shop|world=<w>|caption=Merit Shop}}

and {{TableNotes|Tasks}} at the top of the page. A head naming one of the
game's daily tasks (Smolderin' Plateau's "Nope") is the world's dailies.

On Tasks/Unlocks: each tab's {{Taskunlocks/head}} ... |} becomes
{{#invoke:Tasks|unlocks|set=<n>}} (its caption kept), and the two typed tables
become {{#invoke:Tasks|tabs}} and {{#invoke:Tasks|trophies}}.

A page is refused if a replaced block holds anything but row calls, if its store
calls differ in number before and after, if a second build changes it, or if a
note line rebuilt from the live pages (`tasks_notes_build.py`) is not on
Data:Tasks Notes as saved.

    python .claude/scratch/tasks_migrate.py DATA.json          dry run; diffs under .claude/scratch/tasks_diffs/
    python .claude/scratch/tasks_migrate.py DATA.json --go     write
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from skill_mastery_migrate import STORES  # noqa: E402
from tasks_notes_build import WORLDS, calls, closest, key  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "Task board tables drawn from game data (Module:Tasks); editors' notes kept on Data:Tasks Notes"
DIFFS = ROOT / ".claude" / "scratch" / "tasks_diffs"
NOTES = "Data:Tasks Notes"
BOX = "{{TableNotes|Tasks}}\n"
ORDINALS = ["First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh"]


def block_end(text: str, after: int) -> int:
    """The index just past the `|}` closing the table a head call opens."""
    close = text.find("\n|}", after)
    return close + 3


def only_rows(body: str, row: str) -> bool:
    """Whether a table body holds nothing but calls to `row` and blank space."""
    rest = body
    for s, e, _ in reversed(calls(body, row)):
        rest = rest[:s] + rest[e:]
    return rest.strip() == ""


def world_page(text: str, world: dict) -> tuple[str, list[str]]:
    refusals: list[str] = []
    edits: list[tuple[int, int, str]] = []
    dailies = {key(daily["name"]): daily for daily in world["dailies"]}
    used_positions: set[int] = set()
    for s, e, args in calls(text, "Tasks/head"):
        name = args[0].strip()
        end = block_end(text, e)
        if not only_rows(text[e:end - 2], "Tasks/row"):
            refusals.append(f"{name}: the table holds more than row calls")
            continue
        n = world["world"]
        if name == "Daily Tasks" or key(name) in dailies:
            edits.append((s, end, f"{{{{#invoke:Tasks|dailies|world={n}|caption={name}}}}}"))
            continue
        # Two tasks may share a name (Shimmerfin Deep's two "Undisclosed Task"):
        # a head takes the first task of its name not yet taken.
        task = next((t for t in world["tasks"]
                     if key(t["name"]) == key(name) and t["position"] not in used_positions), None)
        if task is None:
            first = calls(text[e:end], "Tasks/row")
            text_arg = first[0][2][1] if first and len(first[0][2]) > 1 else ""
            free = {key(t["name"]): t for t in world["tasks"] if t["position"] not in used_positions}
            task = closest(name, text_arg, free, [])
        if task is None:
            refusals.append(f"{name}: no game task pairs with it")
            continue
        used_positions.add(task["position"])
        edits.append((s, end, f"{{{{#invoke:Tasks|task|world={n}|position={task['position']}|caption={name}}}}}"))
    for s, e, args in calls(text, "Meritshop/head"):
        name = args[0].strip()
        end = block_end(text, e)
        if not only_rows(text[e:end - 2], "Meritshop/row"):
            refusals.append(f"{name}: the shop table holds more than row calls")
            continue
        edits.append((s, end, f"{{{{#invoke:Tasks|shop|world={world['world']}|caption={name}}}}}"))
    out = text
    for s, end, call in sorted(edits, reverse=True):
        out = out[:s] + call + out[end:]
    if out != text and not out.startswith(BOX):
        out = BOX + out
    return out, refusals


def unlocks_page(text: str) -> tuple[str, list[str]]:
    refusals: list[str] = []
    edits: list[tuple[int, int, str]] = []
    for s, e, args in calls(text + "", "Taskunlocks/head") + [(m.start(), m.end(), [""]) for m in re.finditer(r"\{\{Taskunlocks/head\}\}", text)]:
        end = block_end(text, e)
        label = text.rfind("\n", 0, s) + 1
        tab = text[label:s].rstrip("=").strip()
        if tab not in ORDINALS:
            refusals.append(f"a Taskunlocks table outside a tab ({tab!r})")
            continue
        if not only_rows(text[e:end - 2], "Taskunlocks/row"):
            refusals.append(f"{tab}: the table holds more than row calls")
            continue
        caption = args[0].strip()
        call = f"{{{{#invoke:Tasks|unlocks|set={ORDINALS.index(tab)}" + (f"|caption={caption}" if caption else "") + "}}"
        edits.append((s, end, call))
    for marker, call in (("! Tab !! Unlocks Required", "{{#invoke:Tasks|tabs}}"),
                         ("! Unlock !! Task Trophies Required !! From Previous", "{{#invoke:Tasks|trophies}}")):
        at = text.find(marker)
        if at < 0:
            refusals.append(f"no table headed {marker!r}")
            continue
        s = text.rfind("\n{|", 0, at) + 1
        edits.append((s, block_end(text, at), call))
    out = text
    for s, end, call in sorted(edits, reverse=True):
        out = out[:s] + call + out[end:]
    return out, refusals


def missing_notes(data_path: str, w: Wiki) -> list[str]:
    with tempfile.TemporaryDirectory() as folder:
        rebuilt = pathlib.Path(folder) / "notes.wiki"
        subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("tasks_notes_build.py")),
                        data_path, str(rebuilt)], check=True, capture_output=True)
        needed = [line for line in rebuilt.read_text(encoding="utf-8").split("\n")
                  if line.startswith("{{TasksNote|")]
    saved = set((w.read(NOTES) or "").split("\n"))
    return [line for line in needed if line not in saved]


def main() -> None:
    data_path = sys.argv[1]
    go = "--go" in sys.argv
    data = json.loads(pathlib.Path(data_path).read_text(encoding="utf-8"))
    w = Wiki(DEFAULT_API)
    missing = missing_notes(data_path, w)
    print(f"{NOTES}: {len(missing)} needed note line(s) not on the page")
    DIFFS.mkdir(parents=True, exist_ok=True)
    if go:
        w.log_in(*upload.credentials(None, None))
    jobs = [(f"Tasks/{WORLDS[world['world']]}", world) for world in data["worlds"]] + [("Tasks/Unlocks", None)]
    for title, world in jobs:
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
        base = next(iter(got["query"]["pages"].values()))["revisions"][0]
        live = w.read(title) or ""
        build = (lambda t: world_page(t, world)) if world else unlocks_page
        new, refusals = build(live)
        if build(new)[0] != new:
            refusals.append("not idempotent")
        if len(STORES.findall(new)) != len(STORES.findall(live)):
            refusals.append("store calls differ before and after")
        if missing and world:
            refusals.append("notes not carried")
        invokes = len(re.findall(r"\{\{#invoke:Tasks\|", new))
        diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), title, title + " (new)"))
        (DIFFS / (title.replace("/", "_").replace(" ", "_").replace("'", "") + ".diff")).write_text(diff, encoding="utf-8")
        print(f"{title:28} rev {base['revid']} by {base['user']:15} calls {invokes:2} bytes {len(live)}->{len(new)}")
        for one in refusals:
            print("    REFUSED  " + one)
        if refusals or not go or new == live:
            continue
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": title, "rvprop": "ids", "rvlimit": "1"})
        if next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"] != base["revid"]:
            print("    REFUSED  the page moved since it was read")
            continue
        w.edit(title, new, SUMMARY)
        print("    written")


if __name__ == "__main__":
    main()
