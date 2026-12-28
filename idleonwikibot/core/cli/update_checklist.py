"""``update-checklist`` -- everything a new build gained, broke, renamed and would change, read-only.

Run straight after ``update``. It reads the build and the one before it, builds the
data pages (nothing is written but the checklist file), compares each with the live
page, and prints one report a worker acts on: see :mod:`core.wiki.update_day` for its
parts. **Nothing is sent**; the wiki is only read, through ``api.php``.

The report is also written to ``.claude/context/updates/<build>-checklist.md`` and shown
in the app at ``/update-checklist?version=<build>``. ``--offline`` leaves out the parts that
read the wiki (the pages that would change, renames, pictures, notes).
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from functools import partial
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.bonuses import text_effect, unread_rows
from idleonwikibot.core.cli.checklist_parts import (
    Part,
    absorb,
    load_parts,
    run_parts,
    save_parts,
)
from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import bundle_for
from idleonwikibot.core.cli.wiki_data import (
    add_build_arguments,
    build_run,
    recorded_reads,
)
from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.update_report import UpdateReport, load_report, problems_at
from idleonwikibot.core.wiki import (
    animation_files,
    bonus_notes_check,
    data_pages,
    files,
    files_client,
    reads_map,
    update_checks,
    update_day,
    update_plan,
)
from idleonwikibot.core.wiki.changelog_page.page import held_written
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.version import Version

#: Where a build's review and checklist are kept.
UPDATES_DIR = paths.REPO_ROOT / ".claude" / "context" / "updates"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "update-checklist",
        help="Read-only checklist of a new build: what it gained, broke, renamed and would change on the wiki.",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    add_build_arguments(command)
    command.add_argument("--patch-notes", type=Path, help="The pasted patch notes, one note per line, to check against the build.")
    command.add_argument("--build-parts", type=Path, metavar="FILE", help="Only run the checks of the build alone, against --previous, and write what they found to FILE.")
    command.add_argument("--previous", help="With --build-parts: the build before it.")
    command.add_argument("--checks", type=Path, metavar="FILE", help="Take the checks of the build alone from FILE instead of running them.")
    command.add_argument("--offline", action="store_true", help="Leave out the parts that read the wiki.")
    command.add_argument("--json", action="store_true", help="Print the findings as JSON instead of markdown.")
    command.add_argument("--no-file", action="store_true", help="Do not write the checklist file.")
    add_api(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def _build(args: argparse.Namespace, label: str) -> Version:
    return keeping(Version(label, args.sections_root))


def _widths(version: Version) -> dict[str, int]:
    return update_day.section_widths({name: value_of(version, Shipped, name).values for name in version.available_sections()})


def _row_counts(root: Path) -> dict[str, int]:
    """Each repository's exported row count, by class name (the file's stem)."""
    counts: dict[str, int] = {}
    for file in generated_files.json_files(root, recursive=True):
        try:
            data = json.loads(generated_files.read_bytes(file))
        except (OSError, ValueError):
            continue
        counts[file.stem] = len(data) if isinstance(data, (dict, list)) else 0
    return counts


def _section_rows(version: Version, names: set[str]) -> dict[str, int]:
    rows: dict[str, int] = {}
    for name in names:
        if version.has_section(name):
            data = value_of(version, Shipped, name).values
            rows[name] = len(data) if isinstance(data, (dict, list)) else 1
    return rows


def _gathered(args: argparse.Namespace, report: UpdateReport, found: update_day.Findings) -> None:
    """The parts that read the two builds' files."""
    from idleonwikibot.repos._core.registry import all_repositories

    assert report.previous
    now, then = _build(args, found.label), _build(args, report.previous)
    found.gained = {
        "section": report.new_sections,
        "column": report.new_columns,
        "unnamed column": report.new_unnamed,
        "code": report.new_code,
    }
    found.gained = {kind: items for kind, items in found.gained.items() if items}
    repos = all_repositories()
    readers: dict[str, tuple[tuple[str, int], ...]] = {}
    for repo in repos:
        declared = 0
        with contextlib.suppress(TypeError, AttributeError, KeyError):
            declared = repo.model_class().expected_width()
        for section in repo.sections:
            readers[section] = (*readers.get(section, ()), (repo.__name__, declared))
    found.padding = update_day.hand_marked_padding(paths.PACKAGE_ROOT / "overrides")
    found.widths = update_day.width_changes(_widths(then), _widths(now), readers)

    map_ = recorded_reads(args, found.label)
    after_facts = set(now.fact_records())
    before_facts = set(then.fact_records())
    found.facts = update_day.fact_breaks(
        report.refused_facts, before_facts, after_facts, update_day.fact_readers(map_) if map_ else {},
        report.retired_facts,
    )
    found.retired = dict(report.retired_facts)
    if map_ is None:
        found.skipped["2. pages reading each fact"] = "no reads are recorded; run wiki-data once"

    before = _row_counts(args.exported_root / report.previous / "repo")
    after = _row_counts(args.exported_root / found.label / "repo")
    found.repositories = update_day.repository_counts(before, after, report.failed_repositories)
    sections_of = {
        repo.__name__: tuple(one for one in repo.sections if not one.startswith("_")) for repo in repos if repo.sections
    }
    sections_of = {name: one for name, one in sections_of.items() if one}
    names = {s for one in sections_of.values() for s in one}
    found.stalled = update_day.stalled(_section_rows(then, names), _section_rows(now, names), sections_of, before, after)
    found.held = held_written(generated_files.place(folder_of(args.exported_root / found.label, Tree.CHANGES)))
    found.refused_reads, found.new_account_reads = update_day.refused_reads(problems_at(generated_files.place(args.exported_root / found.label)))


def _costs(args: argparse.Namespace, found: update_day.Findings) -> None:
    """The pages priced from a cost rule that no longer build, and the cost rules no page reads."""
    from idleonwikibot.core.wiki import cost_checks

    now = _build(args, found.label)
    then = _build(args, found.previous) if found.previous else None
    found.cost_pages = cost_checks.refused_pages(now)
    found.cost_rules = cost_checks.unread_rules(now, then)


def _claims(args: argparse.Namespace, found: update_day.Findings) -> None:
    """The recorded claims about the game that this build contradicts."""
    from idleonwikibot.core.wiki import override_claims

    found.claims = override_claims.claims(_build(args, found.label))


def _ported(args: argparse.Namespace, found: update_day.Findings) -> None:
    """The rules ported by hand whose text in this build no longer holds what the port copies."""
    from idleonwikibot.core.logic.report import Decipherer
    from idleonwikibot.core.wiki import ported_rules

    resolved = bundle_for(Archive(args.archive_root), found.label)
    assert resolved.source is not None
    decipherer = Decipherer(found.label, bundle=resolved.source.data, sections_root=args.sections_root)
    found.claims += ported_rules.contradicted(decipherer) + ported_rules.contradicted_handlers(decipherer)


def _wiki_parts(args: argparse.Namespace, found: update_day.Findings) -> None:
    """The parts that read the wiki: pages that would change, renames, pictures and notes."""
    run = build_run(args)
    found.refused = dict(run.built.refused)
    wiki = Wiki(api_for(args.api))
    live = wiki.revisions([one.title for one in run.pages])
    classes = {one.title(): one for one in data_pages.declared()}
    index = None
    try:
        index = files.ImageIndex(generated_files.place(args.exported_root / found.label / "images"))
    except FileNotFoundError:
        found.skipped["6. matching sprites"] = "no images export for this build"

    def exists(batch: list[str]) -> set[str]:
        body = wiki._call({"action": "query", "titles": "|".join(f"File:{one}" for one in batch), "prop": "imageinfo"})  # noqa: SLF001
        return {files_client.bare_file(str(p["title"])) for p in body["query"]["pages"].values() if p.get("imageinfo")}

    for page in run.pages:
        revision = live.get(page.title)
        entry = update_plan.classify(page, revision, run.label, "", (), (), ())
        broken = run.built.broken.get(page.title)
        if entry.state is update_plan.State.UNCHANGED:
            found.unchanged += 1
            continue
        old_text = revision.text if revision else None
        changes = update_checks.table_changes(old_text, page.text) if old_text else []
        expected = run.changed is None or reads_map.must_build(run.built.reads, [page.title], run.changed) != {}
        flags = list(update_checks.flags(changes, expected))
        if broken:
            flags.append(f"reads {', '.join(broken)}, which this build lacks: the send holds it")
        lines = update_checks.describe(changes) or ["a new page"]
        found.pages.append(update_day.PageChange(page.title, entry.state.value, tuple(lines), tuple(flags)))
        if old_text:
            found.renames += update_day.renames(page.title, old_text, page.text)
        names = update_day.picture_names(old_text, page.text)
        for name in update_day.missing_pictures(names, exists):
            asset = "no sprite: no export of this build"
            if index is not None:
                candidate = index.named(name)
                asset = candidate.source if candidate.path else f"no sprite: {candidate.problem}"
            found.pictures.append(update_day.Picture(name, asset, page.title))
        subject = classes.get(page.title)
        if subject is not None and run.source is not None and old_text:
            found.notes += _notes(subject(run.source, run.label), wiki, old_text)
    _animations(args, found, wiki)
    _pages, repeats, found.undrawn_stats = bonus_notes_check.check_all(wiki)
    found.bonus_notes = [one.render() for one in repeats]


def _unpictured(args: argparse.Namespace, found: update_day.Findings) -> None:
    """Part 6c: the published rows the picture index gives no picture and no reason."""
    from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
    from idleonwikibot.repos._core.overrides.files import override_file
    from idleonwikibot.views.picture_index import PictureIndex, rules

    index = PictureIndex.load(found.label, args.exported_root)
    systems = {one.repository for one in override_file(BonusSystemsFile).system}
    found.unpictured = update_day.unpictured(index, set(rules()) | systems)


def _unread(args: argparse.Namespace, found: update_day.Findings) -> None:
    """Part 3b: the bonus rows no call in this build's code asks for and no one has judged, less those
    the previous build had, and the verdicts that no longer fit."""
    archive = Archive(args.archive_root)

    def unread(label: str) -> unread_rows.Finding:
        resolved = bundle_for(archive, label)
        assert resolved.source is not None
        return unread_rows.unread_rows(resolved.source.data, keeping(Version(resolved.label)))

    now = unread(found.label)
    before = {(one.repository, one.key) for one in unread(found.previous).unread} if found.previous else set()
    found.unread = [f"{one.repository} {one.key}: {one.text}"
                    for one in sorted(now.unread, key=lambda row: (row.repository, row.key, row.text))
                    if (one.repository, one.key) not in before]
    found.unread += [f"stale verdict: {one.repository} {one.key or one.text!r}" for one in now.stale]


def _text_effect(args: argparse.Namespace, found: update_day.Findings) -> None:
    """Part 3d: the bonus rows whose text and effect disagree that no one has judged, and the verdicts that
    no longer fit."""
    from idleonwikibot.core.bonuses import code_checks
    from idleonwikibot.core.bonuses.game_code import GameCode
    from idleonwikibot.repos._core.loader import Loader
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
    from idleonwikibot.repos.world_5.divinity.divinity_god_repo import DivinityGodRepo
    from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
        SailingArtifactRepo,
    )
    from idleonwikibot.views.bonus_caps import met_caps
    from idleonwikibot.views.plumbing.bonus_index.hidden_caps import Loaded, unjudged

    loader = Loader.for_version(_build(args, found.label))
    others = (text_effect.capped(loader.get(SailingArtifactRepo).as_list)
              + text_effect.scaled(loader.get(DivinityGodRepo).as_list))
    stats = loader.get(StatBonusRepo).as_list
    archive_root: Path = args.archive_root
    exported: Path = args.exported_root
    resolved = bundle_for(Archive(archive_root), found.label)
    assert resolved.source is not None
    unnamed = unread_rows.unread_rows(resolved.source.data, loader.version).unnamed
    others += code_checks.code_mismatches(stats, GameCode.load(found.label, exported), unnamed,
                                          code_checks.text_groups())
    found_now = text_effect.review(stats, others)
    found.text_effect = [one.render() for one in found_now.open]
    found.text_effect += [f"stale verdict: {one.repository} {one.key}" for one in found_now.stale]
    found.text_effect += [f"hidden cap, judge in hidden_caps.toml: {one}" for one in unjudged(met_caps(Loaded(loader.version)))]


def _hidden_caps(args: argparse.Namespace, found: update_day.Findings) -> None:
    """Part 3g: each hidden cap fixed, moved or new since the build before."""
    from idleonwikibot.core.wiki import cap_changes

    assert found.previous
    found.hidden_caps, found.caps_checked = cap_changes.between(_build(args, found.previous), _build(args, found.label))


def _animations(args: argparse.Namespace, found: update_day.Findings, wiki: Wiki) -> None:
    """Part 6b: the exported animations the wiki holds an older copy of, or has no file for (an NPC the game has added shows as a new file)."""
    if not generated_files.place(args.exported_root / found.label / "images" / "Npc" / "Sprites").is_dir():
        found.skipped["6b. animations"] = f"no NPC and scenery export for this build: run sprites --version {found.label}"
        return
    named = animation_files.manifest(found.label, args.exported_root)
    for one in animation_files.plan(wiki, named):
        if one.action != "same":
            found.animations.append(f"{one.action}: File:{one.wiki} <- {one.local.parent.name}/{one.local.name}")


def _table_keys(text: str) -> dict[str, list[str]]:
    """Each declared table's row keys, by the table's name, as the notes address them."""
    try:
        tables = json.loads(text).get("_tables", {})
    except ValueError:
        return {}
    return {
        name: [str(row.get(table.get("key"), "")) for row in table.get("rows", [])]
        for name, table in tables.items()
        if isinstance(table, dict)
    }


def _notes(subject: object, wiki: Wiki, old_text: str) -> list[str]:
    problems = subject.notes_problems(wiki.read)  # type: ignore[attr-defined]
    if not problems:
        return []
    new_text = subject.page().text  # type: ignore[attr-defined]
    return update_day.orphaned_notes(problems, _table_keys(new_text), _table_keys(old_text))


#: The parts that read the build's sections and bundle alone, which an update runs beside its other steps.
BUILD_PARTS: tuple[tuple[str, Part], ...] = (
    ("2d. claims about the game", _claims),
    ("2e. ported rules", _ported),
    ("3b. unread bonus rows", _unread),
    ("3d. bonus text against effect", _text_effect),
    ("3g. hidden caps", _hidden_caps),
)

#: The parts that read what the update's other steps write.
PARTS: tuple[tuple[str, Part], ...] = (("2b-2c. cost rules", _costs), ("6c. rows with no picture", _unpictured))


def run(args: argparse.Namespace) -> int:
    if args.build_parts:
        save_parts(args.build_parts, run_parts(BUILD_PARTS, args, update_day.Findings(args.version, args.previous)))
        return 0
    try:
        report = load_report(args.version or "", args.exported_root) if args.version else None
    except FileNotFoundError:
        report = None
    if report is None:
        return fail("no update report for this build: run `update` (or `update-report --version N`) first")
    found = update_day.Findings(report.label, report.previous, update_day.last_review(UPDATES_DIR, report.label))
    args.version = report.label
    args.changed_only = False
    checks: Path | None = args.checks
    parts = PARTS if checks else (*PARTS, *BUILD_PARTS)
    if not args.offline:
        parts = (*parts, ("4-7. wiki parts", _wiki_parts))
    beside = run_parts(parts, args, found, first=("1-3. build files", partial(_gathered, args, report)))
    for said, part in [*beside, *(load_parts(checks) if checks else [])]:
        print(said, end="")
        absorb(found, part)
    if args.offline:
        found.skipped["4-7. wiki parts"] = "--offline"
    if args.patch_notes:
        changelog = generated_files.place(args.exported_root / found.label / "changelog.md")
        try:
            found.patch_notes = update_day.patch_lines(
                args.patch_notes.read_text(encoding="utf-8"), changelog.read_text(encoding="utf-8")
            )
        except OSError as error:
            found.skipped["8. patch notes"] = str(error)
    text = update_day.as_json(found) if args.json else update_day.render(found)
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    print(text)
    if not args.no_file:
        UPDATES_DIR.mkdir(parents=True, exist_ok=True)
        (UPDATES_DIR / f"{found.label}-checklist.md").write_text(update_day.render(found), encoding="utf-8", newline="\n")
    return 0
