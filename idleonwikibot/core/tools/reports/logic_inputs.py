"""Work out what each rule's inputs are for, and propose names for them.

Every rule the game runs takes its arguments from the enclosing dispatch
function -- ``_customBlock_AtomCollider(e, t, i)`` -- and the compiler has left
nothing of them but ``t`` and ``i``. Measured over 1.20a: **1,947 inputs across
975 rules, every one of them a single character.** A reader meeting
``save.Atoms[floor(t)]`` has to work out what ``t`` is before anything else on
the page can be read.

This tool proposes. It never binds. Decision 22 is why: a minified name is not a
name, and a confidently wrong *good-looking* name is worse than ``t``, because
``t`` at least admits it is unidentified. So the output is a ranked list with the
evidence beside it in ``reports/logic-inputs.md``, and the maintainer confirms what
survives into ``overrides/logic_inputs.toml``. Same cycle as the index atlas and
the asset families: a tool proposes, a human confirms, and the confirmed answer
makes the next round's evidence better.

**A name belongs to one rule, never to the language.** ``t`` in two rules is two
different parameters that happen to share a minified name; ``Summoning``'s ``t``
alone indexes fifteen different containers across its branches. Everything here
is keyed by ``function.rule`` and input together.

Evidence, strongest first:

1. **Indexing a named container.** ``save.Atoms[floor(t)]`` says ``t`` indexes
   ``Atoms``. Only counted when the rule indexes exactly one container with it --
   two containers means the input is doing two jobs, or one of them is a
   coincidence, and either way it is not settled.
2. **Compared against literals.** ``t == "MINING"`` says ``t`` is a name, not a
   number, whatever else is unknown.
3. **Call sites.** ``Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(
   save.UserInfo[0]), 7)`` says the first input is a player, from the outside.

Read from ``generated/exported/<version>/logic/_rules.json`` rather than from the
bundle, because that file already carries the rewritten formula, the declared
inputs and the call graph -- and because it exists for versions whose bundle does
not.

    python -m idleonwikibot.core.tools.reports.logic_inputs --version 1.20a
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.logic.rules import RuleRecord, load_rules

#: Where the proposals are written for a human to work through.
REPORT = paths.REPORTS_ROOT / "logic-inputs.md"

#: Where confirmed names live. Written by hand, never by this tool.
OVERRIDE = paths.OVERRIDES_DIR / "logic_inputs.toml"

#: How many proposals one round puts in front of the maintainer. Twenty is the
#: figure the asset families settled on, and a short round is the right outcome
#: when the evidence runs out rather than a reason to loosen the evidence.
ROUND = 20

#: The containers a subscript can be read out of. Anything else at the head of a
#: path is a temporary or an engine object, and says nothing about the input.
_PREFIXES = ("save.", "cache.", "CustomLists.", "CustomMaps.")

#: `X[t]`, `X[floor(t)]` and `X[round(t)]` all say the same thing. The rounding
#: is the compiler making an integer of a number the game stores as a float.
#:
#: The prefix is **required**, not optional. Without it `e[t]` reads as evidence
#: that `t` indexes a container called `e`, and `e` is whatever the compiler last
#: parked there -- a minified name is not a name (decision 22). The four
#: containers below are the only ones the logic reads out of.
_INDEXED = r"((?:save|cache|CustomLists|CustomMaps)\.[A-Za-z_]\w*)\[(?:floor\(|round\()?{name}\)?\]"

#: `t == 5`, `t == "MINING"`, and the same with the operands the other way round.
_COMPARED = r'(?:{name} [=!]= ("(?:[^"]*)"|-?\d+(?:\.\d+)?)|("(?:[^"]*)"|-?\d+(?:\.\d+)?) [=!]= {name})'

#: One name the container does not suggest well. `getPlayersUsername` is what
#: the mechanical rule below produces for the list of every player on the
#: account, and `player` is what it means. Kept to one entry deliberately: this
#: is a suggestion generator, and hand-worked answers belong in the override.
_SUGGESTIONS = {"GetPlayersUsernames": "player"}


@dataclass
class Proposal:
    """One rule's one input, and everything known about it."""

    rule: str
    name: str
    #: Containers this input is used to index, and how often.
    indexes: Counter[str] = field(default_factory=Counter)
    #: Literals it is compared against.
    literals: list[str] = field(default_factory=list)
    #: What other rules pass in this position, as written at the call site.
    arguments: list[str] = field(default_factory=list)

    @property
    def container(self) -> str | None:
        """The one container this input indexes, if it indexes exactly one.

        Two containers is not weaker evidence, it is *absent* evidence: the
        input is either doing two jobs or one of the matches is a coincidence,
        and nothing here can tell which.
        """
        return next(iter(self.indexes)) if len(self.indexes) == 1 else None

    @property
    def rank(self) -> int:
        """How strong the case is, 1 being strongest. 4 means nothing to say."""
        if self.container is not None:
            return 1 if self.indexes.total() > 1 else 2
        if self.literals or self.arguments:
            return 3
        return 4

    @property
    def proposed(self) -> str | None:
        """A name to put in front of the maintainer, or None with nothing to go on."""
        container = self.container
        if container is None:
            return None
        bare = container
        for prefix in _PREFIXES:
            bare = bare.removeprefix(prefix)
        suggested = _SUGGESTIONS.get(bare)
        if suggested is not None:
            return suggested
        # Singular, because the input is one of them rather than all of them.
        bare = bare[:-1] if bare.endswith("s") and not bare.endswith("ss") else bare
        return bare[:1].lower() + bare[1:]

    def evidence(self) -> str:
        """One line saying what the proposal rests on."""
        if self.container is not None:
            sites = self.indexes.total()
            return f"indexes `{self.container}` ({sites} site{'s' if sites > 1 else ''})"
        if self.literals:
            shown = ", ".join(f"`{value}`" for value in self.literals[:4])
            return f"compared against {shown}"
        callers = ", ".join(f"`{argument}`" for argument in self.arguments[:2])
        return f"callers pass {callers}"


def proposals(rules: dict[str, RuleRecord]) -> list[Proposal]:
    """Every (rule, input) pair, with whatever evidence the corpus offers."""
    found: list[Proposal] = []
    callers = _call_arguments(rules)
    for rule, record in rules.items():
        for position, name in enumerate(record.params):
            item = Proposal(rule=rule, name=name)
            expression = _INDEXED.replace("{name}", re.escape(name))
            item.indexes.update(re.findall(expression, record.formula))
            compared = _COMPARED.replace("{name}", re.escape(name))
            item.literals = sorted(
                {group for match in re.findall(compared, record.formula) for group in match if group}
            )
            item.arguments = callers.get((rule, position), [])
            found.append(item)
    return found


def _call_arguments(rules: dict[str, RuleRecord]) -> dict[tuple[str, int], list[str]]:
    """What every rule is passed by the rules that call it, keyed by position.

    A call reads ``Function("Key", t, i)``: the first argument selects the branch
    and the rest are the inputs, in order, so argument *n + 1* is input *n*. That
    is the same off-by-one decision 59 records for why the dispatch key is not
    counted among a rule's inputs.
    """
    out: dict[tuple[str, int], list[str]] = {}
    for record in rules.values():
        for function, key, arguments in _calls_in(record.formula):
            target = f"{function}.{key}"
            if target not in rules:
                continue
            for position, argument in enumerate(arguments):
                out.setdefault((target, position), []).append(argument)
    return out


def _calls_in(formula: str) -> list[tuple[str, str, list[str]]]:
    """Every ``Function("Key", …)`` call in one formula, with its arguments."""
    found: list[tuple[str, str, list[str]]] = []
    for match in re.finditer(r'\b([A-Z]\w*)\("([^"]+)"', formula):
        end = _closes(formula, match.end())
        if end < 0:
            continue
        rest = formula[match.end() : end].lstrip(", ")
        found.append((match.group(1), match.group(2), _arguments(rest) if rest else []))
    return found


def _closes(text: str, position: int) -> int:
    depth = 1
    for index in range(position, len(text)):
        if text[index] in "([":
            depth += 1
        elif text[index] in ")]":
            depth -= 1
            if depth == 0:
                return index
    return -1


def _arguments(text: str) -> list[str]:
    parts, depth, last = [], 0, 0
    for index, character in enumerate(text):
        if character in "([":
            depth += 1
        elif character in ")]":
            depth -= 1
        elif character == "," and depth == 0:
            parts.append(text[last:index].strip())
            last = index + 1
    parts.append(text[last:].strip())
    return [part for part in parts if part]


def write_report(found: list[Proposal], path: Path, version: str) -> int:
    """Write one round of proposals, and return how many are in it."""
    ranked = sorted(
        (item for item in found if item.rank < 4 and item.proposed),
        key=lambda item: (item.rank, -item.indexes.total(), item.rule),
    )[:ROUND]
    unnamed = sum(1 for item in found if item.rank == 4)
    lines = [
        "# What the logic's inputs are for",
        "",
        "Every rule takes its arguments from the dispatch function that holds it, and",
        "the compiler left nothing of them but one letter. Nothing here is applied:",
        "these are proposals with their evidence, for you to accept, correct or throw",
        "out. A wrong name that looks right is worse than `t`, which at least admits",
        "it is unidentified.",
        "",
        "Confirm one by adding it to `overrides/logic_inputs.toml`:",
        "",
        "```toml",
        "[[input]]",
        'rule = "AtomCollider.AtomBonuses"',
        'input = "t"',
        'name = "atom"',
        'evidence = "indexes save.Atoms and CustomLists.AtomInfo"',
        "```",
        "",
        f"Regenerate with `python -m idleonwikibot.core.tools.reports.logic_inputs --version {version}`.",
        "",
        f"**{len(found):,} inputs across {len({item.rule for item in found}):,} "
        f"rules.** {len(found) - unnamed:,} have evidence of some kind.",
        "",
        f"**{unnamed:,} have none at all** and keep their minified name. That is the",
        "honest state rather than a backlog: an input nothing in the game explains",
        "cannot be named by looking harder at the game.",
        "",
        f"## This round: {len(ranked)}",
        "",
        "| Rule | Input | Proposed | Evidence | Rank |",
        "| --- | --- | --- | --- | ---: |",
    ]
    for item in ranked:
        lines.append(
            f"| `{item.rule}` | `{item.name}` | `{item.proposed}` | "
            f"{item.evidence()} | {item.rank} |"
        )
    lines += [
        "",
        "Rank 1 is an input used to index one named container more than once; rank 2",
        "is the same with a single site; rank 3 has no indexing behind it, only",
        "literals it is compared against or what callers pass in.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(ranked)


def main() -> None:
    parser = argparse.ArgumentParser(description="Propose names for the logic's inputs.")
    parser.add_argument("--version", default="1.20a")
    parser.add_argument("--exported", type=Path, default=paths.EXPORTED_ROOT)
    args = parser.parse_args()

    rules = load_rules(args.version, args.exported)
    found = proposals(rules)
    written = write_report(found, REPORT, args.version)

    by_rank = Counter(item.rank for item in found)
    print(f"inputs                     : {len(found)}")
    print(f"  indexing one container   : {by_rank[1] + by_rank[2]}")
    print(f"  literals or call sites   : {by_rank[3]}")
    print(f"  nothing to go on         : {by_rank[4]}")
    print(f"proposed this round        : {written}  -> {REPORT}")
    print(f"confirmed in the override  : {_confirmed()}  ({OVERRIDE})")


def _confirmed() -> int:
    """How many names the maintainer has confirmed so far."""
    if not OVERRIDE.is_file():
        return 0
    import tomllib

    with OVERRIDE.open("rb") as handle:
        return len(tomllib.load(handle).get("input", []))


if __name__ == "__main__":
    main()
