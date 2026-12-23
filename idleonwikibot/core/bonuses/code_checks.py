"""Bonus rows whose text the code around their reads contradicts, by known shapes.

:mod:`text_effect` judges how a row stacks; these read the code itself (:mod:`game_code`):

- **A chance never rolled.** The text gives a chance, and every rule or event that reads it
  puts it in ``floor(1 + chance)`` with no random number: nothing until the chance is 100%,
  then every time.
- **A step other than the text's.** The text pays "for every 10", and the code multiplies the
  row by ``floor(x / 100)``.
- **A group short of its members.** The text names a group (``overrides/names/text_groups.toml``:
  all caverns, all World 7 skills), and the row reaches fewer of its stats. Where the row feeds
  one stat many rows feed (Skill EXP), the finding is that stat's, once.
- **A written multiplier summed with others.** The text writes a multiplier out (``1.25x``), and
  the code adds the row to one ``1 + (…)/100`` sum.
- **Another row's index.** The text shows a value, no call names the row, and a rule named by the row's own words reads
  a different row of its system.

A row none of them reports is not shown to agree. Hidden caps are read elsewhere.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from idleonwikibot.core.bonuses.game_code import CodeRead, GameCode, written_term
from idleonwikibot.core.bonuses.text_effect import (
    Mismatch,
    mates_of,
    reach_of,
    rows_of,
    stat_name,
)
from idleonwikibot.core.bonuses.unread_rows import Unnamed
from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.models.overrides.names.text_groups import TextGroup, TextGroupsFile
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides.files import override_file

NEVER_ROLLED = "a chance never rolled"
WRONG_STEP = "a step other than the text's"
SHORT_GROUP = "short of the group its text names"
WRITTEN = "written multiplier summed with others"
OTHER_INDEX = "another row read in its place"

SAYS_CHANCE = re.compile(r"\bchance\b", re.IGNORECASE)
#: "for every 10 combined LVs", "per 25 total upgrades"; not "every 10 sec" or "1 million".
SAYS_STEP = re.compile(r"\b(?:for every|every|per)\s+(\d+)\b(?!\s*(?:sec|min|hour|million|billion|%))", re.IGNORECASE)
#: A multiplier written out as the row's own amount, ahead of what it multiplies: ``1.25x``, ``*1.05x``.
SAYS_WRITTEN = re.compile(r"(?<![\w.{}+%])\*?(\d+\.\d+)x(?!\w)")
#: ``floor(x / 100)``, whole.
_STEPPED = re.compile(r"floor\((?:[^()]|\([^()]*\))* / (\d+)\)")
#: The shortest word a rule's name is matched by, and how many it must share with a text.
WORD = bot_parameter(4, why="the shortest word of a rule's name compared with a text")
SHARED = bot_parameter(2, why="how many words a rule's name and a text share to be of one bonus")
_WORD = re.compile(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])")


def enclosing(text: str, at: int) -> list[tuple[str, str]]:
    """Each bracket around ``at`` in its line, the innermost first: the name called (``""`` for a plain
    bracket) and what the bracket holds."""
    begins, ends = text.rfind("\n", 0, at) + 1, text.find("\n", at)
    line = text[begins:ends if ends >= 0 else len(text)]
    at -= begins
    pairs: list[tuple[int, int]] = []
    opened: list[int] = []
    quoted = False
    for place, char in enumerate(line):
        quoted ^= char == '"'
        if quoted:
            continue
        if char == "(":
            opened.append(place)
        elif char == ")" and opened:
            pairs.append((opened.pop(), place))
    held = sorted((one for one in pairs if one[0] < at < one[1]), reverse=True)
    found: list[tuple[str, str]] = []
    for start, end in held:
        name = re.search(r"[\w.]*$", line[:start])
        found.append((name.group() if name else "", line[start + 1:end]))
    return found


def _applied(code: GameCode, reads: Iterable[CodeRead]) -> list[CodeRead]:
    """The reads that apply a value, those a screen writes into its text left out."""
    return [one for one in reads if not any(name.endswith("replace") or name == "drawString"
                                            for name, _ in enclosing(code.texts[one.place], one.start))]


def _floored_whole(code: GameCode, read: CodeRead) -> bool:
    """Whether the read is a term of ``floor(1 + …)`` with no random number in it."""
    around = enclosing(code.texts[read.place], read.start)
    return any(name == "floor" and re.match(r"1 \+ ", held) is not None and "andom" not in held for name, held in around)


def never_rolled(stats: Iterable[StatBonus], code: GameCode) -> list[Mismatch]:
    """Each row whose text gives a chance that reaches its effect only through ``floor(1 + chance)``."""
    found: list[Mismatch] = []
    for row in rows_of(stats):
        if not SAYS_CHANCE.search(row.text):
            continue
        applied: list[CodeRead] = []
        for stat, _ in row.uses:
            # A rule that is the chance and nothing else is read on; a longer formula is the effect itself.
            formula = code.texts.get(stat.id, "")
            reads = code.reads_of_rule(stat.id) if "\n" not in formula and " + " not in formula else []
            applied += _applied(code, reads)
        if applied and all(_floored_whole(code, one) for one in applied):
            found.append(Mismatch(NEVER_ROLLED, *row.named))
    return found


def wrong_steps(stats: Iterable[StatBonus], code: GameCode) -> list[Mismatch]:
    """Each row the code multiplies by a whole number of steps of another size than its text gives: the text's
    step, then the code's."""
    found: list[Mismatch] = []
    for row in rows_of(stats):
        said = {int(group_of(one, 1)) for one in SAYS_STEP.finditer(row.text)}
        if not said:
            continue
        steps: set[int] = set()
        for term in {grant.term for _, grant in row.uses}:
            for read in _applied(code, code.reads(written_term(term))):
                around = enclosing(code.texts[read.place], read.start)
                steps |= _steps_beside(code.texts[read.place][read.start:read.end], around[0][1] if around else "")
        if steps and not steps & said:
            found.append(Mismatch(WRONG_STEP, *row.named, values=(*sorted(said), *sorted(steps))))
    return found


def _steps_beside(read: str, held: str) -> set[int]:
    """The step of each ``floor(x / n)`` the read is multiplied by in the product ``held`` holds."""
    products = [one for one in re.split(r" [+-] (?![^(]*\))", held) if read in one]
    return {int(group_of(step, 1)) for one in products for step in _STEPPED.finditer(one)}


def written_multipliers(stats: Iterable[StatBonus]) -> list[Mismatch]:
    """Each row whose text writes its multiplier out, read everywhere as one term of a percentage sum."""
    found: list[Mismatch] = []
    for row in rows_of(stats):
        kinds = {kind for _, grant in row.uses for kind in grant.stacks}
        mates = [mates_of(stat, grant) for stat, grant in row.uses]
        # A mark is the row's value; a number written beside one is another amount.
        if SAYS_WRITTEN.search(row.text) and not re.search(r"[{}$]", row.text) and kinds == {"percent group"} and all(mates):
            found.append(Mismatch(WRITTEN, *row.named, reaches=tuple({one: None for many in mates for one in many})))
    return found


def text_groups() -> list[TextGroup]:
    return override_file(TextGroupsFile).group


def short_groups(stats: Iterable[StatBonus], groups: Iterable[TextGroup]) -> list[Mismatch]:
    """Each row that reaches fewer stats of a group than its text names, with the names of those it misses.

    Raises:
        ValueError: If a group names a rule that is no stat of the build.
    """
    listed = list(stats)
    names = {one.id: stat_name(one) for one in listed}
    reach = reach_of(listed)
    found: dict[tuple[str, str], Mismatch] = {}
    for group in groups:
        unknown = sorted(set(group.members) - set(names))
        if unknown:
            raise ValueError(f"text_groups.toml: {group.name} names {', '.join(unknown)}, no stat of this build")
        for row in rows_of(listed):
            if not re.search(group.says, row.text, re.IGNORECASE) or (group.but and re.search(group.but, row.text, re.IGNORECASE)):
                continue
            read = {stat.id for stat, _ in row.uses}
            reached = _reached(group, {one for stat in read for one in reach[stat]})
            missed = tuple(names[one] for one in group.members if one not in reached and not _left_out(group, one, row.text))
            if not missed or not reached:
                continue
            shared = read & set(group.through)
            if shared and read <= shared:
                stat = sorted(shared)[0]
                found.setdefault((group.name, stat), Mismatch(SHORT_GROUP, "StatBonusRepo", stat, names[stat], group.name,
                                                              (names[stat],), reaches=missed))
            else:
                found[(row.repository, row.key + row.text)] = Mismatch(SHORT_GROUP, *row.named, reaches=missed)
    return list(found.values())


def _reached(group: TextGroup, stats: set[str]) -> set[str]:
    """The members a row reaches: through the formulas, and through what an event reads beside one."""
    beside = {one.member for one in group.event if one.reached_by in stats}
    lost = {one.member for one in group.event if not one.reached_by}
    return (stats & set(group.members) | beside) - lost


def _left_out(group: TextGroup, member: str, text: str) -> bool:
    """Whether ``text`` says it leaves ``member`` out: "all skills, except Research"."""
    _, _, excepted = text.lower().partition("except")
    return member in group.named and group.named[member].lower() in excepted


@dataclass(frozen=True, slots=True)
class GroupReach:
    """Which members of the groups a text names a row reaches, by a build's stats."""

    names: Mapping[str, str]
    reach: Mapping[str, set[str]]
    groups: Sequence[TextGroup]

    @classmethod
    def of_build(cls, stats: Iterable[StatBonus], groups: Iterable[TextGroup]) -> GroupReach:
        listed = list(stats)
        return cls({one.id: stat_name(one) for one in listed}, reach_of(listed), [*groups])

    def lines(self, text: str, read: Iterable[str]) -> list[str]:
        """Each group ``text`` names, with the members a row read in the stats ``read`` reaches and those it does not."""
        said: list[str] = []
        stats = {one for stat in read for one in self.reach.get(stat, {stat})}
        for group in self.groups:
            if not re.search(group.says, text, re.IGNORECASE) or (group.but and re.search(group.but, text, re.IGNORECASE)):
                continue
            reached = _reached(group, stats)
            named = [one for one in group.members if not _left_out(group, one, text)]
            in_it, out = ([self.names.get(one, one) for one in named if (one in reached) is held] for held in (True, False))
            said.append(f"{group.name}: reaches {', '.join(in_it) or 'none'}; does not reach {', '.join(out) or 'none, it is whole'}")
        return said


def missing_events(groups: Iterable[TextGroup], code: GameCode) -> list[str]:
    """Each event a group describes whose code the build does not hold."""
    return [f"{group.name}: {one.code}" for group in groups for one in group.event
            if not any(one.code in text for text in code.texts.values())]


@dataclass(frozen=True, slots=True)
class _Named:
    """A rule of a system, by its key's words, and the row it reads."""

    rule: str
    words: frozenset[str]
    row: str


def _words(text: str) -> frozenset[str]:
    return frozenset(word for one in _WORD.finditer(text) if len(word := group_of(one, 0).lower()) >= WORD)


def other_index(stats: Iterable[StatBonus], unnamed: Iterable[Unnamed]) -> list[Mismatch]:
    """Each row no call names where a rule whose name shares two words with its text reads another row of the
    same system, one whose own text shares fewer."""
    rules: dict[str, list[_Named]] = defaultdict(list)
    texts: dict[tuple[str, str], str] = {}
    for row in rows_of(stats):
        texts[(row.repository, row.key)] = row.text
        for stat, _ in row.uses:
            rules[row.repository].append(_Named(stat.id, _words(stat.id.partition(".")[2]), row.key))
    found: list[Mismatch] = []
    for one in (row for row in unnamed if row.shows_a_value):
        said = one.text.lower()
        for rule in rules[one.repository]:
            mine = sum(1 for word in rule.words if word in said)
            theirs = sum(1 for word in rule.words if word in texts[(one.repository, rule.row)].lower())
            if mine >= SHARED and mine > theirs:
                found.append(Mismatch(OTHER_INDEX, one.repository, one.key, one.key, one.text, (rule.rule,), reaches=(rule.row,)))
    return found


def _order(one: Mismatch) -> tuple[str, str, str, str]:
    return one.kind, one.repository, one.key, one.text


def code_mismatches(stats: Iterable[StatBonus], code: GameCode, unnamed: Iterable[Unnamed],
                    groups: Iterable[TextGroup]) -> list[Mismatch]:
    """Everything these checks report, by repository and key.

    Raises:
        ValueError: If a group describes an event this build's code does not hold, or names no stat of the build.
    """
    listed, groups = list(stats), list(groups)
    gone = missing_events(groups, code)
    if gone:
        raise ValueError(f"text_groups.toml: no event of this build holds {'; '.join(gone)}")
    found = [*never_rolled(listed, code), *wrong_steps(listed, code), *written_multipliers(listed),
             *short_groups(listed, groups), *other_index(listed, unnamed)]
    return sorted(found, key=_order)
