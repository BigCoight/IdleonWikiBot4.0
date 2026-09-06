"""Write one decision into the file a person would have edited.

**One row at a time, and the file is edited as text.** Rewriting it from parsed
entries would drop every comment between them, and those comments are what a
hand-maintained file is for -- the sprite grids learned this already, and their
writer edits text for the same reason.

So an entry that already exists has its ``verdict`` and ``name`` lines rewritten
where they sit, and one that does not is appended in the shape the file's own
header tells a person to type. Either way the text route keeps working: the app
and a text editor produce the same file, and neither can tell which made the
last change.

**There is no bulk path here and there is not going to be one.** Every function
in this module takes one key. The friction that hand-editing a 2,228-line TOML
used to provide was doing safety work -- it was slow, and slow was stopping bad
names -- and what replaces it is the evidence in front of the eye at the moment
of the decision. An "accept everything above 0.8" would remove both.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.repos import overrides
from idleonwikibot.repos.overrides import CONFIRMED, REJECTED, VERDICTS


class NotStorable(Exception):
    """This subject has no hand-maintained file, so nothing can be written.

    Raised rather than quietly ignored. A review view that showed an accept
    button doing nothing would be worse than one that says why there is none.
    """


@dataclass(frozen=True, slots=True)
class Target:
    """Where one row's decision belongs, and how the entry is keyed there."""

    #: The override file. For a split stem this is one file inside its folder.
    path: Path
    #: The lines that identify the entry, e.g. ``('container = "Holes"',
    #: "index = 1")``. An entry is the one whose block holds all of them.
    keyed_by: tuple[str, ...]
    #: The array-of-tables name, ``entry`` / ``input`` / ``family``.
    table: str
    #: Which field carries the name. An asset family binds by ``repo`` because
    #: what it names is a repository rather than a thing; everything else uses
    #: ``name``. Writing the wrong field would produce an entry the loader
    #: refuses, which is loud, and one it accepted would be worse.
    names: str = "name"
    #: What to put at the top of this file if it does not exist yet. A file with
    #: no header is the one failure a hand-maintained store cannot afford: a
    #: person opening it has to be told what it is for, that code appends to it,
    #: and what evidence an entry needs. Empty where the subject's file always
    #: exists already.
    header: str = ""
    #: The optional fields this entry shape is read back with, beyond the key,
    #: the name, the verdict and the evidence. A field outside this list is not
    #: refused by the loader -- it reads the keys it knows and ignores the rest
    #: -- so writing one puts a line in a hand-maintained file that nothing will
    #: ever read again, which is the quiet failure worth naming: it looks
    #: recorded and is decoration.
    records: tuple[str, ...] = ("source", "confidence")


#: What a new save-index file opens with. The same header the twenty-three
#: written by hand carry, because a reader cannot tell which of them a person
#: started and which a run did, and should not have to.
SLOT_HEADER = """# What each numbered slot of `save.{container}` holds.
#
# WRITTEN BY CODE: yes, and it APPENDS ONLY. `naming --write-proposals` adds an
# entry for a proposal a route worked out; an entry already here is never
# touched, so a regeneration cannot change a word you type. Only `confirmed`
# binds; a `proposed` entry reaches the deciphered logic only behind
# `logic --with-proposals`, marked `?` rather than `=`.
#
# What evidence an entry needs, how a slot deeper than one bracket is spelled,
# and why a container never takes its names from a shipped section of the same
# name: README.md, beside this file.
"""

#: The subjects with a hand-maintained file behind them. The other two --
#: dispatch functions and unread tables -- have a verdict and their evidence and
#: nowhere to put a name, and the review view says so rather than showing a
#: button that does nothing.
#:
#: **A slot span is storable and no code writes one.** Every route that reaches
#: a run reaches it without a word for it -- the loops that walk it, the block
#: partition it falls out of, the call its slots are measured against -- so
#: `persist` finds nothing to append and a span arrives here only when a person
#: types it or confirms one in the app. Opening the channel is what gives them
#: the button; it is not a route.
STORABLE = frozenset(
    {"save slot", "section index", "rule input", "asset family", "slot span"}
)

#: ``save.Holes[11][37]`` and ``save.OptionsListAccount[369]``.
_SLOT = re.compile(r"^save\.(\w+)((?:\[\d+\])+)$")
_INDEX = re.compile(r"\[(\d+)\]")

#: ``save.TowerInfo[66..92]``. Matched before the slot pattern, which would not
#: match it anyway -- but the two keys live in one file and an entry written
#: with `index` where `span` was meant names one slot of eighty and looks
#: answered, so the two shapes are kept visibly apart.
_SPAN = re.compile(r"^save\.(\w+)\[(\d+)\.\.(\d+)\]$")

#: ``HolesInfo[42]``.
_SECTION = re.compile(r"^(\w+)\[(\d+)\]$")

#: ``Sailing.BoatSpeed:t``.
_INPUT = re.compile(r"^([\w.]+):(\w+)$")


def target_for(subject: str, key: str) -> Target:
    """Where a decision about this row is written down.

    Args:
        subject: The row's subject, as `verdicts.Row.subject` spells it.
        key: The row's key, in the game's own terms.

    Raises:
        NotStorable: If the subject keeps no hand file, or the key is not in the
            shape that subject uses. Both are refusals rather than guesses: a
            decision written to the wrong file is a name nobody can find again.
    """
    if subject == "save slot":
        match = _SLOT.match(key)
        if not match:
            raise NotStorable(f"{key!r} is not a save slot")
        container = match.group(1)
        path = [int(step) for step in _INDEX.findall(match.group(2))]
        keyed = [f'container = "{container}"']
        keyed.append(
            f"index = {path[0]}"
            if len(path) == 1
            else "path = [" + ", ".join(str(step) for step in path) + "]"
        )
        return Target(
            overrides.path_of("save_indexes") / f"{container}.toml",
            tuple(keyed),
            "entry",
            header=SLOT_HEADER.format(container=container),
        )

    if subject == "slot span":
        match = _SPAN.match(key)
        if not match:
            raise NotStorable(f"{key!r} is not a run of save slots")
        container, first, last = match.group(1), match.group(2), match.group(3)
        return Target(
            overrides.path_of("save_indexes") / f"{container}.toml",
            (f'container = "{container}"', f"span = [{first}, {last}]"),
            "entry",
            header=SLOT_HEADER.format(container=container),
        )

    if subject == "section index":
        match = _SECTION.match(key)
        if not match:
            raise NotStorable(f"{key!r} is not a section index")
        section, index = match.group(1), int(match.group(2))
        return Target(
            overrides.path_of("section_indexes") / f"{section}.toml",
            (f'section = "{section}"', f"index = {index}"),
            "entry",
            records=(),
        )

    if subject == "rule input":
        match = _INPUT.match(key)
        if not match:
            raise NotStorable(f"{key!r} is not a rule input")
        return Target(
            overrides.path_of("logic_inputs"),
            (f'rule = "{match.group(1)}"', f'input = "{match.group(2)}"'),
            "input",
            records=("confidence",),
        )

    if subject == "asset family":
        return Target(
            overrides.path_of("asset_families"),
            (f'prefix = "{key}"',),
            "family",
            names="repo",
            records=("confidence",),
        )

    raise NotStorable(
        f"{subject!r} keeps no hand-maintained file, so a name for it cannot be "
        "written down yet. What it has is a verdict and its evidence."
    )


def storable(subject: str) -> bool:
    """Whether this subject has somewhere to write a decision."""
    return subject in STORABLE


def blocks(text: str, table: str) -> list[tuple[int, int]]:
    """``(start, end)`` character offsets of every ``[[table]]`` block."""
    opener = f"[[{table}]]"
    found: list[tuple[int, int]] = []
    at = text.find(opener)
    while at != -1:
        following = text.find(opener, at + 1)
        found.append((at, len(text) if following == -1 else following))
        at = following
    return found


def _rewrite_field(block: str, field: str, value: str) -> str:
    """Set one field of one block, adding the line if it is not there."""
    pattern = re.compile(rf"^{field} = .*$", re.M)
    if pattern.search(block):
        return pattern.sub(f"{field} = {value}", block, count=1)
    return block.rstrip("\n") + f"\n{field} = {value}\n\n"


def quote(text: str) -> str:
    """A TOML basic string, the way the rest of these files are written."""
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def decide(
    subject: str,
    key: str,
    verdict: str,
    name: str,
    *,
    source: str = "",
    evidence: str = "",
) -> Path:
    """Record one decision about one row.

    Args:
        subject: The row's subject.
        key: The row's key.
        verdict: ``confirmed`` or ``rejected``. Nothing else is a decision a
            person makes: ``proposed`` is what a route produced and
            ``unreachable`` is what it failed to.
        name: The name being confirmed, or the one being turned down --
            **a rejection keeps the name**, which is the whole reason the verdict
            exists. Without it the next regeneration proposes the same thing
            again and the queue never shrinks.
        source: Which route the name came from. Never blended.
        evidence: What that route saw. **Written whether the entry is new or
            not**, because it is what the decision was taken on: the review view
            passes the evidence that was in front of the person when they
            clicked, and an entry confirmed today carrying a route's older
            wording cannot be checked against its own name. It cost one --
            `save.AnvilPA[0]` was confirmed as `Thread` beside an evidence line
            that only ever said `CraftMat1`. Passing an empty string leaves what
            is there, so a caller with nothing to add cannot blank it.

    Returns:
        The file that was written.

    Raises:
        NotStorable: If this subject keeps no file.
        ValueError: If the verdict is not one a person can make.
    """
    if verdict not in (CONFIRMED, REJECTED):
        raise ValueError(
            f"{verdict!r} is not a decision. A person confirms or rejects; "
            f"{'/'.join(VERDICTS)} is the whole vocabulary and the other two "
            "are what the routes produced."
        )
    target = target_for(subject, key)
    text = target.path.read_text(encoding="utf-8") if target.path.is_file() else ""

    for start, end in blocks(text, target.table):
        block = text[start:end]
        if all(line in block for line in target.keyed_by):
            block = _rewrite_field(block, "verdict", quote(verdict))
            block = _rewrite_field(block, target.names, quote(name))
            if evidence:
                block = _rewrite_field(block, "evidence", quote(evidence))
            target.path.write_text(text[:start] + block + text[end:], encoding="utf-8")
            overrides.load.cache_clear()
            return target.path

    lines = [f"[[{target.table}]]", *target.keyed_by, f"{target.names} = {quote(name)}"]
    lines.append(f"verdict = {quote(verdict)}")
    if source and target.table != "family":
        lines.append(f"source = {quote(source)}")
    lines.append(f"evidence = {quote(evidence or 'reviewed in the app')}")
    addition = "\n".join(lines) + "\n"
    joined = text.rstrip("\n") + "\n\n" + addition if text.strip() else addition
    target.path.parent.mkdir(parents=True, exist_ok=True)
    target.path.write_text(joined, encoding="utf-8")
    overrides.load.cache_clear()
    return target.path
