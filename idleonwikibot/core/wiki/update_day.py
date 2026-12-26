"""The update-day checklist: what a new build gained, broke, renamed and would change on the wiki.

``update-checklist --version N`` runs straight after ``update`` and **only reads**: the
build's files, the previous build's, and the wiki through ``api.php``. Every part is a
function of its inputs, so a part is tested on a few rows and a failed part is named in
the report rather than stopping the others.

The parts, in the order a worker acts on them:

1. **Gained and unread**: sections, columns, rules and code the build holds that no
   repository reads (the update report's lists), and every section whose row width
   changed, with the models reading it.
2. **Fact breaks**: facts that read on the previous build and fail on this one, with the
   code the extraction found nearest, and the pages that read each. **Cost rules**
   (:mod:`core.wiki.cost_checks`): every page priced from a cost rule that no longer
   builds, with why, and every cost rule the build gained that no page reads.
3. **Repository row counts**: every repository's rows on the previous build against this
   one; one that falls to zero, errors or loses half is listed. A repository whose section
   grew while its rows did not is listed as stalled. **Bonus rows no code asks for**: a row
   this build shows whose number no call in its code names, new since the previous build
   (``unread-bonuses``), for a person to check and, where the game is wrong, to report.
4. **Pages that would change**, each with its rows added, removed and changed; the page
   would be built from a failed fact, refused, or differs although nothing it reads changed.
5. **Renames**: a row whose id stayed and whose name moved, with the page move it needs.
6. **Pictures** the changed rows name that the wiki lacks, matched to the build's sprites,
   and the **animations** (NPCs, scenery, coins, shops) whose wiki file is older than the
   build's export or that the wiki has no file for (an NPC the game added), and the
   **rows with no picture** and no recorded reason in the build's picture index
   (``wiki-pictures``), for every repository with a picture rule or a bonus system.
7. **Notes that match no row** on the new build, with the nearest row of the new one, and
   the **bonus-list notes** that draw a bonus the game's data already draws
   (``wiki-check bonus-notes``).
8. **Patch notes** against the build's changelog, line by line.
"""

from __future__ import annotations

import difflib
import json
import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.logic.new_account import NEW_ACCOUNT_READ
from idleonwikibot.core.logic.run_rule import REFUSED
from idleonwikibot.core.wiki import reads_map, update_checks
from idleonwikibot.views.picture_index import PictureIndex

#: A repository that loses at least this share of its rows is listed.
LOSS_SHARE = 0.5

#: Fields that identify a row across builds, in the order they are tried.
ID_FIELDS = ("internalName", "internalname", "id", "key")

#: File suffixes a data page names a picture by.
PICTURE_SUFFIXES = (".png", ".gif", ".jpg", ".jpeg", ".webp")


@dataclass(frozen=True)
class WidthChange:
    section: str
    before: int
    after: int
    #: The repositories reading the section, each with the width its model declares.
    readers: tuple[str, ...]


@dataclass(frozen=True)
class FactBreak:
    name: str
    #: What the extraction said (its nearest match), or "lost" where the build holds no record.
    why: str
    pages: tuple[str, ...]


@dataclass(frozen=True)
class RepoCount:
    name: str
    before: int
    after: int
    note: str


@dataclass(frozen=True)
class Rename:
    page: str
    id: str
    old: str
    new: str


@dataclass(frozen=True)
class PageChange:
    title: str
    state: str
    lines: tuple[str, ...]
    flags: tuple[str, ...] = ()


@dataclass(frozen=True)
class Picture:
    name: str
    #: The build's asset the name matches, or why it matches none.
    asset: str
    page: str


@dataclass(frozen=True)
class PatchLine:
    text: str
    found: tuple[str, ...]
    absent: tuple[str, ...]


@dataclass
class Findings:
    """Everything one checklist run found; a part that could not run is in ``skipped``."""

    label: str
    previous: str | None
    last_review: str = ""
    gained: dict[str, list[str]] = field(default_factory=dict)
    widths: list[WidthChange] = field(default_factory=list)
    padding: list[str] = field(default_factory=list)
    facts: list[FactBreak] = field(default_factory=list)
    #: Facts whose rule the game removed, and why: listed, never a break.
    retired: dict[str, str] = field(default_factory=dict)
    repositories: list[RepoCount] = field(default_factory=list)
    stalled: list[RepoCount] = field(default_factory=list)
    refused: dict[str, str] = field(default_factory=dict)
    pages: list[PageChange] = field(default_factory=list)
    unchanged: int = 0
    renames: list[Rename] = field(default_factory=list)
    pictures: list[Picture] = field(default_factory=list)
    #: Each published repository's rows with no picture and no recorded reason, and
    #: what the picture index found the build contradicting.
    unpictured: list[str] = field(default_factory=list)
    #: Each animation to send, as the upload command prints it.
    animations: list[str] = field(default_factory=list)
    #: Each bonus row no call asks for that the previous build did not show unread.
    unread: list[str] = field(default_factory=list)
    #: Each bonus row whose text and effect disagree that no one has judged, and each stale verdict.
    text_effect: list[str] = field(default_factory=list)
    #: Each hidden cap the game fixed, moved or added (:mod:`core.wiki.cap_changes`), and how many were compared.
    hidden_caps: list[str] = field(default_factory=list)
    caps_checked: int = 0
    notes: list[str] = field(default_factory=list)
    #: Each note row on a bonus list's notes page that repeats a bonus the game's data draws.
    bonus_notes: list[str] = field(default_factory=list)
    #: Each stat of Module:Bonuses/data.json that holds bonuses, or is included by one that does, which no page draws.
    undrawn_stats: list[str] = field(default_factory=list)
    patch_notes: list[PatchLine] = field(default_factory=list)
    #: Each page priced from a cost rule that does not build, with why.
    cost_pages: list[str] = field(default_factory=list)
    #: Each cost rule new on this build that no page reads.
    cost_rules: list[str] = field(default_factory=list)
    #: Each claim about the game (an entry's place in its list, a recorded count) this build contradicts.
    claims: list[str] = field(default_factory=list)
    #: Gameplay repositories the changelog holds back, each with its reason.
    held: dict[str, str] = field(default_factory=dict)
    #: Each rule refused for a row, as its repository reported it.
    refused_reads: list[str] = field(default_factory=list)
    #: Each save read taken at a new account's value, by repository.
    new_account_reads: list[str] = field(default_factory=list)
    skipped: dict[str, str] = field(default_factory=dict)


# ----------------------------------------------------------------------
# 1. gained and unread


def width_changes(
    widths_before: Mapping[str, int],
    widths_after: Mapping[str, int],
    readers: Mapping[str, tuple[tuple[str, int], ...]],
) -> list[WidthChange]:
    """Each section whose rows all share a width on both builds and a different one on the two.

    Args:
        readers: A section to the repositories reading it, each with the width its model declares
            (0 where the model declares none). A model declaring fewer columns than the section
            now holds is marked as missing the rest.
    """
    out: list[WidthChange] = []
    for name in sorted(widths_before.keys() & widths_after.keys()):
        before, after = widths_before[name], widths_after[name]
        if before == after:
            continue
        shown = tuple(
            f"{repo} reads {width} of {after} columns: MISSES {after - width}" if 0 < width < after else repo
            for repo, width in readers.get(name, ())
        )
        out.append(WidthChange(name, before, after, shown))
    return out


def section_widths(sections: Mapping[str, Any]) -> dict[str, int]:
    """The width every row of each section shares; a section whose rows differ in width is left out."""
    found: dict[str, int] = {}
    for name, data in sections.items():
        rows = list(data.values()) if isinstance(data, dict) else data
        if not isinstance(rows, list) or not rows or not all(isinstance(one, list) for one in rows):
            continue
        sizes = {len(one) for one in rows}
        if len(sizes) == 1:
            found[name] = sizes.pop()
    return found


def hand_marked_padding(overrides: Path) -> list[str]:
    """Every entry an override file marks ``placeholder = true``, as ``file: name (position)``.

    A repository leaves such an entry out of its keyed view, whatever the build now holds
    there: the game padded a list with ``FILLER`` once, and filled it in a later build. Each
    mark is the worker's to confirm against the new build.
    """
    import tomllib

    found: list[str] = []

    def walk(node: object, where: str, file: str) -> None:
        if isinstance(node, dict):
            if node.get("placeholder") is True:
                found.append(f"{file}: {node.get('name') or node.get('id') or node.get('key') or '?'} ({where})")
            for key, value in node.items():
                walk(value, f"{where}.{key}" if where else str(key), file)
        elif isinstance(node, list):
            for position, value in enumerate(node):
                walk(value, f"{where}[{position}]", file)

    for file in sorted(overrides.rglob("*.toml")):
        walk(tomllib.loads(file.read_text(encoding="utf-8")), "", file.relative_to(overrides).as_posix())
    return found


# ----------------------------------------------------------------------
# 2. fact breaks


def fact_breaks(
    refused: Mapping[str, str],
    before: Iterable[str],
    after: Iterable[str],
    readers: Mapping[str, tuple[str, ...]],
    retired: Iterable[str] = (),
) -> list[FactBreak]:
    """The facts the extraction refused, and those the previous build held that this one lacks.

    Args:
        refused: The update report's refused facts with the reason each gave.
        before, after: The names of the facts each build holds a record of.
        readers: A fact's name to the pages that read it.
        retired: Facts whose rule the game removed: neither refused nor lost.
    """
    lost = sorted(set(before) - set(after) - set(refused) - set(retired))
    out = [FactBreak(name, why, readers.get(name, ())) for name, why in sorted(refused.items())]
    return out + [FactBreak(name, "the build holds no record of it", readers.get(name, ())) for name in lost]


def fact_readers(map_: reads_map.ReadsMap) -> dict[str, tuple[str, ...]]:
    """A fact's name to the pages whose reads include it, from the recorded map."""
    found: dict[str, list[str]] = {}
    for title in map_.pages:
        for fact in map_.closure(title).facts:
            found.setdefault(fact, []).append(title)
    return {name: tuple(sorted(titles)) for name, titles in found.items()}


# ----------------------------------------------------------------------
# 3. repository row counts


def repository_counts(before: Mapping[str, int], after: Mapping[str, int], errors: Iterable[str] = ()) -> list[RepoCount]:
    """The repositories that fall to zero, error, vanish or lose half their rows."""
    broke = set(errors)
    out: list[RepoCount] = []
    for name in sorted(before.keys() | broke):
        was, now = before.get(name, 0), after.get(name, 0)
        if name in broke:
            out.append(RepoCount(name, was, now, "failed to build"))
        elif was and name not in after:
            out.append(RepoCount(name, was, 0, "no rows exported"))
        elif was and now == 0:
            out.append(RepoCount(name, was, now, "fell to zero"))
        elif was and now <= was * (1 - LOSS_SHARE):
            out.append(RepoCount(name, was, now, "lost at least half its rows"))
    return out


def stalled(
    sections_before: Mapping[str, int],
    sections_after: Mapping[str, int],
    sections_of: Mapping[str, tuple[str, ...]],
    before: Mapping[str, int],
    after: Mapping[str, int],
) -> list[RepoCount]:
    """The repositories that held one row per row of their sections, whose sections grew and whose rows did not.

    A fixed count, a range or a filter that does not follow the section looks like this. A
    repository that read a slice of its section is not listed: its rows never matched the section's.
    """
    out: list[RepoCount] = []
    for name, names in sorted(sections_of.items()):
        held = sum(sections_before.get(s, 0) for s in names)
        grew = sum(sections_after.get(s, 0) for s in names) - held
        if grew > 0 and name in before and before[name] == held and after.get(name, 0) <= before[name]:
            out.append(RepoCount(name, before[name], after.get(name, 0), f"its section grew by {grew} rows"))
    return out


# ----------------------------------------------------------------------
# 5. renames


def _id_of(row: Mapping[str, Any]) -> str | None:
    for key in ID_FIELDS:
        if isinstance(row.get(key), (str, int)) and str(row[key]):
            return f"{key}={row[key]}"
    return None


def renames(page: str, old_text: str, new_text: str) -> list[Rename]:
    """The rows whose id is the same on both texts and whose name differs."""
    old, new = update_checks.named_lists(old_text), update_checks.named_lists(new_text)
    out: list[Rename] = []
    for name in sorted(old.keys() & new.keys()):
        names = {_id_of(r): str(r["name"]) for r in old[name] if "name" in r and _id_of(r)}
        for row in new[name]:
            ident = _id_of(row)
            if ident and "name" in row and ident in names and names[ident] != str(row["name"]):
                out.append(Rename(page, ident.split("=", 1)[1], names[ident], str(row["name"])))
    return out


# ----------------------------------------------------------------------
# 6. pictures


def picture_names(old_text: str | None, new_text: str) -> list[str]:
    """Every picture file the rows that differ from the live page name; all rows when there is no live page."""
    touched: set[str] = set()
    if old_text is None:
        update_checks._strings(update_checks.named_lists(new_text), touched)  # noqa: SLF001 -- one walk over a value
    else:
        touched, _ = update_checks.changed_names(old_text, new_text)
    return sorted(one for one in touched if one.lower().endswith(PICTURE_SUFFIXES))


def missing_pictures(names: Iterable[str], exists: Callable[[list[str]], set[str]]) -> list[str]:
    """The names the wiki does not hold; ``exists`` answers which of a batch it does."""
    wanted = sorted(set(names))
    have: set[str] = set()
    for start in range(0, len(wanted), 50):
        have |= exists(wanted[start : start + 50])
    return [one for one in wanted if one not in have]


# ----------------------------------------------------------------------
# 7. notes


def nearest(name: str, candidates: Iterable[str]) -> str | None:
    """The candidate most like ``name``, or None when none is alike."""
    close = difflib.get_close_matches(name, list(candidates), n=1, cutoff=0.6)
    return close[0] if close else None


def orphaned_notes(problems: Iterable[str], keys_by_table: Mapping[str, Iterable[str]], old_keys: Mapping[str, Iterable[str]]) -> list[str]:
    """The note problems that name a row the build lacks, each with what became of the row.

    Args:
        problems: ``notes_problems`` lines (``<page> line N: <table>|<key> matches no row``).
        keys_by_table: The row keys each table holds on the new build.
        old_keys: The row keys each table held on the live page.
    """
    out: list[str] = []
    for line in problems:
        found = re.search(r"line (\d+): (.+?)\|(.+?) matches no row", line)
        if not found:
            continue
        table, key = found.group(2), found.group(3)
        was = key in set(old_keys.get(table, ()))
        close = nearest(key, keys_by_table.get(table, ()))
        cause = f"the row {'was on the live page and is gone' if was else 'is on neither page'}"
        out.append(f"{line} ({cause}" + (f"; nearest row now: {close})" if close else ")"))
    return out


# ----------------------------------------------------------------------
# 8. patch notes

_WORD = re.compile(r"[A-Z][A-Za-z'’]+(?:\s+[A-Z][A-Za-z'’]+)*|\d+(?:\.\d+)?%?")


def patch_lines(notes: str, changelog: str) -> list[PatchLine]:
    """Each line of the notes with the names and numbers the build's changelog holds and lacks.

    The result is the evidence a worker reads; the verdict on each line is theirs.
    """
    haystack = changelog.lower()
    out: list[PatchLine] = []
    for raw in notes.splitlines():
        text = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", raw).strip()
        if len(text) < 6:
            continue
        words = list(dict.fromkeys(w.strip() for w in _WORD.findall(text) if len(w.strip()) > 2))
        found = tuple(w for w in words if w.lower() in haystack)
        out.append(PatchLine(text, found, tuple(w for w in words if w not in found)))
    return out


# ----------------------------------------------------------------------
# the report


def render(found: Findings) -> str:
    """The findings as markdown, one section per part, each opening with its count."""
    out = [f"# Update checklist: {found.previous or '?'} -> {found.label}", ""]
    if found.last_review:
        out += [f"Read first: {found.last_review} (what broke, was slow and was missed last time).", ""]
    for part, why in found.skipped.items():
        out.append(f"- NOT RUN {part}: {why}")
    if found.skipped:
        out.append("")

    def section(title: str, lines: list[str], empty: str = "none") -> None:
        out.append(f"## {title} ({len(lines)})")
        out.extend(lines or [empty])
        out.append("")

    gained = [f"- {kind}: {one}" for kind, items in found.gained.items() for one in items]
    section("1. Gained and read by no repository", gained)
    section(
        "1b. Sections whose row width changed",
        [f"- {w.section}: {w.before} -> {w.after} columns; read by {'; '.join(w.readers) or 'no repository'}" for w in found.widths],
    )
    section("1c. Entries marked as padding by hand: confirm each is still padding", [f"- {one}" for one in found.padding])
    section(
        "2. Facts that read before and fail now",
        [f"- {f.name}: {f.why}; read by {', '.join(f.pages) or 'no page recorded'}" for f in found.facts],
    )
    section(
        "2a. Facts whose rule the game removed (retired, not broken)",
        [f"- {name}: {why}" for name, why in sorted(found.retired.items())],
    )
    section(
        "3. Repositories short of rows",
        [f"- {r.name}: {r.before} -> {r.after} ({r.note})" for r in found.repositories]
        + [f"- {r.name}: {r.before} -> {r.after} ({r.note})" for r in found.stalled],
    )
    section("2b. Pages priced from a cost rule that do not build", [f"- {one}" for one in found.cost_pages])
    section("2c. Cost rules new on this build that no page reads", [f"- {one}" for one in found.cost_rules])
    section("2d. Claims about the game this build contradicts", [f"- {one}" for one in found.claims])
    section("3b. Bonus rows no code asks for, new on this build", [f"- {one}" for one in found.unread])
    section(
        "3c. Repositories the changelog holds back: fix each before publishing it",
        [f"- {name}: {why}" for name, why in found.held.items()],
    )
    section("3d. Bonus text against effect: judge each in text_effect.toml", [f"- {one}" for one in found.text_effect])
    section("3e. Reads refused, by row: bind the term or declare it the player's state", [f"- {one}" for one in found.refused_reads])
    section(
        "3f. Save reads taken at a new account's value: confirm each in core/logic/new_account.py",
        [f"- {one}" for one in found.new_account_reads],
    )
    section("3g. Hidden caps fixed, moved or new: an entry of hidden_caps.toml goes with its cap", [f"- {one}" for one in found.hidden_caps],
            f"{found.caps_checked} compared with the build before: each stops where it did")
    lines = [f"- REFUSED {title}: {why}" for title, why in found.refused.items()]
    for page in found.pages:
        lines.append(f"- {page.title} ({page.state})")
        lines += [f"    {one}" for one in page.lines]
        lines += [f"    FLAG {one}" for one in page.flags]
    section("4. Pages that would change", lines)
    out.append(f"{found.unchanged} pages are unchanged.")
    out.append("")
    section("5. Renamed rows and the page moves they need", [f"- {r.page}: {r.id}: move `{r.old}` -> `{r.new}`" for r in found.renames])
    section("6. Pictures the wiki lacks", [f"- {p.name}: {p.asset} (on {p.page})" for p in found.pictures])
    if found.pictures:
        ready = [p.name for p in found.pictures if not p.asset.startswith("no ")]
        if ready:
            out.insert(len(out) - 1, "wiki-files --version " + found.label + " --file " + " ".join(f'"{n}"' for n in ready))
    section("6b. Animations the wiki holds an older copy of, or lacks", [f"- {one}" for one in found.animations])
    if found.animations:
        out.insert(len(out) - 1, f"python -m idleonwikibot wiki-animations --version {found.label} --upload")
    section("6c. Rows with no picture and no recorded reason", [f"- {one}" for one in found.unpictured])
    if found.unpictured:
        out.insert(len(out) - 1, f"python -m idleonwikibot wiki-files --version {found.label} --pictures")
    section("7. Notes that match no row", [f"- {one}" for one in found.notes])
    section("7b. Bonus-list notes that repeat a bonus the game's data draws", [f"- {one}" for one in found.bonus_notes])
    section("7c. Stats with bonuses that no page draws", [f"- {one}" for one in found.undrawn_stats])
    section(
        "8. Patch notes against the changelog",
        [
            f"- {p.text}\n    in the changelog: {', '.join(p.found) or 'nothing'}\n    not in it: {', '.join(p.absent) or 'nothing'}"
            for p in found.patch_notes
        ],
        "no patch notes were given (--patch-notes FILE)",
    )
    return "\n".join(out).rstrip() + "\n"


def unpictured(index: PictureIndex, published: set[str], shown: int = 5) -> list[str]:
    """Each published repository's rows with no picture and no recorded reason, a line a
    repository, then each problem the index recorded: a row's sprite the build lacks, an
    owner that is no row, a rule for a repository the build does not hold."""
    lines = []
    for repository, keys in sorted(index.unpictured().items()):
        if repository not in published:
            continue
        sprites = sum(1 for key in keys if "sprite" in index.rows[repository][key])
        known = f"; {sprites} with a sprite the wiki lacks" if sprites else ""
        more = ", ..." if len(keys) > shown else ""
        lines.append(f"{repository}: {len(keys)} row(s){known} ({', '.join(keys[:shown])}{more})")
    return lines + [f"PROBLEM {one}" for one in index.problems if "not built" not in one]


def last_review(updates: Path, label: str) -> str:
    """The newest review file of an earlier update, as a path, or an empty string."""
    if not updates.is_dir():
        return ""
    earlier = sorted(one for one in updates.glob("*.md") if one.stem != label and not one.stem.endswith("-checklist"))
    return earlier[-1].as_posix() if earlier else ""


def as_json(found: Findings) -> str:
    from dataclasses import asdict

    return json.dumps(asdict(found), indent=1, ensure_ascii=False) + "\n"


def refused_reads(problems: Mapping[str, Iterable[str]] | None) -> tuple[list[str], list[str]]:
    """The reported refusals and the new-account reads among a build's problems, each list sorted."""
    refused, filled = [], []
    for found in (problems or {}).values():
        for one in found:
            if REFUSED in one:
                refused.append(one)
            elif one.endswith(NEW_ACCOUNT_READ):
                filled.append(one)
    return sorted(refused), sorted(filled)
