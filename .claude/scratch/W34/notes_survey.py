"""Read-only: the notes pages and the note templates, as they stand live.

- Every Data: page whose title ends in "Notes" (any case): its TableNote calls,
  the tables they name, and each named field's use.
- Every Template:*Note: whether it stores to Cargo, its declared fields, how
  many pages transclude it and how many calls those pages make.
Writes notes_survey.json and prints a summary."""
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)

ns = w._call({"action": "query", "meta": "siteinfo", "siprop": "namespaces"})["query"]["namespaces"]
data_ns = next(k for k, v in ns.items() if v.get("*") == "Data")


def allpages(namespace, prefix=None):
    out, cont = [], {}
    while True:
        q = {"action": "query", "list": "allpages", "apnamespace": namespace, "aplimit": "500", **cont}
        if prefix:
            q["apprefix"] = prefix
        r = w._call(q)
        out += [p["title"] for p in r["query"]["allpages"]]
        if "continue" not in r:
            return out
        cont = r["continue"]


def read_all(titles):
    texts = {}
    for i in range(0, len(titles), 50):
        texts.update(w.read_many(titles[i:i + 50]))
    return texts


def calls(text, template):
    """Each {{template|...}} call's argument list (balanced braces)."""
    found = []
    pattern = re.compile(r"\{\{\s*" + template.replace(" ", "[ _]") + r"\s*\|", re.I)
    for m in pattern.finditer(text):
        depth, k = 0, m.start()
        while k < len(text):
            if text.startswith("{{", k):
                depth += 1
                k += 2
            elif text.startswith("}}", k):
                depth -= 1
                k += 2
                if depth == 0:
                    break
            else:
                k += 1
        body = text[m.end():k - 2]
        parts, depth2, cur = [], 0, ""
        i = 0
        while i < len(body):
            two = body[i:i + 2]
            if two in ("{{", "[["):
                depth2 += 1
                cur += two
                i += 2
            elif two in ("}}", "]]"):
                depth2 -= 1
                cur += two
                i += 2
            elif body[i] == "|" and depth2 == 0:
                parts.append(cur)
                cur = ""
                i += 1
            else:
                cur += body[i]
                i += 1
        parts.append(cur)
        found.append(parts)
    return found


def strip_comments(text):
    return re.sub(r"<!--.*?-->|<nowiki>.*?</nowiki>|<pre>.*?</pre>", "", text, flags=re.S)


data_pages = [t for t in allpages(data_ns) if t.lower().endswith("notes")]
texts = read_all(data_pages)
pages = {}
field_use = collections.Counter()
for title, text in texts.items():
    text = strip_comments(text or "")
    tn = calls(text, "TableNote")
    tables = collections.Counter(p[0].strip() for p in tn if p)
    fields = collections.Counter()
    for parts in tn:
        for part in parts[2:]:
            if "=" in part:
                fields[part.split("=", 1)[0].strip()] += 1
    field_use.update(fields)
    other = sorted(set(re.findall(r"\{\{\s*([A-Z][\w ]*Note)\s*\|", text)) - {"TableNote"})
    pages[title] = {"tablenotes": len(tn), "tables": dict(tables), "fields": dict(fields), "other_templates": other}

templates = [t for t in allpages("10") if re.search(r"Note$", t)]
ttexts = read_all(templates)
tinfo = {}
for title, text in ttexts.items():
    text = text or ""
    stores = bool(re.search(r"#cargo_store", text))
    declare = re.search(r"#cargo_declare\s*:([^}]*(?:\{\{[^}]*\}\}[^}]*)*)", text)
    declared = []
    table = None
    if declare:
        for part in declare.group(1).split("|"):
            part = part.strip()
            if part.startswith("_table"):
                table = part.split("=", 1)[1].strip()
            elif "=" in part:
                declared.append(part.split("=", 1)[0].strip())
    emb = [p for p in w.embedded_in(title) if not p.startswith("User:")]
    tinfo[title] = {"stores": stores, "table": table, "declared": declared, "embedded": len(emb),
                    "embedded_pages": emb[:40]}

json.dump({"data_ns": data_ns, "pages": pages, "field_use": field_use, "templates": tinfo},
          open(HERE / "notes_survey.json", "w", encoding="utf-8"), indent=1)
print(len(data_pages), "Data: pages ending in Notes;",
      sum(1 for p in pages.values() if p["tablenotes"]), "with TableNote calls;",
      sum(p["tablenotes"] for p in pages.values()), "TableNote calls")
print("fields:", field_use.most_common(25))
print(len(templates), "Template:*Note;", sum(1 for t in tinfo.values() if t["stores"]), "store to Cargo")
for t, v in sorted(tinfo.items()):
    print(f"  {t}: stores={v['stores']} table={v['table']} declared={v['declared']} embedded={v['embedded']}")
