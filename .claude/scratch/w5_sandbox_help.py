"""Write the help pages into the logged-in account's sandbox, and nothing else.

Each page goes to ``User:<account>/sandbox/Help Bot Data`` (and ``/Notes``,
``/Sources``, ``/Tables``), with its links to the other help pages pointed at
the sandbox copies. ``Help:Editing`` is copied, with the new paragraph, to
``User:<account>/sandbox/Help Editing``. A sandbox page another account has
edited is refused.

    python .claude/scratch/w5_sandbox_help.py         # plan only
    python .claude/scratch/w5_sandbox_help.py --go    # write, then check
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))
import w5_write_help as real  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402

wiki = real.wiki


def main() -> None:
    go = "--go" in sys.argv
    wiki.log_in(*upload.credentials(None, None))
    base = f"User:{wiki.account}/sandbox/Help Bot Data"
    editing = f"User:{wiki.account}/sandbox/Help Editing"
    print("logged in as", wiki.account, "| sandbox root", base)

    def to_sandbox(text: str) -> str:
        return text.replace("Help:Bot Data", base).replace("[[Help:Editing]]", f"[[{editing}]]")

    pages = {
        title.replace("Help:Bot Data", base): to_sandbox(
            (real.ROOT / "wiki" / name).read_text(encoding="utf-8"))
        for title, name in real.NEW.items()
    }
    live = wiki.read(real.EDITING) or ""
    assert live.count(real.ANCHOR) == 1
    pages[editing] = to_sandbox(live.replace(real.ANCHOR, real.ANCHOR + real.PARAGRAPH, 1))
    for title, text in pages.items():
        last = real.latest(title)
        print(f"{title}: {len(text.encode()):,} bytes, last editor {last.get('user')}")
        if last and last["user"] != wiki.account:
            raise SystemExit(f"{title} was edited by {last['user']}; not touched")
    if not go:
        print("nothing written. Pass --go.")
        return
    for title, text in pages.items():
        wiki.edit(title, text, "Sandbox: help pages for tables drawn from game data")
    print("written")
    for title in pages:
        got = wiki._call({"action": "parse", "page": title, "prop": "text|categories",
                          "disablelimitreport": "1"})
        html = got["parse"]["text"]["*"]
        red = re.findall(r'class="new"[^>]*title="([^"]+)"', html)
        print(f"{title}: {len(html):,} bytes, errors {real.scan(html)}, "
              f"categories {[c['*'] for c in got['parse']['categories']]}, "
              f"red links {sorted(set(red))}")


if __name__ == "__main__":
    main()
