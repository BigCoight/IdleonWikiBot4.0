"""Port row-shaped repositories from a 3.0 tree into 4.0.

Two mappings are accepted, and nothing else:

* ``Model.fromList(row)`` -- field declaration order is the column order.
* ``Model(field=row[N], ...)`` -- each field names its own column, which is
  stronger evidence than fromList because the mapping is stated, not implied.

A field computed from anything other than a plain column means the mapping cannot
be trusted, so the repository is skipped and listed for hand-porting. That check is
what keeps `DivinityGodRepo` from being auto-generated wrongly: its bonuses come from a
different row, indexed by one of its own columns.

**Every candidate the survey cannot generate is recorded with a reason.** Dropped
through unrecorded ``continue``s instead, a repository with a dependency, or two
sections, or a nested section simply vanishes: on the 165-repository fork that is
38 reported and 127 not, which describes a third-ported project as nearly
finished. The survey knows nothing about what 4.0 already has; that is
`tools/port_coverage`'s question, and mixing the two hides the gap.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths

#: Where generated models and repositories are written -- inside the package,
#: because they are code. The sections they are generated *from* are not:
#: they live under `generated/`, which is why this is not one root.
NEW = paths.PACKAGE_ROOT
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')

#: Set by :func:`survey`; module level so the helpers can read them.
FORK = paths.REPO_ROOT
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


@dataclass(frozen=True)
class Candidate:
    """One repository in the source tree, as read off its file.

    Parsed rather than imported: a 3.0 repository imports `pywikibot` and reaches
    for a `CodeReader` at class level, so importing the tree to inspect it would
    need the tree's own dependencies and a parsed bundle.
    """

    #: The file stem, which is how this tracker and `overrides/names/port_map.toml`
    #: name a source repository.
    repo: str
    #: The class inside that file. Usually the same; 8 of the fork's 165 files
    #: differ -- `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`, and
    #: `NPCNoteRepo.py` holds `NpcNoteRepo`. Dependency edges are written in
    #: *class* names, so matching on the stem alone loses those eight.
    cls_name: str
    area: str
    category: str
    model: str | None
    #: The names the repository asks its `CodeReader` for.
    aliases: tuple[str, ...]
    #: Those names resolved to the function the extractor writes a section for.
    #: A `None` entry is an alias the fork's own `CodeReader` does not define.
    sections: tuple[str | None, ...]
    depends_on: tuple[str, ...]
    body: str
    text: str


@dataclass
class Spec:
    """A repository the generator can emit, and everything `emit` needs."""

    concept: str
    model: str
    repo: str
    area: str
    category: str
    section: str
    #: Field name and the type the fork declared for it, in declaration order.
    fields: list[tuple[str, str]]
    #: Which column of the row each field reads.
    columns: dict[str, int]
    #: Columns per row, which the generated model asserts on every row it builds.
    width: int
    #: The column the rows are keyed by, or ``None`` when they are keyed by
    #: position -- which is not a fallback but a statement that the game indexes
    #: into this table.
    key_col: int | None
    #: How to build a key when there is no key column, with ``{n}`` for the index.
    key_template: str | None
    entries: int
    #: Fields that hold a short category label rather than prose, and so take
    #: ``TitleText``. ``DisplayText`` is the default because capitalising prose
    #: damages it -- ``RIP Tide`` became ``Rip Tide`` on 34 monster names.
    titled: set[str] = field(default_factory=set)


def clean_type(declared: str) -> str:
    """Strip the trailing comment the fork writes after some field types.

    It annotates fields as ``costBase: Integer  # Index 1 - Cost to purchase``,
    which is helpful to a reader and confusing to a parser.
    """
    return declared.split("#", 1)[0].strip()


def snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower().replace("__", "_")


def section_map() -> dict[str, str]:
    """The source's own alias-to-section table, read off its `CodeReader`.

    ``addSection`` is given the text to search the bundle for and the alias the
    repositories then use. Usually the text is ``Name = function ()``, so the
    section name is its first word. Twice it is the section name outright --
    ``addSection("scripts.MonsterDefinitions", "Enemies")`` -- and missing that
    form left `EnemyDetailsRepo` looking sectionless, which is enough to hide the
    fact that 4.0's `MonsterRepo` is the same table.
    """
    out: dict[str, str] = {}
    for line in (FORK / "helpers/CodeReader.py").read_text(encoding="utf-8").splitlines():
        m = re.search(r"addSection\((.*)\)\s*$", line.strip())
        if not m:
            continue
        strs = STRING.findall(m.group(1))
        if len(strs) < 2:
            continue
        marker = strs[0].replace('\\"', '"')
        fm = re.match(r"^(\w+)\s*=\s*(?:function|new)", marker)
        if fm:
            out[strs[1]] = fm.group(1)
        elif re.fullmatch(r"\w+(?:\.\w+)+", marker):
            out[strs[1]] = marker
    return out


def candidates(source: Path) -> list[Candidate]:
    """Every repository in a 3.0 tree, with what it reads and what it needs.

    Raises:
        FileNotFoundError: If the tree has no ``repositories/`` directory. A path
            that is not a 3.0 tree returning an empty survey would read as full
            coverage, which is the plausible-looking answer the first principle
            forbids.
    """
    global FORK
    FORK = source
    root = source / "repositories"
    if not root.is_dir():
        raise FileNotFoundError(f"{source} has no repositories/ directory")

    sections = section_map()
    found: list[Candidate] = []
    for path in sorted(root.rglob("*Repo.py")):
        text = path.read_text(encoding="utf-8")
        gm = re.search(r"def getSections\(cls\)[^:]*:\s*return \[(.*?)\]", text, re.S)
        aliases = tuple(re.findall(r'"([^"]+)"', gm.group(1))) if gm else ()
        cat = re.search(r'def getCategory\(cls\)[^:]*:\s*return "([^"]+)"', text)
        model = re.search(r"class \w+\(\w*Repository\[(\w+)\]", text)
        declared = re.findall(r"^class (\w+Repo)\(", text, re.M)
        area = path.parent.relative_to(root).as_posix()
        found.append(
            Candidate(
                repo=path.stem,
                cls_name=declared[0] if declared else path.stem,
                area=area.removeprefix("misc/") if area.startswith("misc/") else area,
                category=cat.group(1) if cat else "Misc",
                model=model.group(1) if model else None,
                aliases=aliases,
                sections=tuple(sections.get(a) for a in aliases),
                depends_on=tuple(
                    sorted(
                        {
                            d
                            for d in re.findall(r"(\w+Repo)\.initialise", text)
                            if d != path.stem
                        }
                    )
                ),
                body=text.split("def generateRepo", 1)[-1],
                text=text,
            )
        )
    return found


def model_fields(model: str) -> list[tuple[str, str]] | None:
    """The fields the fork declares for one model, in declaration order.

    Looked up by filename first and by class declaration second, because the fork
    does not always name the file after the class it holds. ``None`` means the
    model was not found at all, which is a different answer from "found, and it
    has no fields" -- and only the second is safe to generate from.
    """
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


def column_map(
    body: str, fields: list[tuple[str, str]], titled: set[str]
) -> dict[str, int] | None:
    """Column per field from explicit keywords, or None if it cannot be trusted.

    Every field must be read from the *same* array. `DivinityGodRepo` is the reason:
    it reads some fields from the current row and others from `data[bonusIndex]`,
    a different row entirely, so treating both as columns of one row would map
    one god's bonuses onto another.
    """
    pairs = re.findall(r"(\w+)\s*=\s*([^,\n]+)", body)
    mapping: dict[str, int] = {}
    sources: set[str] = set()
    for name, expr in pairs:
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
            mapping[name] = int(hit.group(2))
            if ".title()" in expr:
                titled.add(name)
    if len(sources) > 1:
        return None
    return mapping if {f for f, _ in fields} <= set(mapping) else None


def rows_of(section: str, version: str) -> list[list[str]] | str:
    """The section as a flat table of strings, or why it is not one."""
    path = paths.SECTIONS_ROOT / version / f"{section}.json"
    if not path.is_file():
        return f"section {section} not extracted in {version}"
    data = json.loads(path.read_text(encoding="utf-8"))
    if not (isinstance(data, list) and data and all(isinstance(r, list) for r in data)):
        return f"section {section} is not a list of rows"
    if not all(isinstance(x, str) for r in data for x in r):
        return f"section {section} holds nested values"
    rows: list[list[str]] = data
    return rows


def _mapping(
    cand: Candidate, model: str, fields: list[tuple[str, str]], titled: set[str]
) -> dict[str, int] | str:
    """Which column each field reads, or why that cannot be established."""
    # Explicit construction is checked first and wins. Several repositories call
    # `fromList` for the ordered view but build the keyed entry by hand --
    # `DivinityGodRepo` does exactly that -- so seeing `fromList` anywhere is not
    # evidence that the keyed mapping is positional.
    if re.search(model + r"\(\s*(?:\n|\w+\s*=)", cand.body):
        columns = column_map(cand.body, fields, titled)
        if columns is None:
            return "a field is computed, not read from a column"
        return columns
    if f"{model}.fromList(" in cand.body:
        return {f: i for i, (f, _) in enumerate(fields)}
    return "model is not built from the row"


def _key(cand: Candidate, columns: dict[str, int]) -> tuple[int | None, str | None] | str:
    """The column or template the repository keys on, or why it is unreadable."""
    km = re.search(r"cls\.add\(\s*(?:\w+\()?\s*(?:\w+\[(\d+)\]|\w+\.(\w+))", cand.text)
    if km and km.group(1) is not None:
        return int(km.group(1)), None
    if km and km.group(2) is not None and km.group(2) in columns:
        return columns[km.group(2)], None
    tm = re.search(r'cls\.add\(\s*f?"([^"]*\{n\}[^"]*)"', cand.text)
    if tm:
        return None, tm.group(1)
    return "key expression not recognised"


def _only_section(cand: Candidate) -> tuple[str, None] | tuple[None, str]:
    """The one section this repository reads, or why there is not exactly one.

    Returned as ``(section, None)`` or ``(None, reason)`` rather than a bare
    ``str | None``: both halves are strings, and a caller that got them the wrong
    way round would treat a complaint as a section name.
    """
    if cand.depends_on:
        count = len(cand.depends_on)
        plural = "repository" if count == 1 else "repositories"
        return None, f"depends on {count} {plural}: {', '.join(cand.depends_on)}"
    if not cand.aliases:
        return None, "declares no section"
    if len(cand.aliases) > 1:
        # Named by the section the extractor writes, not by the source's alias for
        # it. The two differ often enough -- `TalentNames` is `TalentIconNames` --
        # that reporting the alias sends a reader looking for a file that is not
        # there, and it disagrees with the section column beside it.
        named = ", ".join(
            resolved or f"{alias} (unresolved)"
            for resolved, alias in zip(cand.sections, cand.aliases, strict=True)
        )
        return None, f"reads {len(cand.aliases)} sections: {named}"
    if cand.sections[0] is None:
        return None, f"section alias {cand.aliases[0]!r} is not in the source's CodeReader"
    return cand.sections[0], None


def _model_of(cand: Candidate) -> tuple[str, list[tuple[str, str]]] | str:
    """The source model's name and its fields, or the reason there are none."""
    if cand.model is None:
        return "no model on the class declaration"
    fields = model_fields(cand.model)
    if not fields:
        return f"model {cand.model} not readable"
    unknown = sorted({t for _, t in fields if t not in TYPES and t not in OPTIONAL})
    if unknown:
        return f"types {unknown}"
    return cand.model, fields


def _spec(cand: Candidate, version: str) -> Spec | str:
    """The generator's verdict on one candidate: a spec, or the reason there is none.

    The checks are ordered cheapest-first and each returns its own sentence. The
    order matters for the tracker: a repository with three problems is reported
    under the first, so the reason a reader sees is the one they would hit first
    if they sat down to port it by hand.
    """
    found = _only_section(cand)
    if found[0] is None:
        return found[1]
    section = found[0]

    rows = rows_of(section, version)
    if isinstance(rows, str):
        return rows
    widths = sorted({len(r) for r in rows})
    if len(widths) != 1:
        return f"ragged widths {widths[:6]}"

    declared = _model_of(cand)
    if isinstance(declared, str):
        return declared
    model, fields = declared

    titled: set[str] = set()
    columns = _mapping(cand, model, fields, titled)
    if isinstance(columns, str):
        return columns
    if max(columns.values()) >= widths[0]:
        return f"column {max(columns.values())} beyond width {widths[0]}"

    key = _key(cand, columns)
    if isinstance(key, str):
        return key
    key_col, key_template = key

    return Spec(
        concept=cand.repo.removesuffix("Repo"),
        model=model,
        repo=cand.repo,
        area=cand.area,
        category=cand.category,
        section=section,
        fields=fields,
        columns=columns,
        width=widths[0],
        key_col=key_col,
        key_template=key_template,
        entries=len(rows),
        titled=titled,
    )


def survey(source: Path, version: str) -> tuple[list[Spec], dict[str, str]]:
    """Everything that can be ported automatically, and why the rest cannot.

    Returns a spec per generatable repository and a reason for **every** other
    candidate. The reasons are what `tools/port_coverage` groups by, so the
    tracker always reflects what this generator actually accepts rather than a
    second implementation of the same rules that can drift out of step.
    """
    global VERSION
    VERSION = version
    made: list[Spec] = []
    blocked: dict[str, str] = {}
    for cand in candidates(source):
        verdict = _spec(cand, version)
        if isinstance(verdict, Spec):
            made.append(verdict)
        else:
            blocked[cand.repo] = verdict
    return made, blocked


def ported() -> set[str]:
    """The repository classes 4.0 already has.

    Matched on the class name rather than the model's module stem, which is what
    the old check used. Two 4.0 files hold two repositories each, so the stem test
    reported `PostOfficeBoxUpgradeRepo`, `BreedingInfiniteTerritoryRepo` and
    `PoppyUpgradeRepo` as outstanding long after they were done.
    """
    from idleonwikibot.repos._core.registry import all_repositories

    return {repo.__name__ for repo in all_repositories()}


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

    made, blocked = survey(args.source, args.version)
    have = ported()
    fresh = [spec for spec in made if spec.repo not in have]
    for spec in fresh:
        emit(spec)

    verb = "generated" if args.write else "would generate"
    print(f"{verb} {len(fresh)} repositories ({len(made) - len(fresh)} already ported)")
    for spec in sorted(fresh, key=lambda s: (s.area, s.repo)):
        key = f"col{spec.key_col}" if spec.key_col is not None else "index"
        print(f"  {spec.repo:28} {spec.area:18} {spec.section:18} "
              f"n={spec.entries:5} w={spec.width:3} key={key}")
    print(f"\nblocked {len(blocked)} (need hand-porting or are already done)")
    for name, why in sorted(blocked.items()):
        print(f"  {name:28} {why}")


def emit(spec: Spec) -> None:
    """Write one repository's model and repository files, or print nothing.

    Split into four because it was four jobs: deciding what the generated fields
    are called and typed, rendering the model, rendering the repository, and
    putting them on disk. The naming decisions are shared by both files and were
    being made in the middle of building the first one.
    """
    names = _Names(spec)
    if DRY_RUN:
        return
    _write(spec, "models", names.module, "", _model_source(spec, names))
    _write(spec, "repos", names.module, "_repo", _repo_source(spec, names))


class _Names:
    """What the generated files call things, decided once for both of them."""

    def __init__(self, spec: Spec) -> None:
        self.spec = spec
        #: The module stem both files take their name from.
        self.module = snake(spec.concept)
        #: A field can be named `column` (SpelunkingUpgrade has one), which would
        #: shadow the helper. Import it under another name in that case.
        self.helper = (
            "at" if any(snake(f) == "column" for f, _ in spec.fields) else "column"
        )
        #: The field the rows are keyed by, if the section has one.
        self.key_field: str | None = None
        if spec.key_col is not None:
            self.key_field = next(
                (snake(f) for f, _ in spec.fields if spec.columns[f] == spec.key_col),
                None,
            )

    def kind(self, field_name: str, declared: str) -> str:
        """The model type one field is given, before any optional wrapper."""
        base = TYPES.get(declared) or OPTIONAL[declared]
        titled = field_name in self.spec.titled and base == "DisplayText"
        return "TitleText" if titled else base

    @property
    def used(self) -> list[str]:
        """Every type the model file has to import, in import order."""
        return sorted({self.kind(f, t) for f, t in self.spec.fields})


def _model_source(spec: Spec, names: _Names) -> list[str]:
    """The generated model file, as lines."""
    import_line = "from idleonwikibot.models._core.base import Model\nfrom idleonwikibot.models._core.columns import column"
    if names.helper != "column":
        import_line += " as at"

    lines = [
        f'"""{spec.concept}."""',
        "",
        "from __future__ import annotations",
        "",
        import_line,
        f"from idleonwikibot.models._core.types import {', '.join(names.used)}",
        "",
        "",
        f"class {spec.model}(Model):",
        f'    """One row of the game\'s {spec.section} data."""',
        "",
    ]
    for fname, ftype in spec.fields:
        at = spec.columns[fname]
        if ftype in OPTIONAL:
            lines.append(
                f"    {snake(fname)}: {OPTIONAL[ftype]} | None = "
                f"{names.helper}({at}, default=None)"
            )
        else:
            lines.append(
                f"    {snake(fname)}: {names.kind(fname, ftype)} = "
                f"{names.helper}({at})"
            )
    lines += ["", "    class Meta:", f"        width = {spec.width}"]
    if names.key_field:
        lines.append(f'        match_on = "{names.key_field}"')
        lines += [
            "",
            "    def render(self) -> str:",
            f"        return str(self.{names.key_field})",
        ]
    lines.append("")
    return lines


def _repo_source(spec: Spec, names: _Names) -> list[str]:
    """The generated repository file, as lines."""
    if names.key_field:
        add = f"            self.add(str(row.{names.key_field}), row)"
    else:
        template = (spec.key_template or "").replace("{n}", "{index}")
        add = f'            self.add(f"{template}", row)'

    area = spec.area.replace("/", ".")
    problem = f'self.version.problem(f"{spec.section} row {{index}}: {{error}}")'
    return [
        f'"""{spec.concept}."""',
        "",
        "from __future__ import annotations",
        "",
        f"from idleonwikibot.models.{area}.{names.module} import {spec.model}",
        "from idleonwikibot.repos._core.base import Repository",
        "from idleonwikibot.repos._core.places import Place",
        "",
        "",
        f"class {spec.repo}(Repository[{spec.model}]):",
        f'    sections = ("{spec.section}",)',
        '    place = Place("")',
        "",
        "    def build(self) -> None:",
        "        for index, raw in enumerate(self.section()):",
        "            try:",
        f"                row = {spec.model}.from_row(raw)",
        "            except ValueError as error:",
        f"                {problem}",
        "                continue",
        add,
        "",
    ]


def _write(spec: Spec, root: str, module: str, suffix: str, lines: list[str]) -> None:
    """Put one generated file on disk, with `__init__.py` above it where needed.

    Generated code is code, so it goes inside the package -- unlike the sections
    it was generated *from*, which live under `generated/`. :data:`NEW` is the
    package for that reason, and the two are one level apart.
    """
    path = NEW / root / spec.area / f"{module}{suffix}.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    for parent in list(path.parents)[: len(spec.area.split("/")) + 1]:
        if parent.is_relative_to(NEW / root) or parent == NEW / root:
            (parent / "__init__.py").touch()
    path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
