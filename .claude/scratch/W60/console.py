"""Run a draft module against a data page that is not on the wiki yet, saving nothing.

    python .claude/scratch/W60/console.py <Module:Name> <draft.lua> <data.json> <question.lua> <out.txt>

The draft is loaded through ``action=scribunto-console``; ``mw.loadJsonData`` is
overridden at the top of the draft to answer ``Module:Name/data.json`` from the
local file. The question is a Lua expression (``=p.upgrades(mw.getCurrentFrame())``);
the answer is written to ``out.txt``.
"""

from __future__ import annotations

import json
import sys

sys.path.insert(0, ".")

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki


def lua(value: object) -> str:
    if value is None:
        return "nil"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "{" + ",".join(lua(one) for one in value) + "}"
    assert isinstance(value, dict)
    return "{" + ",".join(f"[{json.dumps(k)}]={lua(v)}" for k, v in value.items() if v is not None) + "}"


def main(module: str, draft: str, data: str, question: str, out: str) -> None:
    rows = json.load(open(data, encoding="utf8"))
    preamble = (
        f"local __data = {lua(rows)}\n"
        "local __orig = mw.loadJsonData\n"
        f"mw.loadJsonData = function(t) if t == '{module}/data.json' then return __data end return __orig(t) end\n"
    )
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    answer = wiki._call({
        "action": "scribunto-console", "title": module, "content": preamble + open(draft, encoding="utf8").read(),
        "question": open(question, encoding="utf8").read(), "clear": "1", "token": wiki._token,
    }, post=True)
    text = answer.get("return") or answer.get("print") or json.dumps(answer, ensure_ascii=False)[:2000]
    open(out, "w", encoding="utf8").write(str(text))
    print(answer.get("type"), len(str(text)), (answer.get("message") or "")[:300])


if __name__ == "__main__":
    main(*sys.argv[1:6])
