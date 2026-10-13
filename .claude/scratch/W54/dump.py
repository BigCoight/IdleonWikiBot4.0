"""Read-only: every note value on the wiki, written to notes.json, with counts per page and template.

    python .claude/scratch/W54/dump.py
"""

from __future__ import annotations

import collections
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / ".claude" / "scratch"))

from notes_audit import CARGO, notes, notes_pages, read_all  # noqa: E402

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

wiki = Wiki(DEFAULT_API)
texts = read_all(wiki, notes_pages(wiki))
(HERE / "texts.json").write_text(json.dumps(texts, ensure_ascii=False), encoding="utf-8")
values = list(notes(texts))
(HERE / "notes.json").write_text(json.dumps(values, indent=0, ensure_ascii=False), encoding="utf-8")
print(len(texts), "pages,", len(values), "values")
by = collections.Counter((one["page"] if not one["page"].startswith("Data:") or one["template"] not in CARGO
                          else one["page"], one["template"]) for one in values)
cargo = collections.Counter((one["template"], one["field"]) for one in values if one["template"] in CARGO)
print("CARGO", sorted(cargo.items()))
print("CARGO pages", collections.Counter(one["template"] for one in values if one["template"] in CARGO))
pages = collections.Counter(one["page"] for one in values)
print("PAGES", len(pages), pages.most_common(60))
