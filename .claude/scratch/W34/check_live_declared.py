"""Read-only: every table already drawn by {{#invoke:GameTable|table|...}} on an
article, rendered with the live Module:GameTable and with the local draft
(TemplateSandbox), compared as HTML. Saves nothing.

    python .claude/scratch/W34/check_live_declared.py

`differing(w, draft)` is the same check as a function: publish_batch.py runs
it before saving Module:GameTable and stops on any table it names. A data page
the run has not sent yet (a renamed option) is expected to differ; `allowed`
names those subjects.
"""
import re
import sys
from collections.abc import Collection
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

CALL = re.compile(r"\{\{#invoke:GameTable\|table\|([^|{}]+)\|[^{}]*\}\}")


def calls(w: Wiki) -> list[tuple[str, str, str]]:
    """Every generic call on an article: (page, subject, call)."""
    pages = list(w.embedded_in("Module:GameTable", "0"))
    texts: dict[str, str] = {}
    for at in range(0, len(pages), 50):
        texts.update(w.read_many(pages[at:at + 50]))
    found = []
    for page, text in texts.items():
        for match in sorted(set(CALL.finditer(text or "")), key=lambda one: one.group(0)):
            found.append((page, match.group(1).strip(), match.group(0)))
    return found


def parse(w: Wiki, text: str, page: str, draft: str | None) -> str:
    asked = {"action": "parse", "text": text, "title": page, "prop": "text", "contentmodel": "wikitext",
             "disablelimitreport": "1"}
    if draft is not None:
        asked |= {"templatesandboxtitle": "Module:GameTable", "templatesandboxtext": draft,
                  "templatesandboxcontentmodel": "Scribunto"}
    return re.sub(r"<!--.*?-->", "", w._call(asked, post=True)["parse"]["text"]["*"], flags=re.S).strip()


def differing(w: Wiki, draft: str, allowed: Collection[str] = (), report: bool = False) -> list[str]:
    """The generic calls the draft draws differently from the live module, outside `allowed` subjects."""
    out = []
    found = calls(w)
    for page, subject, call in found:
        same = parse(w, call, page, None) == parse(w, call, page, draft)
        if report:
            print(f"  {page}: {call}: {'same' if same else 'DIFFERS'}")
        if not same and subject not in allowed:
            out.append(f"{page}: {call}")
    if report:
        print(f"{len(found) - len(out)} of {len(found)} the same or allowed")
    return out


if __name__ == "__main__":
    differing(Wiki(DEFAULT_API), Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8"), report=True)
