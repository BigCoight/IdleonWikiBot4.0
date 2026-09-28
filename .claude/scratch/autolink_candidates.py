"""The links editors wrote into the game's columns of the migrated tables: candidates for Data:Autolink.

A link in a game column is no longer carried as a note (the swap keeps a cell
only for what it says beyond the game's text), so each one the table should
keep has to be a Data:Autolink term. Lists each link's shown words and target,
how often it appears and on which subjects, leaving out the terms already on
Data:Autolink.

    python .claude/scratch/autolink_candidates.py OUT.json
"""

from __future__ import annotations

import collections
import importlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
import table_swap  # noqa: E402
from stage1_all import SUBJECTS, collect, where  # noqa: E402
from table_swap import split_rows, table_rows  # noqa: E402

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

LINK = re.compile(r"\[\[(?!File:|Category:|#)([^|\]]+)(?:\|([^\]]+))?\]\]")


def main() -> None:
    out = pathlib.Path(sys.argv[1])
    w = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", ROOT / "generated" / "sections"))
    existing = set(re.findall(r"\{\{AutolinkTerm\|([^|}]+)", (ROOT / "wiki" / "Data_Autolink.wiki").read_text(encoding="utf-8")))
    found: dict[tuple[str, str], dict[str, object]] = {}
    pages: dict[str, str] = {}
    for subject in SUBJECTS + ["alchemy"]:
        config = importlib.import_module(f"swap_{subject}_config")
        builder = getattr(importlib.import_module(f"idleonwikibot.core.wiki.subjects.{subject}"), config.BUILDER)
        page = builder(source, "1.22")
        data = out.parent / page.filename
        data.write_text(page.text, encoding="utf-8")
        _name, _notes, tables = collect(subject, data)
        for table in tables:
            text = pages.setdefault(table.page, w.read(table.page) or "")
            spot = where(text, table)
            if spot is None:
                continue
            _c0, s, e, _c1 = spot
            rows = split_rows(table_rows(text[s:e], table), table)
            for cells in rows:
                for column, cell in zip(table.columns, cells):
                    if column not in table.game:
                        continue
                    for target, shown in LINK.findall(cell):
                        words = (shown or target).strip()
                        target = target.strip()
                        if words in existing:
                            continue
                        one = found.setdefault((words, target), {"count": 0, "subjects": set()})
                        one["count"] = int(one["count"]) + 1  # type: ignore[call-overload]
                        one["subjects"].add(subject)  # type: ignore[union-attr]
    rows_out = sorted(
        ({"words": k[0], "target": k[1], "count": v["count"], "subjects": sorted(v["subjects"])}  # type: ignore[arg-type]
         for k, v in found.items()),
        key=lambda r: (-int(r["count"]), str(r["words"])),
    )
    out.write_text(json.dumps(rows_out, indent=1, ensure_ascii=False), encoding="utf-8")
    for one in rows_out:
        print(f"{one['count']:3}  {one['words']!r:40} -> {one['target']!r:40} {','.join(one['subjects'])}")


if __name__ == "__main__":
    main()
