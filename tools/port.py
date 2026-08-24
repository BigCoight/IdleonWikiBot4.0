"""Port row-shaped repositories from a 3.0 tree into 4.0.

Two mappings are accepted, and nothing else:

* ``Model.fromList(row)`` -- field declaration order is the column order.
* ``Model(field=row[N], ...)`` -- each field names its own column, which is
  stronger evidence than fromList because the mapping is stated, not implied.

A field computed from anything other than a plain column means the mapping cannot
be trusted, so the repository is skipped and listed for hand-porting. That check is
what stopped `GodInfoRepo` being auto-generated wrongly: its bonuses come from a
different row, indexed by one of its own columns.
"""

import argparse
import json
import re
from pathlib import Path

NEW = Path(__file__).resolve().parent.parent
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')

#: Set by :func:`survey`; module level so the helpers can read them.
FORK = NEW
VERSION = "1.19"
DRY_RUN = True

TYPES = {
    "str": "DisplayText",
    "Integer": "Count",
    "int": "Count",
    "Numeric": "Numeric",
    "float": "Numeric",
    "bool": "Flag",
    "int | str": "MaybeNumeric",
    "str | int": "MaybeNumeric",
    "Integer | str": "MaybeNumeric",
}

#: A column the game does not always fill. Rendered as `X | None`, defaulting to
#: None, rather than forcing a value the row may not carry.
OPTIONAL = {
    "Optional[str]": "DisplayText",
    "Optional[Integer]": "Count",
    "Optional[int]": "Count",
    "Optional[Numeric]": "Numeric",
    "Optional[float]": "Numeric",
}


def clean_type(declared: str) -> str:
    """Strip the trailing comment the fork writes after some field types.

    It annotates fields as ``costBase: Integer  # Index 1 - Cost to purchase``,
    which is helpful to a reader and confusing to a parser.
    """
    return declared.split("#", 1)[0].strip()


def snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower().replace("__", "_")


def section_map() -> dict[str, str]:
    out: dict[str, str] = {}
    for line in (FORK / "helpers/CodeReader.py").read_text(encoding="utf-8").splitlines():
        m = re.search(r"addSection\((.*)\)\s*$", line.strip())
        if not m:
            continue
        strs = STRING.findall(m.group(1))
        if len(strs) >= 2:
            fm = re.match(r"^(\w+)\s*=\s*(?:function|new)", strs[0].replace('\\"', '"'))
            if fm:
                out[strs[1]] = fm.group(1)
    return out


def model_fields(model: str) -> list[tuple[str, str]] | None:
    paths = list((FORK / "definitions").rglob(f"{model}.py"))
    if not paths:
        paths = [
            p
            for p in (FORK / "definitions").rglob("*.py")
            if re.search(rf"^class {model}\(", p.read_text(encoding="utf-8"), re.M)
        ]
    for path in paths:
        text = path.read_text(encoding="utf-8")
        block = re.search(
            rf"class {model}\([\w\[\], ]*\):(.*?)(?:\n[\t ]*def |\n\n\nclass |\Z)",
            text,
            re.S,
        )
        if not block:
            continue
        found = re.findall(
            r"^[\t ]+(\w+)\s*:\s*([^\n=]+?)\s*(?:=.*)?$", block.group(1), re.M
        )
        fields = [(n, clean_type(t)) for n, t in found if not n.startswith("_")]
        if fields:
            return fields
    return None


def column_map(body: str, model: str, fields: list[tuple[str, str]]) -> dict[str, int] | None:
    """Column per field from explicit keywords, or None if it cannot be trusted.

    Every field must be read from the *same* array. `GodInfoRepo` is the reason:
    it reads some fields from the current row and others from `data[bonusIndex]`,
    a different row entirely, so treating both as columns of one row would map
    one god's bonuses onto another.
    """
    pairs = re.findall(r"(\w+)\s*=\s*([^,\n]+)", body)
    mapping: dict[str, int] = {}
    sources: set[str] = set()
    for field, expr in pairs:
        # Accepts `row[0]`, `replaceUnderscores(row[0])` and
        # `replaceUnderscores(row[0]).title()` -- wrappers that reshape the text
        # but still read one plain column. Anything else, such as
        # `row[2] + "A"`, is a computed value and disqualifies the mapping.
        hit = re.fullmatch(
            r"(?:\w+\()?\s*(\w+)\[(\d+)\]\s*\)?(?:\.\w+\(\))*",
            expr.strip().rstrip(","),
        )
        if hit:
            sources.add(hit.group(1))
            mapping[field] = int(hit.group(2))
            if ".title()" in expr:
                TITLED.add(field)
    if len(sources) > 1:
        return None
    return mapping if {f for f, _ in fields} <= set(mapping) else None


#: Fields the source applied `.title()` to, so the port can use TitleText.
TITLED: set[str] = set()


def survey(source: Path, version: str) -> tuple[list[dict], list[tuple[str, str]]]:
    """Everything that can be ported automatically, and everything that cannot.

    The reason strings are what ``tools/hand_port_report`` groups by, so the
    checklist always reflects what this generator actually accepts rather than a
    second implementation of the same rules that can drift out of step.
    """
    global FORK, VERSION
    FORK, VERSION = source, version
    sections = section_map()
    live = {p.stem for p in (NEW / f"sections/{VERSION}").glob("*.json")}
    already = {p.stem for p in (NEW / "models").rglob("*.py")}
    made, skipped = [], []

    for path in sorted((FORK / "repositories").rglob("*Repo.py")):
        text = path.read_text(encoding="utf-8")
        name = path.stem
        concept = name.removesuffix("Repo")

        if {d for d in re.findall(r"(\w+Repo)\.initialise", text) if d != name}:
            continue
        gm = re.search(r"def getSections\(cls\)[^:]*:\s*return \[(.*?)\]", text, re.S)
        aliases = re.findall(r'"([^"]+)"', gm.group(1)) if gm else []
        if len(aliases) != 1:
            continue
        fn = sections.get(aliases[0])
        if not fn or fn not in live:
            continue
        if snake(concept) in already:
            continue

        data = json.loads((NEW / f"sections/{VERSION}/{fn}.json").read_text(encoding="utf-8"))
        if not (isinstance(data, list) and data and all(isinstance(r, list) for r in data)):
            continue
        if not all(isinstance(x, str) for r in data for x in r):
            continue
        widths = sorted({len(r) for r in data})
        if len(widths) != 1:
            skipped.append((name, f"ragged widths {widths[:6]}"))
            continue

        cm = re.search(r"class \w+\(Repository\[(\w+)\]", text)
        model = cm.group(1) if cm else None
        fields = model_fields(model) if model else None
        if not fields:
            skipped.append((name, f"model {model} not readable"))
            continue
        unknown = sorted({t for _, t in fields if t not in TYPES and t not in OPTIONAL})
        if unknown:
            skipped.append((name, f"types {unknown}"))
            continue

        body = text.split("def generateRepo", 1)[-1]
        columns: dict[str, int] | None = None
        # Explicit construction is checked first and wins. Several repositories
        # call `fromList` for the ordered view but build the keyed entry by hand
        # -- `GodInfoRepo` does exactly that -- so seeing `fromList` anywhere is
        # not evidence that the keyed mapping is positional.
        if re.search(model + r"\(\s*(?:\n|\w+\s*=)", body):
            TITLED.clear()
            columns = column_map(body, model, fields)
            if columns is None:
                skipped.append((name, "a field is computed, not read from a column"))
                continue
        elif f"{model}.fromList(" in body:
            columns = {f: i for i, (f, _) in enumerate(fields)}
        else:
            skipped.append((name, "model is not built from the row"))
            continue

        if max(columns.values()) >= widths[0]:
            skipped.append((name, f"column {max(columns.values())} beyond width {widths[0]}"))
            continue

        key_col, key_template = None, None
        km = re.search(r"cls\.add\(\s*(?:\w+\()?\s*(?:\w+\[(\d+)\]|\w+\.(\w+))", text)
        if km and km.group(1) is not None:
            key_col = int(km.group(1))
        elif km and km.group(2) is not None:
            key_field = km.group(2)
            key_col = columns.get(key_field)
        if key_col is None:
            tm = re.search(r'cls\.add\(\s*f?"([^"]*\{n\}[^"]*)"', text)
            if tm:
                key_template = tm.group(1)
            else:
                skipped.append((name, "key expression not recognised"))
                continue

        cat = re.search(r'def getCategory\(cls\)[^:]*:\s*return "([^"]+)"', text)
        area = path.parent.relative_to(FORK / "repositories").as_posix()
        area = area.removeprefix("misc/") if area.startswith("misc/") else area

        made.append(
            {
                "concept": concept, "model": model, "repo": name, "area": area,
                "category": cat.group(1) if cat else "Misc", "section": fn,
                "fields": fields, "columns": columns, "width": widths[0],
                "key_col": key_col, "key_template": key_template, "entries": len(data),
                "titled": set(TITLED),
            }
        )

    return made, skipped


def main() -> None:
    global DRY_RUN
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="A 3.0 tree.")
    parser.add_argument("--version", default="1.19")
    parser.add_argument(
        "--write", action="store_true", help="Write the files, rather than listing them."
    )
    args = parser.parse_args()
    DRY_RUN = not args.write

    made, skipped = survey(args.source, args.version)
    for spec in made:
        emit(spec)

    verb = "generated" if args.write else "would generate"
    print(f"{verb} {len(made)} repositories")
    for spec in sorted(made, key=lambda s: (s["area"], s["repo"])):
        key = f"col{spec['key_col']}" if spec["key_col"] is not None else "index"
        print(f"  {spec['repo']:28} {spec['area']:18} {spec['section']:18} "
              f"n={spec['entries']:5} w={spec['width']:3} key={key}")
    print(f"\nskipped {len(skipped)} (need hand-porting)")
    for name, why in sorted(skipped):
        print(f"  {name:28} {why}")


def emit(spec: dict) -> None:
    area, concept = spec["area"], spec["concept"]
    module, fields, columns = snake(concept), spec["fields"], spec["columns"]
    titled = spec.get("titled") or set()

    def kind(field_name: str, declared: str) -> str:
        base = TYPES.get(declared) or OPTIONAL[declared]
        return "TitleText" if field_name in titled and base == "DisplayText" else base

    used = sorted({kind(f, t) for f, t in fields})
    key_field = None
    if spec["key_col"] is not None:
        key_field = next(
            (snake(f) for f, _ in fields if columns[f] == spec["key_col"]), None
        )

    # A field can be named `column` (SpelunkingUpgrade has one), which would
    # shadow the helper. Import it under another name in that case.
    helper = "at" if any(snake(f) == "column" for f, _ in fields) else "column"
    import_line = (
        "from models.base import Model, column"
        if helper == "column"
        else "from models.base import Model, column as at"
    )

    model_lines = [
        f'"""{concept}."""', "", "from __future__ import annotations", "",
        import_line,
        f"from models.types import {', '.join(used)}", "", "",
        f"class {spec['model']}(Model):",
        f'    """One row of the game\'s {spec["section"]} data."""', "",
    ]
    for fname, ftype in fields:
        at = columns[fname]
        if ftype in OPTIONAL:
            model_lines.append(
                f"    {snake(fname)}: {OPTIONAL[ftype]} | None = "
                f"{helper}({at}, default=None)"
            )
        else:
            model_lines.append(f"    {snake(fname)}: {kind(fname, ftype)} = {helper}({at})")
    model_lines += ["", "    class Meta:", f"        width = {spec['width']}"]
    if key_field:
        model_lines.append(f'        match_on = "{key_field}"')
        model_lines += ["", "    def render(self) -> str:", f"        return str(self.{key_field})"]
    model_lines.append("")

    if key_field:
        add = f"            self.add(str(row.{key_field}), row)"
    else:
        add = f'            self.add(f"{spec["key_template"].replace("{n}", "{index}")}", row)'

    repo_lines = [
        f'"""{concept}."""', "", "from __future__ import annotations", "",
        f"from models.{area.replace('/', '.')}.{module} import {spec['model']}",
        "from repos.base import Repository", "", "",
        f"class {spec['repo']}(Repository[{spec['model']}]):",
        f'    sections = ("{spec["section"]}",)',
        f'    category = "{spec["category"]}"', "",
        "    def build(self) -> None:",
        "        for index, raw in enumerate(self.section()):",
        "            try:",
        f"                row = {spec['model']}.from_row(raw)",
        "            except ValueError as error:",
        f'                self.version.problem(f"{spec["section"]} row {{index}}: {{error}}")',
        "                continue",
        add, "",
    ]

    if DRY_RUN:
        return
    for root, lines, suffix in (
        ("models", model_lines, ""),
        ("repos", repo_lines, "_repo"),
    ):
        path = NEW / root / area / f"{module}{suffix}.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        for parent in list(path.parents)[: len(area.split("/")) + 1]:
            if parent.is_relative_to(NEW / root) or parent == NEW / root:
                (parent / "__init__.py").touch()
        path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
