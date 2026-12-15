"""Publishing an update to the wiki: the plan, the sandbox pass and the chained run.

Three batches, always in this order: the changelog, the data pages of the
subjects that changed, and the images the changelog links and the wiki lacks.
Each goes through four steps, and the maintainer's go is the third:

1. **plan** -- each page the batch would change, against the live page. Nothing
   is sent.
2. **sandbox** -- each such page's new text under
   ``User:<account>/sandbox/<build>/<title>``, and one
   ``User:<account>/sandbox/<build>/Changes/<Batch>`` page listing every changed
   line: removed red, added green, context grey. What was written, and a digest
   of each page's text, is recorded beside the build's checklist.
3. the go: one confirmation for the batch.
4. **upload** -- the batch's own command (``wiki-upload --tree changes``,
   ``wiki-update``, ``wiki-files``) with ``--upload``. Refused unless the batch's
   sandbox record holds exactly the pages and texts that would be sent now. A
   chain of batches stops at the first that exits non-zero; each that succeeds
   is ticked on the checklist.

**Images have no sandbox**: ``File:`` pages are shared with every reader, so the
images' plan is their change list: the changelog sandbox copies' red file links,
and the build's new pictures the wiki lacks (``wiki-files --new-art``).

Nothing here writes a page outside the account's own sandbox: every sandbox
title is checked against :func:`sandbox_root` before it is sent. The live
writes are the existing commands', with their own checks.
"""

from __future__ import annotations

import hashlib
import html
import json
import subprocess
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from datetime import datetime
from difflib import unified_diff
from pathlib import Path
from typing import Any

from idleonwikibot.core.store import generated_files, update_checklist
from idleonwikibot.core.store.report import AT_THE_TIME
from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.changelog_page.page import held_written
from idleonwikibot.core.wiki.changelog_page.page import written as changelog_page_written
from idleonwikibot.core.wiki.changelog_page.titles import data_title
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.data_page import JSON_MODEL
from idleonwikibot.core.wiki.read_client import BATCH
from idleonwikibot.core.wiki.trees import Tree, folder_of, root_of
from idleonwikibot.core.wiki.update_plan import SENDS, Entry, State
from idleonwikibot.models._core.types import whole_or_float

#: The batches, in the order a chain runs them.
BATCHES = ("changelog", "subjects", "images")
#: The batches with a sandbox pass.
SANDBOXED = ("changelog", "subjects")
#: Unchanged lines shown around each change on the change list.
CONTEXT = 2
#: Rows of one page's table on the change list; the rest are counted.
MAX_ROWS = 300

#: The change list's colours: removed, added, context.
STYLES = {
    "-": ("background:#ffeef0", "color:#b31d28", "−"),
    "+": ("background:#e6ffed", "color:#22863a", "+"),
    " ": ("background:#f6f8fa", "color:#6a737d", ""),
    "@": ("background:#f1f8ff", "color:#6a737d", "…"),
}


class SandboxStale(Exception):
    """The batch's sandbox pass is missing, or is not what would be sent now."""


@dataclass(frozen=True, slots=True)
class Draft:
    """One page a batch changes: its live title, the text sent, the text there now."""

    title: str
    new: str
    #: The live text; None where the page does not exist.
    old: str | None
    #: A JSON data page: compared and shown laid out, as the wiki lays it out.
    json: bool = False
    #: Why the batch's command may still leave the page alone.
    note: str = ""


@dataclass
class Plan:
    """What one batch would change."""

    batch: str
    label: str
    drafts: list[Draft] = field(default_factory=list)
    #: Pages the batch's command holds back, each with why.
    held: list[str] = field(default_factory=list)


# ----------------------------------------------------------------------
# titles


def sandbox_root(account: str, label: str) -> str:
    """The account's sandbox for one build's publish."""
    return f"User:{account}/sandbox/{label}"


#: What a data page's sandbox copy is titled after: a title ending ``.json`` is saved as JSON,
#: which refuses the laid-out copy (:func:`sandbox_text`).
LAID_OUT = " (laid out)"


def sandbox_title(account: str, label: str, title: str) -> str:
    """The sandbox copy's title: a JSON page's is laid out as text, so it does not end ``.json``."""
    return f"{sandbox_root(account, label)}/{title}{LAID_OUT if title.endswith('.json') else ''}"


def changes_title(account: str, label: str, batch: str) -> str:
    return f"{sandbox_root(account, label)}/Changes/{batch.capitalize()}"


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


# ----------------------------------------------------------------------
# drafts


def changelog_drafts(wiki: Wiki, exported_root: Path, label: str) -> Plan:
    """The changelog pages whose live text differs from what ``wiki-upload`` sends.

    Raises:
        FileNotFoundError: If the build's changelog pages are not written.
        ValueError: If they were compared at the time, which ``wiki-upload``
            refuses to publish.
    """
    version_root = exported_root / label
    tree_root = generated_files.place(folder_of(version_root, Tree.CHANGES))
    if not tree_root.is_dir():
        raise FileNotFoundError(f"nothing written at {tree_root}; run `wiki-changes` first")
    if changes.read_mode(tree_root) == AT_THE_TIME:
        raise ValueError(
            f"{tree_root} was compared using {AT_THE_TIME}, which wiki-upload refuses to "
            f"publish. Re-derive both builds: python -m idleonwikibot wiki-changes <old> {label}"
        )
    hub = changes.hub_title(label)
    data = data_title(label)
    written = changelog_page_written(tree_root, label)
    omitted = upload.omitted_pages(generated_files.place(root_of(version_root)))
    plan = Plan("changelog", label)
    plan.held = [f"{title}: {why}" for title, why in omitted.items()]
    plan.held += [f"{name}: {why}" for name, why in held_written(tree_root).items()]
    sent = [(title, text) for title, text in written if title not in omitted]
    live = read_all(wiki, [title for title, _ in sent])
    for title, text in sent:
        old = live.get(title)
        if title == hub:
            # Written once and never edited: the page is one module call.
            if old is None:
                plan.drafts.append(Draft(title, text, None))
            continue
        if title == data:
            if old is None or json.loads(old) != json.loads(text):
                plan.drafts.append(Draft(title, text, old, json=True))
            continue
        new = upload.wrap(text, label)
        if old is not None and old.strip() == new.strip():
            continue
        note = "" if old is None or upload.is_ours(old) else (
            "a page the bot did not write: wiki-upload leaves it unless --adopt"
        )
        plan.drafts.append(Draft(title, new, old, note=note))
    return plan


def subjects_drafts(entries: Sequence[Entry], label: str) -> Plan:
    """The data pages ``wiki-update``'s plan sends, from that plan's entries."""
    plan = Plan("subjects", label)
    for one in entries:
        if one.state in SENDS:
            plan.drafts.append(Draft(
                one.page.title,
                one.page.text,
                one.live.text if one.live is not None else None,
                json=one.page.content_model == JSON_MODEL,
            ))
        elif one.state is not State.UNCHANGED:
            plan.held.append(f"{one.page.title}: {one.state.value}, {one.note}")
    return plan


def read_all(wiki: Wiki, titles: Sequence[str]) -> dict[str, str | None]:
    """Every page's live text, asked :data:`BATCH` at a time."""
    found: dict[str, str | None] = {}
    for start in range(0, len(titles), BATCH):
        found.update(wiki.read_many(titles[start:start + BATCH]))
    return found


# ----------------------------------------------------------------------
# the change list


def _laid_out(text: str | None, as_json: bool) -> list[str]:
    if text is None:
        return []
    if as_json:
        try:
            return json.dumps(json.loads(text, parse_float=whole_or_float), indent=1, ensure_ascii=False).splitlines()
        except json.JSONDecodeError:
            pass
    return text.splitlines()


def changed_lines(draft: Draft) -> list[tuple[str, str]]:
    """The draft's difference as ``(kind, line)`` (``-``, ``+``, `` `` context, ``@`` a gap); data 4.0 is 4, as stored."""
    old, new = _laid_out(draft.old, draft.json), _laid_out(draft.new, draft.json)
    found: list[tuple[str, str]] = []
    for line in unified_diff(old, new, n=CONTEXT, lineterm=""):
        if line.startswith(("---", "+++")):
            continue
        if line.startswith("@@"):
            found.append(("@", ""))
            continue
        found.append((line[:1] or " ", line[1:]))
    return found


def _cell(line: str) -> str:
    return f"<nowiki>{html.escape(line, quote=False)}</nowiki>" if line.strip() else "&nbsp;"


def change_list_text(plan: Plan, account: str) -> str:
    """The batch's ``Changes`` page: one table per page, every changed line."""
    out = [
        f"Every line {plan.label}'s {plan.batch} would change on the wiki. Removed lines are "
        f"red, added green, unchanged context grey. Nothing here is live.",
        "",
    ]
    if plan.held:
        out += ["== Held back ==", *(f"* <nowiki>{html.escape(one, quote=False)}</nowiki>" for one in plan.held), ""]
    for draft in plan.drafts:
        lines = changed_lines(draft)
        removed = sum(1 for kind, _ in lines if kind == "-")
        added = sum(1 for kind, _ in lines if kind == "+")
        out.append(f"== [[:{draft.title}]] ==")
        state = "a new page" if draft.old is None else f"{removed} lines removed, {added} added"
        out.append(f"Sandbox copy: [[{sandbox_title(account, plan.label, draft.title)}]]. {state}.")
        if draft.note:
            out.append(f"'''{draft.note}'''")
        out.append('{| class="wikitable" style="font-family:monospace;white-space:pre-wrap;width:100%"')
        for kind, line in lines[:MAX_ROWS]:
            row, colour, sign = STYLES[kind]
            out += [f'|- style="{row}"', f'| style="{colour};width:1em" | {sign}', f'| style="{colour}" | {_cell(line)}']
        out.append("|}")
        if len(lines) > MAX_ROWS:
            out.append(f"''and {len(lines) - MAX_ROWS} more lines; the sandbox copy holds the whole page.''")
        out.append("")
    if not plan.drafts:
        out.append("Nothing changes.")
    return "\n".join(out).rstrip() + "\n"


def sandbox_text(draft: Draft) -> str:
    """The sandbox copy: a data page as laid-out text, a wikitext page uncategorised."""
    if draft.json:
        laid = "\n".join(_laid_out(draft.new, True))
        return f"<pre>{html.escape(laid, quote=False)}</pre>\n"
    return draft.new.replace("[[Category:", "[[:Category:")


# ----------------------------------------------------------------------
# the sandbox pass and its record


def record_path(label: str, batch: str, root: Path = update_checklist.UPDATES_ROOT) -> Path:
    return root / label / f"{batch}.sandbox.json"


def write_sandbox(wiki: Wiki, plan: Plan, root: Path = update_checklist.UPDATES_ROOT) -> dict[str, Any]:
    """Write the plan's sandbox copies and its ``Changes`` page; record and return what was written.

    Raises:
        ValueError: If nobody is logged in, or a title falls outside the sandbox.
    """
    account = wiki.account
    if not account:
        raise ValueError("the sandbox pass needs a login: it writes under the account's own sandbox")
    inside = sandbox_root(account, plan.label) + "/"
    pages = {draft.title: sandbox_title(account, plan.label, draft.title) for draft in plan.drafts}
    listing = changes_title(account, plan.label, plan.batch)
    outside = [one for one in [*pages.values(), listing] if not one.startswith(inside)]
    if outside:
        raise ValueError(f"refused: outside {inside}: {outside}")
    summary = f"Sandbox pass: {plan.label} {plan.batch}"
    for draft in plan.drafts:
        wiki.edit(pages[draft.title], sandbox_text(draft), summary)
        print(f"  wrote {pages[draft.title]}")
    wiki.edit(listing, change_list_text(plan, account), summary)
    print(f"  wrote {listing}")
    record = {
        "label": plan.label,
        "batch": plan.batch,
        "account": account,
        "written": datetime.now().isoformat(timespec="seconds"),
        "changes": listing,
        "pages": {draft.title: digest(draft.new) for draft in plan.drafts},
        "sandbox": pages,
    }
    path = record_path(plan.label, plan.batch, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


def plan_path(label: str, batch: str, root: Path = update_checklist.UPDATES_ROOT) -> Path:
    return root / label / f"{batch}.plan.json"


def write_plan(plan: Plan, root: Path = update_checklist.UPDATES_ROOT) -> dict[str, Any]:
    """Record the plan for the update page: each page, its lines removed and added."""
    pages = []
    for draft in plan.drafts:
        lines = changed_lines(draft)
        pages.append({
            "title": draft.title,
            "new": draft.old is None,
            "removed": sum(1 for kind, _ in lines if kind == "-"),
            "added": sum(1 for kind, _ in lines if kind == "+"),
            "note": draft.note,
        })
    record = {
        "label": plan.label,
        "batch": plan.batch,
        "written": datetime.now().isoformat(timespec="seconds"),
        "pages": pages,
        "held": plan.held,
    }
    path = plan_path(plan.label, plan.batch, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


def load_plan(label: str, batch: str, root: Path = update_checklist.UPDATES_ROOT) -> dict[str, Any] | None:
    path = plan_path(label, batch, root)
    if not path.is_file():
        return None
    held: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return held


def load_record(label: str, batch: str, root: Path = update_checklist.UPDATES_ROOT) -> dict[str, Any] | None:
    path = record_path(label, batch, root)
    if not path.is_file():
        return None
    held: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return held


def check_sandboxed(plan: Plan, root: Path = update_checklist.UPDATES_ROOT) -> None:
    """Refuse unless the batch's sandbox pass holds exactly what would be sent now.

    Raises:
        SandboxStale: Naming the pages that differ.
    """
    record = load_record(plan.label, plan.batch, root)
    if record is None:
        raise SandboxStale(f"{plan.batch} has no sandbox pass for {plan.label}: run wiki-publish --sandbox first")
    now = {draft.title: digest(draft.new) for draft in plan.drafts}
    held: dict[str, str] = record.get("pages", {})
    moved = sorted(title for title in now.keys() | held.keys() if now.get(title) != held.get(title))
    if moved:
        raise SandboxStale(
            f"{plan.batch}'s sandbox pass ({record.get('written')}) is not what would be sent now; "
            f"run wiki-publish --sandbox again. Differs: {', '.join(moved[:10])}"
            + (f" and {len(moved) - 10} more" if len(moved) > 10 else "")
        )


def image_pages(label: str, root: Path = update_checklist.UPDATES_ROOT) -> list[str]:
    """The changelog's sandbox copies, whose red file links are the images to send.

    Raises:
        SandboxStale: If the changelog has no sandbox pass.
    """
    record = load_record(label, "changelog", root)
    if record is None:
        raise SandboxStale(f"the images come from the changelog's sandbox copies: run wiki-publish --sandbox --batch changelog for {label} first")
    return sorted(record.get("sandbox", {}).values())


# ----------------------------------------------------------------------
# the chain


def command_for(batch: str, label: str, upload_now: bool, images_from: Sequence[str] = (),
                passed: Sequence[str] = ()) -> list[str]:
    """The existing command a batch runs, as an argv; ``passed`` is ``--api``/``--credentials``."""
    base = [sys.executable, "-m", "idleonwikibot"]
    flag = ["--upload"] if upload_now else []
    if batch == "changelog":
        return [*base, "wiki-upload", "--tree", "changes", "--version", label, *passed, *flag,
                *(["--yes"] if upload_now else [])]
    if batch == "subjects":
        return [*base, "wiki-update", "--version", label, *passed, *flag]
    if batch == "images":
        return [*base, "wiki-files", "--version", label, "--new-art", "--red-links-from", *images_from, *passed, *flag]
    raise KeyError(f"{batch!r} is not a batch; the batches are {BATCHES}")


def ordered(batches: Sequence[str]) -> list[str]:
    """The batches asked for, in the order a chain runs them."""
    unknown = [one for one in batches if one not in BATCHES]
    if unknown:
        raise KeyError(f"not a batch: {unknown}; the batches are {BATCHES}")
    return [one for one in BATCHES if one in batches]


def run_chain(
    label: str,
    argvs: Sequence[tuple[str, list[str]]],
    run: Callable[[list[str]], int] = lambda argv: subprocess.call(argv),
    root: Path = update_checklist.UPDATES_ROOT,
) -> int:
    """Run each batch's command in turn; stop at the first that exits non-zero.

    Each batch that exits 0 is ticked on the build's checklist.
    """
    for at, (batch, argv) in enumerate(argvs):
        print(f"== {batch}: {' '.join(argv[2:])}", flush=True)
        code = run(argv)
        if code != 0:
            rest = [one for one, _ in argvs[at + 1:]]
            print(f"STOPPED at {batch} (exit {code}). Not run: {', '.join(rest) or 'nothing'}.")
            return code
        update_checklist.mark(label, batch, True, root)
        print(f"{batch}: done, ticked on {label}'s checklist", flush=True)
    return 0


__all__ = [
    "BATCHES",
    "SANDBOXED",
    "Draft",
    "Plan",
    "SandboxStale",
    "change_list_text",
    "changed_lines",
    "changelog_drafts",
    "changes_title",
    "check_sandboxed",
    "command_for",
    "image_pages",
    "load_plan",
    "load_record",
    "ordered",
    "read_all",
    "run_chain",
    "sandbox_root",
    "sandbox_text",
    "sandbox_title",
    "subjects_drafts",
    "write_plan",
    "write_sandbox",
]
