"""The update page of one build: its checklist, what is new, changed and broken, and publishing.

Read from what the update and the commands after it wrote -- ``update_report.json``,
``not_yet_read.json``, the fact histories, the publish plans and sandbox records
under ``generated/updates/<label>/`` -- and nothing is computed here that takes
longer than reading them. Every entry carries the link to where it is fixed:
a new table to Label, new code to Capture, a refused fact to ``/facts/code``,
a repository with a new problem to Data.

**The checklist resumes.** Measured steps are measured on every draw; the
publishes are ticked by the run that did them (:mod:`core.app.publish`) and kept
in ``checklist.json``, so a half-done update opens on the first step not done.

The question button files a column or a fact on the developer question list
(``overrides/tables/written_questions.toml``), refused as the report refuses it
when the text uses this project's own words.
"""

from __future__ import annotations

import json
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.app import commit_view, publish
from idleonwikibot.core.cli.common import api_for
from idleonwikibot.core.coverage.not_yet_read import NotYetRead
from idleonwikibot.core.coverage.not_yet_read import load as load_lists
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT
from idleonwikibot.core.extract.fact_history import load as load_history
from idleonwikibot.core.store import update_checklist
from idleonwikibot.core.store.update_report import UpdateReport, load_report
from idleonwikibot.core.tools.reports.question_renderers import check_vocabulary
from idleonwikibot.facts._core.registry import all_facts
from idleonwikibot.repos._core.overrides import path_of


@dataclass(frozen=True, slots=True)
class StepState:
    """One checklist step as drawn."""

    key: str
    title: str
    done: bool
    measured: bool
    #: When it was ticked, for a stored step.
    when: str | None = None
    #: What was measured, or why it is not done.
    note: str = ""
    #: Where it is done.
    href: str = ""


@dataclass
class UpdatePage:
    """Everything the update page draws for one build."""

    label: str
    steps: list[StepState] = field(default_factory=list)
    report: UpdateReport | None = None
    lists: NotYetRead | None = None
    changed_facts: list[str] = field(default_factory=list)
    lost_facts: list[str] = field(default_factory=list)
    #: Each batch's last plan, as ``wiki-publish`` recorded it; None where never planned.
    plans: dict[str, dict[str, Any] | None] = field(default_factory=dict)
    #: Each batch's sandbox record; None where there is no sandbox pass.
    sandboxes: dict[str, dict[str, Any] | None] = field(default_factory=dict)
    #: Why something the page reads is not there, each with the command that writes it.
    missing: list[str] = field(default_factory=list)

    @property
    def next_step(self) -> str | None:
        return next((one.key for one in self.steps if not one.done), None)

    @property
    def publishing_left(self) -> bool:
        """Whether a step only a publish or a hand ticks is still open."""
        return any(not one.done for one in self.steps if not one.measured)

    @property
    def done(self) -> int:
        return sum(1 for one in self.steps if one.done)


def page(label: str, exported_root: Path, repo_root: Path,
         updates_root: Path = update_checklist.UPDATES_ROOT,
         history_root: Path = HISTORY_ROOT) -> UpdatePage:
    """The update page of a captured build."""
    found = UpdatePage(label)
    try:
        found.report = load_report(label, exported_root)
    except FileNotFoundError:
        found.missing.append(f"no update report: python -m idleonwikibot update-report --version {label}")
    try:
        found.lists = load_lists(label, exported_root)
    except FileNotFoundError:
        found.missing.append(f"no Not yet read lists: python -m idleonwikibot not-yet-read --version {label}")
    unread, found.changed_facts, found.lost_facts = _facts(label, history_root)
    for batch in publish.BATCHES:
        found.plans[batch] = publish.load_plan(label, batch, updates_root)
        found.sandboxes[batch] = publish.load_record(label, batch, updates_root)
    found.steps = _steps(found, unread, repo_root, updates_root)
    return found


def _facts(label: str, root: Path) -> tuple[list[str], list[str], list[str]]:
    """The facts with no read of ``label``, those whose value changed on it, those lost on it."""
    unread, changed, lost = [], [], []
    for fact in all_facts():
        history = load_history(fact.name, root)
        if history is None or not any(one.label == label for one in history.builds):
            unread.append(fact.name)
            continue
        if any(build == label for _, build in history.changes()):
            changed.append(fact.name)
        if label in history.lost():
            lost.append(fact.name)
    return unread, changed, lost


def _steps(found: UpdatePage, unread: list[str], repo_root: Path, updates_root: Path) -> list[StepState]:
    label = found.label
    stored = update_checklist.load(label, updates_root)
    version = f"version={label}"
    states: list[StepState] = []
    for step in update_checklist.STEPS:
        if step.key == "captured":
            states.append(StepState(step.key, step.title, True, True, note=f"{label} is in the archive", href="/"))
        elif step.key == "tables":
            new = [one.name for one in found.lists.sections if one.new] if found.lists else None
            states.append(StepState(
                step.key, step.title, new == [], True,
                note="no lists to count" if new is None else f"{len(new)} new table(s) no repository reads",
                href=f"/not-yet-read/tables?{version}&new=1",
            ))
        elif step.key == "facts":
            states.append(StepState(
                step.key, step.title, not unread, True,
                note=f"{len(unread)} fact(s) not read on {label}" if unread else "every fact read",
                href="/commands/facts-history",
            ))
        elif step.key == "committed":
            try:
                left = len(commit_view.changes(repo_root))
            except commit_view.Refused as error:
                left, why = -1, str(error)
            states.append(StepState(
                step.key, step.title, left == 0, True,
                note=why if left < 0 else f"{left} changed file(s)" if left else "nothing to commit",
                href="/commit",
            ))
        else:
            when = stored.ticked.get(step.key)
            states.append(StepState(
                step.key, step.title, when is not None, False, when=when,
                note="ticked by its publish, or by hand", href=f"#publish-{step.key}",
            ))
    return states


def page_url() -> str:
    """The wiki's page address, a title short: the wiki this checkout talks to."""
    return api_for(None).removesuffix("api.php") + "index.php?title="


# ----------------------------------------------------------------------
# the question button


class QuestionRefused(ValueError):
    """The question cannot be filed: a field is empty, or it uses this project's words."""


QUESTION_KEYS = ("about", "ask", "known", "underived")


def file_question(payload: dict[str, Any], path: Path | None = None) -> dict[str, str]:
    """Append one question to the written question list; return it as filed.

    Raises:
        QuestionRefused: If a field is empty, the text names this project's own
            things, or the file no longer reads afterwards (it is then restored).
    """
    target = path or path_of("written_questions")
    entry = {key: " ".join(str(payload.get(key, "")).split()) for key in QUESTION_KEYS}
    empty = [key for key, value in entry.items() if not value]
    if empty:
        raise QuestionRefused(f"every question needs {', '.join(QUESTION_KEYS)}; empty: {', '.join(empty)}")
    words = check_vocabulary(" ".join(entry[key] for key in ("about", "ask", "known")))
    if words:
        raise QuestionRefused(
            f"the question goes to someone who has never seen this project; it names: {', '.join(sorted(set(words)))}"
        )
    before = target.read_text(encoding="utf-8")
    block = "\n[[question]]\n" + "".join(f"{key} = {json.dumps(entry[key], ensure_ascii=False)}\n" for key in QUESTION_KEYS)
    target.write_text(before.rstrip("\n") + "\n" + block, encoding="utf-8")
    try:
        tomllib.loads(target.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        target.write_text(before, encoding="utf-8")
        raise QuestionRefused(f"the entry would not read back, so nothing was filed: {error}") from error
    return entry


__all__ = ["QUESTION_KEYS", "QuestionRefused", "StepState", "UpdatePage", "file_question", "page", "page_url"]
