"""Turn labels into the files a save writes, show them, and write them.

A save is planned whole before anything touches the disk: every file's new
text is computed, and a plan that cannot be written -- labels with problems, a
new table whose files already exist -- is refused with every reason at once.
The plan is also the preview: each file it changes is shown as a diff against
what is there.

**A new table** writes its model, repository and test, and refuses to overwrite
any of them. **An existing repository** has its model's field lines and its
repository's key or ``never_shown`` edited in place (:mod:`.existing`), and a
rename is recorded in ``renamed.toml``. Both add the side-list entries their
labels ask for and a change note under ``.claude/changes/``.
"""

from __future__ import annotations

import difflib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.tools.labelling import existing, render, side_lists
from idleonwikibot.core.tools.labelling.evidence import ColumnEvidence
from idleonwikibot.core.tools.labelling.existing import Opened
from idleonwikibot.core.tools.labelling.labels import (
    ITEM_REPOSITORIES,
    TableLabels,
    problems,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.registry import by_name

NAMES = PACKAGE_ROOT / "overrides" / "names"
RENAMED = NAMES / "renamed.toml"
BONUS_FIELDS = NAMES / "bonus_fields.toml"
ITEM_ROUTES = NAMES / "item_routes.toml"
CHANGES = REPO_ROOT / ".claude" / "changes"


class Refused(Carried, ValueError):
    """The labels cannot be saved; :attr:`reasons` says every reason."""

    def __init__(self, reasons: list[str]) -> None:
        self.reasons = reasons
        super().__init__("; ".join(reasons))


@dataclass(slots=True)
class SavePlan:
    """Every file a save writes, with its text before and after."""

    after: dict[Path, str] = field(default_factory=dict)
    before: dict[Path, str] = field(default_factory=dict)
    #: Lines outside the edited files that may read a renamed field.
    readers: list[str] = field(default_factory=list)
    #: Python files written, and the reader files mypy checks beside them.
    python: list[Path] = field(default_factory=list)
    #: The model file the plan writes, whose planned text the preview compiles.
    model_path: Path | None = None

    def change(self, path: Path, text: str) -> None:
        """Plan ``path`` to hold ``text``, remembering what it held first."""
        if path not in self.before:
            self.before[path] = path.read_text(encoding="utf-8") if path.is_file() else ""
        self.after[path] = text

    def current(self, path: Path) -> str:
        """The text a later step builds on: planned, else on disk."""
        if path in self.after:
            return self.after[path]
        return path.read_text(encoding="utf-8") if path.is_file() else ""

    def diffs(self) -> dict[str, str]:
        """Each changed file's unified diff, by its path in the checkout."""
        shown = {}
        for path, text in self.after.items():
            old = self.before.get(path, "")
            if old == text:
                continue
            name = path.relative_to(REPO_ROOT).as_posix()
            shown[name] = "".join(
                difflib.unified_diff(
                    old.splitlines(keepends=True),
                    text.splitlines(keepends=True),
                    f"a/{name}",
                    f"b/{name}",
                )
            )
        return shown


def plan_new(
    labels: TableLabels, data: Any, evidence: dict[int, ColumnEvidence]
) -> SavePlan:
    """The plan for a table no repository reads yet; ``data`` is the whole section.

    Raises:
        Refused: With every problem in the labels, and every file that exists.
    """
    reasons = problems(labels)
    module = render.snake(labels.name)
    folder = labels.area.replace(".", "/")
    model_path = PACKAGE_ROOT / "models" / folder / f"{module}.py"
    repo_path = PACKAGE_ROOT / "repos" / folder / f"{module}_repo.py"
    test_path = REPO_ROOT / "tests" / f"test_{module}.py"
    if not (PACKAGE_ROOT / "models" / folder / "__init__.py").is_file():
        reasons.append(f"models/{folder}/ is not a package; pick an existing place folder")
    taken = [path for path in (model_path, repo_path, test_path) if path.exists()]
    reasons.extend(f"{path.relative_to(REPO_ROOT).as_posix()} already exists" for path in taken)
    if reasons:
        raise Refused(reasons)
    plan = SavePlan()
    plan.change(model_path, render.model_source(labels))
    plan.change(repo_path, render.repository_source(labels))
    plan.change(test_path, render.test_source(labels, data))
    plan.python = [model_path, repo_path, test_path]
    plan.model_path = model_path
    _side_lists(plan, labels, evidence, {})
    rows = max((one.count for one in evidence.values()), default=0)
    _change_note(
        plan,
        module,
        "minor",
        f"- New repository `{labels.repository}` ({labels.system or 'no system yet'}), "
        f"from `{labels.section}`: {rows} rows, {len(labels.exported())} fields.",
    )
    return plan


def plan_existing(
    opened: Opened, wanted: TableLabels, evidence: dict[int, ColumnEvidence]
) -> SavePlan:
    """The plan for an existing repository, edited in place.

    Raises:
        Refused: With every problem in the labels, or a change the screen
            does not make (a removed field, a hand-written key).
    """
    model = _repository_class(opened.labels).model_class()
    before = {one.index: one for one in opened.labels.columns}
    after = {one.index: one for one in wanted.columns}
    settled = frozenset(index for index, one in before.items() if after.get(index) == one)
    reasons = problems(wanted)
    if reasons:
        raise Refused(reasons)
    plan = SavePlan()
    renamed = existing.renames(opened, wanted)
    try:
        model_text = existing.apply(
            opened.model_path.read_text(encoding="utf-8"), existing.field_edits(opened, wanted)
        )
        repo_text = existing.repository_text(
            opened, wanted, opened.repo_path.read_text(encoding="utf-8")
        )
    except ValueError as error:
        raise Refused([str(error)]) from None
    for old, new in renamed.items():
        model_text = existing.rename_attributes(model_text, old, new)
        repo_text = existing.rename_attributes(repo_text, old, new)
        plan.readers.extend(existing.other_readers(model, _repository_class(wanted), old))
    plan.change(opened.model_path, model_text)
    plan.change(opened.repo_path, repo_text)
    plan.python = [opened.model_path, opened.repo_path]
    plan.model_path = opened.model_path
    plan.python.extend(
        sorted({REPO_ROOT / line.split(":", 1)[0] for line in plan.readers})
    )
    exported = {_exported(model, old): to_camel(new) for old, new in renamed.items()}
    if exported:
        plan.change(
            RENAMED, side_lists.add_field_renames(plan.current(RENAMED), wanted.repository, exported)
        )
    _side_lists(plan, wanted, evidence, exported)
    notes = [
        f"- `{wanted.repository}`: `{old}` is renamed `{new}`, recorded in "
        f"`overrides/names/renamed.toml`."
        for old, new in exported.items()
    ]
    changed = [one for one in wanted.columns if one.index not in settled and one.index in before]
    if changed and not notes:
        notes.append(
            f"- `{wanted.repository}`: columns {', '.join(str(one.index) for one in changed)} "
            f"relabelled."
        )
    added = [one for one in wanted.exported() if one.index not in before]
    notes.extend(
        f"- `{wanted.repository}` exports column {one.index} as `{to_camel(one.name)}`."
        for one in added
    )
    if wanted.never_shown != opened.labels.never_shown:
        notes.append(f"- `{wanted.repository}` declares the rows the game never shows.")
    _change_note(plan, render.snake(wanted.name), "patch", "\n".join(notes) or "- Relabelled.")
    return plan


def _repository_class(labels: TableLabels) -> type[AnyRepository]:
    return by_name(labels.repository)


def _exported(model: type[Model], name: str) -> str:
    """A field's exported (camelCase) name, its alias where it has one."""
    field_info = model.model_fields.get(name)
    return (field_info.alias if field_info and field_info.alias else None) or to_camel(name)


def _side_lists(
    plan: SavePlan,
    labels: TableLabels,
    evidence: dict[int, ColumnEvidence],
    renamed: dict[str, str],
) -> None:
    """The `bonus_fields.toml` and `item_routes.toml` changes the labels ask for."""
    bonus = plan.current(BONUS_FIELDS)
    if renamed:
        bonus = side_lists.rename_bonus_paths(bonus, labels.repository, renamed)
    for one in labels.exported():
        if one.bonus is None:
            continue
        seen = evidence.get(one.index)
        entry = side_lists.BonusEntry(
            repository=labels.repository,
            path=to_camel(one.name),
            verdict=one.bonus.verdict,
            shape=one.bonus.shape,
            rows=seen.texts if seen else 0,
            marked=seen.marked if seen else 0,
            reason=one.bonus.reason,
        )
        bonus = side_lists.add_bonus_field(bonus, entry)
    if bonus != plan.current(BONUS_FIELDS):
        plan.change(BONUS_FIELDS, bonus)
    routes = plan.current(ITEM_ROUTES)
    if renamed:
        routes = side_lists.rename_route_fields(routes, labels.repository, renamed)
    items = [one for one in labels.exported() if one.refers in ITEM_REPOSITORIES]
    if items and labels.route is not None:
        sample = len(
            {
                value
                for one in items
                for value, _ in (evidence[one.index].values if one.index in evidence else [])
            }
        )
        routes = side_lists.add_route(
            routes,
            side_lists.RouteEntry(
                repository=labels.repository,
                verdict=labels.route.verdict,
                fields=", ".join(to_camel(one.name) for one in items),
                sample=sample,
                reason=labels.route.reason,
            ),
        )
    if routes != plan.current(ITEM_ROUTES):
        plan.change(ITEM_ROUTES, routes)


def _change_note(plan: SavePlan, module: str, bump: str, bullets: str) -> None:
    """The release-notes fragment; a later save of the same table adds its bullets."""
    path = CHANGES / f"labelled-{module.replace('_', '-')}.md"
    held = plan.current(path)
    if held:
        plan.change(path, held.rstrip("\n") + "\n" + bullets + "\n")
        return
    plan.change(
        path,
        "---\n"
        f"task: labelled-{module.replace('_', '-')}\n"
        f"bump: {bump}\n"
        "format: true\n"
        "renderer: false\n"
        "---\n"
        f"{bullets}\n",
    )


def write(plan: SavePlan) -> list[Path]:
    """Write every planned file; the paths written."""
    written = []
    for path, text in plan.after.items():
        if plan.before.get(path) == text:
            continue
        # A file keeps the line endings it has on disk, so nothing but the
        # edited lines differs byte for byte.
        ending = "\r\n" if path.is_file() and b"\r\n" in path.read_bytes() else "\n"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline=ending)
        written.append(path)
    return written


__all__ = ["Refused", "SavePlan", "plan_existing", "plan_new", "write"]
