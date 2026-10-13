"""Read-only: every article reading a notes page, drawn with its notes and with the notes page emptied
(TemplateSandbox), and the cells that differ.

    python .claude/scratch/W52/render_diff.py [--out render_diff.json] [--only "Data:X Notes" ...]

A chunk is what the notes put on the page (``with``) against what the module draws from the game
alone (``without``). Saves nothing.
"""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import difflib
import html
import json
import pathlib
import re
import sys
import time
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / ".claude" / "scratch"))

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.notes import note_calls  # noqa: E402

BLOCK = re.compile(r"<(?:/?(?:td|th|tr|div|li|p|br|table|caption|h\d|dd|dt)\b)[^>]*>", re.I)


def lines(page_html: str) -> list[str]:
    text = re.sub(r"<style.*?</style>|<script.*?</script>", "", page_html, flags=re.S | re.I)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = BLOCK.sub("\n", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    return [one for one in (re.sub(r"\s+", " ", raw).strip() for raw in text.split("\n")) if one]


def numbers(text: str) -> set[str]:
    return set(re.findall(r"\d+(?:[.,]\d+)*", text))


def compare(wiki: Wiki, notes_page: str, article: str) -> dict[str, Any]:
    def parse(extra: dict[str, str]) -> str:
        for attempt in range(4):
            try:
                got = wiki._call({"action": "parse", "format": "json", "page": article, "prop": "text",
                                  "disablelimitreport": "1", **extra})
                return str(got["parse"]["text"]["*"])
            except Exception:  # noqa: BLE001 -- the edge answers 520 under load; tried again
                if attempt == 3:
                    raise
                time.sleep(5 * (attempt + 1))
        raise AssertionError

    with_notes = lines(parse({}))
    without = lines(parse({"templatesandboxtitle": notes_page, "templatesandboxtext": "",
                           "templatesandboxcontentmodel": "wikitext"}))
    chunks = []
    for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, with_notes, without, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        said, drawn = with_notes[a1:a2], without[b1:b2]
        kind = {"insert": "removes", "delete": "adds"}.get(tag, "replaces")
        if kind == "replaces":
            a, b = numbers(" ".join(said)), numbers(" ".join(drawn))
            kind = "replaces, numbers differ" if a and b and a != b else "replaces"
        chunks.append({"kind": kind, "with": said[:12], "without": drawn[:12]})
    return {"notes": notes_page, "article": article, "chunks": chunks}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=pathlib.Path, default=pathlib.Path(__file__).with_name("render_diff.json"))
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    wiki = Wiki(DEFAULT_API)
    from notes_audit import notes_pages  # noqa: PLC0415
    pages = args.only or [one for one in notes_pages(wiki) if one.startswith("Data:")]
    from notes_audit import read_all  # noqa: PLC0415
    texts = read_all(wiki, pages)
    jobs = []
    for page in pages:
        if not note_calls(texts.get(page) or "")[0]:
            continue
        for article in wiki.embedded_in(page):
            if ":" not in article:
                jobs.append((page, article))
    results: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        futures = {pool.submit(compare, Wiki(DEFAULT_API), page, article): (page, article) for page, article in jobs}
        for done in concurrent.futures.as_completed(futures):
            try:
                results.append(done.result())
            except Exception as error:  # noqa: BLE001 -- a page that cannot be drawn is listed
                page, article = futures[done]
                results.append({"notes": page, "article": article, "error": f"{type(error).__name__}: {error}"[:200]})
    results.sort(key=lambda one: (one["notes"], one["article"]))
    args.out.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    counts: collections.Counter[tuple[str, str]] = collections.Counter()
    for one in results:
        for chunk in one.get("chunks", []):
            counts[(one["notes"], chunk["kind"])] += 1
    print(f"{len(jobs)} articles over {len({p for p, _ in jobs})} notes pages; "
          f"{sum(1 for one in results if 'error' in one)} not drawn")
    for (page, kind), n in sorted(counts.items()):
        print(f"  {n:4} {page} | {kind}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
