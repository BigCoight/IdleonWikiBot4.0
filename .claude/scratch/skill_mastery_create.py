"""Create the Skill Mastery pages, once: data page, modules, templates, notes page, sandbox.

Every page is created with `createonly`: a title that exists is refused by the
wiki, and nothing existing is overwritten. After saving, each page is read back
and compared, the local copies under wiki/ are synced from the saved text, and
the sandbox is rendered and scanned for errors.

    python .claude/scratch/skill_mastery_create.py DATA.json SANDBOX.wiki          dry run
    python .claude/scratch/skill_mastery_create.py DATA.json SANDBOX.wiki --go     create
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARY = "W6: Skill Mastery drawn from game data; set up from the bot's wiki/ folder"
WIKI = ROOT / "wiki"
LOCAL = {
    "Module:Notes": "Module_Notes.lua",
    "Module:SkillMastery": "Module_SkillMastery.lua",
    "Template:SkillMasteryTable": "Template_SkillMasteryTable.wiki",
    "Template:SkillMasteryNote": "Template_SkillMasteryNote.wiki",
    "Data:Skill Mastery Notes": "Data_Skill_Mastery_Notes.wiki",
}


def main() -> None:
    data_path, sandbox_path = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    account = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    sandbox = f"User:{account}/sandbox/SkillMastery"
    pages: list[tuple[str, str, str]] = [
        ("Module:SkillMastery/data.json", data_path.read_text(encoding="utf-8"), "json"),
        *[(title, (WIKI / f).read_text(encoding="utf-8"), "") for title, f in LOCAL.items()],
        (sandbox, sandbox_path.read_text(encoding="utf-8"), ""),
    ]
    got = w._call({"action": "query", "format": "json", "prop": "info",
                   "titles": "|".join(t for t, _, _ in pages)})
    missing = {p["title"] for p in got["query"]["pages"].values() if "missing" in p}
    for title, text, _ in pages:
        print(f"  {'create' if title in missing else 'EXISTS, refused'}  {len(text.encode()):8,} bytes  {title}")
    if not go:
        print("dry run: nothing was sent")
        return
    for title, text, model in pages:
        if title not in missing:
            continue
        payload = {"action": "edit", "title": title, "text": text, "summary": SUMMARY,
                   "bot": "1", "createonly": "1", "token": w._token or ""}
        if model:
            payload["contentmodel"] = model
        answer = w._call(payload, post=True)
        if answer.get("edit", {}).get("result") != "Success":
            raise SystemExit(f"refused: {title}: {answer}")
        print(f"  created {title} (rev {answer['edit'].get('newrevid')})")

    # Read back, compare, and sync the local copies from the saved text.
    for title, text, model in pages:
        saved = w.read(title) or ""
        if model == "json":
            same = json.loads(saved) == json.loads(text)
        else:
            same = saved.rstrip("\n") == text.rstrip("\n")
        print(f"  read back {title}: {'same' if same else 'DIFFERS'}")
        if title in LOCAL and saved:
            (WIKI / LOCAL[title]).write_text(saved + ("" if saved.endswith("\n") else "\n"),
                                             encoding="utf-8", newline="\n")

    # Render the sandbox and the notes page as saved.
    for title in (sandbox, "Data:Skill Mastery Notes"):
        html = w._call({"action": "parse", "format": "json", "page": title, "prop": "text",
                        "disablelimitreport": "1"})["parse"]["text"]["*"]
        errors = re.findall(r'class="(?:error|scribunto-error)"[^>]*>(.*?)<', html)
        print(f"  {title}: tables {html.count('<table')}, rows {html.count('<tr')}, "
              f"errors {len(errors)} {errors[:3]}, BAD NUMBER {html.count('BAD NUMBER')}, "
              f"INF {html.count('1 in INF')}")


if __name__ == "__main__":
    main()
