"""Render every migrated article through the draft module and scan it. Read-only.

    python .claude/scratch/enemy_render_migrated.py [Title ...]

Builds each page as `enemy_migrate.py` would, turns the template calls into
the `#invoke`s they wrap (the templates are not on the wiki yet), renders it
under a sandbox title through TemplateSandbox, and reports every error,
leaked brace, `<BAD NUMBER>` and `1 in INF`.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.argv, wanted = sys.argv[:1], sys.argv[1:]
sys.path.insert(0, ".claude/scratch")
import enemy_migrate as mig  # noqa: E402  (its main() runs a dry run on import)

DATA = json.loads(mig.DATA.read_text(encoding="utf-8"))
LUA = pathlib.Path("wiki/Module_Enemy.lua").read_text(encoding="utf-8")


def invoked(text: str) -> str:
    text = re.sub(r"\{\{EnemyInfobox", "{{#invoke:Enemy|infobox", text)
    text = re.sub(r"\{\{EnemyDropTable", "{{#invoke:Enemy|drops", text)
    for start, end in sorted(mig.calls(text, "EnemyNote"), reverse=True):
        _, named = mig.split(text[start:end])
        text = text[:start] + named.get("note", "") + text[end:]
    return text


rows = mig.rows_by_page()
titles = wanted or sorted(t for t in rows if (mig.DIFFS / (re.sub(r"[^\w]+", "_", t) + ".diff")).exists())
for title in titles:
    row = rows[title]
    live = mig.w.read(title)
    new, _, problems = mig.build(title, live, row, sandbox=True)
    inline = json.dumps({"enemies": [row], "tables": DATA["tables"]}, ensure_ascii=False)
    lua = LUA.replace("mw.loadJsonData('Module:Enemy/data.json')", "mw.text.jsonDecode([==[" + inline + "]==])")
    rendered = mig.w._call({"action": "parse", "format": "json", "title": "User:BigCoight/sandbox/Enemy/" + title,
                            "text": invoked(new), "contentmodel": "wikitext", "prop": "text",
                            "templatesandboxtitle": "Module:Enemy", "templatesandboxtext": lua,
                            "templatesandboxcontentmodel": "Scribunto"}, post=True)["parse"]["text"]["*"]
    found = [f"{p} x{len(re.findall(p, rendered))}" for p in
             (r'class="error', "scribunto-error", "BAD NUMBER", "1 in INF", r"\{\{", r"\}\}")
             if re.search(p, rendered)]
    print(f"{title:28} {'; '.join(found) or 'clean'}")
