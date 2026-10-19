"""Diff each local module copy with its live page; show the last editor; write the diffs.

    python .claude/context/drafts-W67/module_diff.py <out dir> <Title>...
"""
import difflib
import json
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

PAGES = {one["title"]: one["file"] for one in json.loads(Path("wiki/_pages.json").read_text(encoding="utf8"))}


def main(out_dir: str, titles: list[str]) -> None:
    w = Wiki(DEFAULT_API)
    for title in titles:
        got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                       "rvprop": "ids|user|timestamp|comment", "rvlimit": "3"})
        page = next(iter(got["query"]["pages"].values()))
        revs = page.get("revisions", [])
        live = w.read(title) if revs else ""
        local = Path("wiki", PAGES[title]).read_text(encoding="utf8")
        diff = list(difflib.unified_diff(live.splitlines(), local.splitlines(), "live", "local", lineterm="", n=2))
        added = sum(1 for one in diff if one.startswith("+") and not one.startswith("+++"))
        removed = sum(1 for one in diff if one.startswith("-") and not one.startswith("---"))
        Path(out_dir, PAGES[title] + ".diff").write_text("\n".join(diff), encoding="utf8")
        history = "; ".join(f"{r['revid']} {r['user']} {r['timestamp'][:10]} {r.get('comment', '')[:50]}" for r in revs)
        print(f"{title}: +{added} -{removed}  | {history}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
