"""Re-count the tables and rows on the Events/ pages with the W6 inventory's parser.

Read only: parses page texts already read from the wiki (argv[1], as written
by w3_read_event_pages.py), with the row-template roles from the W6 inventory's
cached template reads (argv[2]). Nothing is fetched and nothing is written.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import w6_inventory as inv  # noqa: E402

pages = Path(sys.argv[1])
templates = json.loads(Path(sys.argv[2], "templates.json").read_text(encoding="utf-8"))
roles = inv.template_roles(inv.template_facts(templates))
total_t = total_r = 0
for path in sorted(pages.glob("Events__*.wiki")):
    title = path.stem.replace("__", "/")
    tables = inv.parse_tables(inv.strip_comments(path.read_text(encoding="utf-8")), roles)
    rows = [len(t.rows) for t in tables]
    total_t += len(tables)
    total_r += sum(rows)
    print(f"{title}: {len(tables)} tables, {sum(rows)} rows {rows}")
print(f"total: {total_t} tables, {total_r} rows")
