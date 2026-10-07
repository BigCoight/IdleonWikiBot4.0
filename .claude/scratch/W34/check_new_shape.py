"""Read-only: every live generic table rendered as it is, and with the local
GameTable reading the data page as the bot builds it now (injected for its
subject), compared as HTML. Saves nothing.

    python .claude/scratch/W34/check_new_shape.py [Subject ...]

For a data page in a new shape (fields published once, plain list entries):
each subject's calls are drawn from its new data and the local module, and
must render as they do live.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
sys.path.insert(0, str(Path(__file__).parent))
from check_live_declared import calls, parse  # noqa: E402

from idleonwikibot import subjects as package  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subject import discover  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

w = Wiki(DEFAULT_API)
source = Source.for_version(Version("1.22", Path("generated/sections")))
module = Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8")
load = "local data = mw.loadJsonData('Module:' .. subject .. '/data.json')"
assert module.count(load) >= 1
by_name = {one.wiki_name(): one for one in discover(package)}
wanted = {one for one in sys.argv[1:] if not one.startswith("--")}
# --skip=A,B leaves those subjects out (a subject whose tables move to its own module).
skipped = {name for one in sys.argv[1:] if one.startswith("--skip=") for name in one[len("--skip="):].split(",")}
# Read-only proxies, as mw.loadJsonData hands back: `#` is 0 on them (compare_module.py's).
helper = (Path(__file__).parent / "compare_module.py").read_text(encoding="utf-8")
LOADED = helper[helper.index("local function loaded(t)"):helper.index('"""\n    table = table.replace')]
found = calls(w)
same = total = 0
for name in sorted({subject for _page, subject, _call in found}):
    subject = by_name.get(name)
    if subject is None or (wanted and name not in wanted) or name in skipped:
        continue
    demo = json.dumps(subject(source, "1.22").payload(), ensure_ascii=False)
    draft = module.replace(load, f"local data = (subject == '{name}') and DEMO or "
                                 "mw.loadJsonData('Module:' .. subject .. '/data.json')")
    draft = draft.replace("local KINDS = {}\n", LOADED + "local DEMO = loaded(mw.text.jsonDecode([====[" + demo +
                          "]====]))\nlocal KINDS = {}\n", 1)
    for page, subject_name, call in found:
        if subject_name != name:
            continue
        total += 1
        old, new = parse(w, call, page, None), parse(w, call, page, draft)
        errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', new))
        if old == new:
            same += 1
            print(f"  {page}: {call}: same", flush=True)
        else:
            print(f"  {page}: {call}: DIFFERS ({len(old)} -> {len(new)} bytes), errors {errors}", flush=True)
print(f"{same} of {total} the same", flush=True)
