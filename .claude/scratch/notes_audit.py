"""Which notes stand in for the game's data: each note against the cell the module draws without notes.

For every subject: the data page is built, its module drafted with an empty
notes page (the game alone), and each note on its notes page compared with the
drafted cell it replaces. A note is one of:

    empty      the module draws nothing there: the value is only on the notes page
    links      the note is the drawn text with links or icons added
    differs    the note's text is not the drawn text
    editors    a column the table declares the editors' (notes, pictures)

    python .claude/scratch/notes_audit.py SCRATCH OUT.json
"""

from __future__ import annotations

import collections
import importlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
import table_swap  # noqa: E402
from notes_inventory import calls, split  # noqa: E402
from stage1_all import SUBJECTS, local_file  # noqa: E402
from table_swap import plain, split_rows, table_rows  # noqa: E402

from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402


def collect(subject: str, data_path: pathlib.Path):
    table_swap.COLLECT = True
    table_swap.COLLECTED.clear()
    table_swap.COLLECTED_KEYS.clear()
    saved = sys.argv
    sys.argv = ["swap", str(data_path), "unused.json"]
    try:
        module = importlib.import_module(f"swap_{subject}")
        importlib.reload(module)
    finally:
        sys.argv = saved
        table_swap.COLLECT = False
    return table_swap.COLLECTED[-1], table_swap.COLLECTED_KEYS[-1]


def main() -> None:
    scratch, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
    source = Source.for_version(Version("1.22", ROOT / "generated" / "sections"))
    empty = scratch / "empty_notes.wiki"
    empty.write_text('{| class="wikitable sortable"\n! Table !! Row !! Note\n|}\n', encoding="utf-8")
    report = {}
    for subject in SUBJECTS + ["alchemy"]:
        if only and subject not in only:
            continue
        config = importlib.import_module(f"swap_{subject}_config")
        builder = getattr(importlib.import_module(f"idleonwikibot.core.wiki.subjects.{subject}"), config.BUILDER)
        page = builder(source, "1.22")
        data = scratch / page.filename
        data.write_text(page.text, encoding="utf-8", newline="\n")
        (name, notes_page, tables), keys = collect(subject, data)
        drafts_path = scratch / f"audit_{subject}_draft.json"
        lua = ROOT / "wiki" / (config.MODULE.replace(":", "_") + ".lua")
        subprocess.run([sys.executable, str(scratch / "draft_any.py"), config.MODULE, str(lua), str(data),
                        str(empty), str(drafts_path), *config.CALLS], check=True, capture_output=True)
        drafts = {k: v["wikitext"] for k, v in json.loads(drafts_path.read_text(encoding="utf-8")).items()}
        by_name = {t.name: t for t in tables}
        drawn: dict[tuple[str, str], dict[str, str]] = {}
        for table in tables:
            rows = split_rows(table_rows(drafts[table.draft], table), table)
            for key, cells in zip(keys.get(table.draft) or keys[table.name], rows):
                drawn[(table.name, plain(key))] = dict(zip(table.columns, cells))
        text = local_file(notes_page).read_text(encoding="utf-8")
        found = []
        for body in calls(text, "TableNote"):
            parts = split(body)
            positional = [p for p in parts if "=" not in p.split("[[")[0].split("{{")[0]]
            if not positional or positional[0] == "table":
                continue
            table_name, row = positional[0], positional[1] if len(positional) > 1 else ""
            table = by_name.get(table_name)
            for part in parts:
                if part in positional:
                    continue
                column, value = part.split("=", 1)
                column = column.strip()
                cell = drawn.get((table_name, plain(row)), {}).get(column)
                if table is None or column in ("row", "raw") or column not in table.columns:
                    kind = "other"
                elif column not in table.game:
                    kind = "editors"
                elif cell is None or not plain(cell):
                    kind = "empty"
                elif plain(cell) == plain(value):
                    kind = "links"
                else:
                    kind = "differs"
                found.append({"table": table_name, "row": row, "column": column, "kind": kind,
                              "note": value[:200], "drawn": (cell or "")[:200]})
        editor_columns = {t.name: [c for c in t.columns if c not in t.game] for t in tables}
        report[subject] = {
            "editor_columns": editor_columns,
            "counts": dict(collections.Counter(f"{one['table']}.{one['column']}:{one['kind']}" for one in found)),
            "notes": found,
        }
        print(subject, dict(collections.Counter(one["kind"] for one in found)), editor_columns)
    out.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
