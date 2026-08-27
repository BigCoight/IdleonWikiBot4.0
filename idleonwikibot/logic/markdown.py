"""Write the deciphered game logic out as readable markdown.

One page per logic function, plus an index. Each named rule gets its own section
with the formula in a code block, the ids resolved to names, and links to the
other rules it depends on -- so following "what feeds into crystal spawn rate"
is a matter of clicking through rather than grepping the bundle.
"""

from __future__ import annotations

import re
from pathlib import Path

from idleonwikibot.logic.report import Deciphered, Decipherer
from idleonwikibot.logic.residue import residue, residue_of, write_residue
from idleonwikibot.logic.rules import RuleRecord, records_from, write_rules

#: Formulas longer than this get folded onto several lines in the code block.
WRAP = 88


def anchor(text: str) -> str:
    """A GitHub-style heading anchor."""
    slug = re.sub(r"[^\w\s-]", "", text.lower()).strip().replace(" ", "-")
    return re.sub(r"-+", "-", slug)


def rule_section(
    item: Deciphered, known: dict[str, set[str]], wrap: int = WRAP
) -> str:
    """One rule, as a markdown section."""
    lines = [f"### {item.key}", ""]

    # The formula reads parameters (`t`, `i`) the rewriter's stripped-away function
    # wrapper declared; naming them here is what stops a reader hunting for where
    # `t` was set inside the body, where it never was.
    if item.params:
        lines += [
            "**Inputs:** "
            + ", ".join(
                f"`{p}` (read, then reused as a counter)" if p in item.reused
                else f"`{p}`"
                for p in item.params
            ),
            "",
        ]

    formula = item.formula.removeprefix("return ").strip()
    lines += ["```", *_fold(formula, wrap), "```", ""]

    if item.calls or item.state:
        if item.calls:
            linked = ", ".join(f"`{c}`" for c in item.calls)
            lines.append(f"**Uses:** {linked}  ")
        if item.state:
            lines.append(f"**Reads:** {', '.join(f'`{s}`' for s in item.state)}  ")
        lines.append("")

    cross = _cross_links(item.formula, known, item.function)
    if cross:
        lines += ["**Follows on to:** " + ", ".join(cross), ""]

    # Say plainly when a rule still carries engine plumbing the pass could not
    # rewrite, rather than let a reader assume the whole page is finished.
    flags = residue(item.formula)
    if flags:
        lines += ["**Engine residue:** " + ", ".join(f"`{f}`" for f in flags), ""]
    return "\n".join(lines)


def _cross_links(formula: str, known: dict[str, set[str]], current: str) -> list[str]:
    out = []
    for function, key in re.findall(r'\b(\w+)\("([^"]+)"\)', formula):
        if key in known.get(function, ()):
            target = "" if function == current else f"{function}.md"
            out.append(f"[{key}]({target}#{anchor(key)})")
    return sorted(set(out))


OPERATORS = frozenset({"+", "-", "*", "/"})


def _fold(formula: str, width: int) -> list[str]:
    """Break a formula at its outermost operators, indenting continuations.

    Most formulas are one long product of `(1 + bonus / 100)` terms wrapped in a
    single pair of parentheses, so breaking only at depth zero would never fire.
    The whole expression is unwrapped first, then broken at the shallowest depth
    that actually yields lines.
    """
    if "\n" in formula:
        return formula.split("\n")
    if len(formula) <= width:
        return [formula]

    prefix, suffix = "", ""
    if formula.startswith("(") and _closes_at_end(formula):
        prefix, formula, suffix = "(", formula[1:-1].strip(), ")"

    # Try successively deeper nesting levels and keep the first result whose
    # lines actually fit; otherwise the tightest one. Breaking only at depth zero
    # usually fires once and leaves a 300-character line behind.
    best: list[str] | None = None
    for limit in (0, 1, 2, 3):
        lines = _break_at(formula, width, limit)
        if best is None or max(map(len, lines)) < max(map(len, best)):
            best = lines
        if max(map(len, lines)) <= width:
            break

    lines = best or [formula]
    if prefix:
        lines = list(lines)
        lines[0] = prefix + lines[0]
        lines[-1] = lines[-1] + suffix
    return lines


def _closes_at_end(text: str) -> bool:
    depth = 0
    for index, char in enumerate(text):
        depth += (char == "(") - (char == ")")
        if depth == 0:
            return index == len(text) - 1
    return False


def _break_at(formula: str, width: int, limit: int) -> list[str]:
    out: list[str] = []
    line, depth = "", 0
    for token in formula.split(" "):
        opening = token.count("(")
        closing = token.count(")")
        if (
            line
            and depth <= limit
            and token in OPERATORS
            and len(line.strip()) > width // 3
        ):
            out.append(line)
            line = "  " + token
        else:
            line = f"{line} {token}" if line else token
        depth += opening - closing
    out.append(line)
    return out


def function_page(
    function: str, rules: list[Deciphered], known: dict[str, set[str]]
) -> str:
    """A page documenting one logic function."""
    lines = [
        f"# {function}",
        "",
        f"{len(rules)} rules, rewritten from the game bundle.",
        "",
        "[← index](README.md)",
        "",
        "## Contents",
        "",
    ]
    lines += [f"- [{r.key}](#{anchor(r.key)})" for r in rules]
    lines += ["", "---", ""]
    for rule in rules:
        lines.append(rule_section(rule, known))
    return "\n".join(lines)


def index_page(
    counts: list[tuple[str, int]], version: str, residue_count: int = 0
) -> str:
    """The README that fronts one version's rewritten logic.

    Carries the residue count as well as the rule count. A page that showed only
    what was rewritten would read as if everything had come out clean, when 276
    rules still carry engine scaffolding that a reader needs warning about.
    """
    total = sum(c for _, c in counts)
    lines = [
        "# Game logic",
        "",
        f"Rewritten from the game bundle, version **{version}**.",
        "",
        "The game keeps its rules in large functions that dispatch on a string.",
        "Each of those is a page here, and each named rule inside it a section.",
        "",
        "These are a faithful rewrite, not an evaluation: nothing is computed or",
        "guessed, and anything that could not be simplified is shown as it was.",
        "Numeric ids are resolved to names where `overrides/logic_ids.toml` knows",
        "how — so `Talent(1, 26)` reads `Talent(1, 26 = CMON OUT CRYSTALS)`.",
        "",
    ]
    if residue_count:
        # The residue total is the honest headline: it says how much of the corpus
        # still carries engine plumbing the pass could not rewrite, and a jump in
        # it after a patch is the sign a new shape has appeared.
        lines += [
            f"**{residue_count} of {total} rules still carry engine residue**, "
            "flagged in place and listed in `_residue.json`.",
            "",
        ]
    lines += ["| Function | Rules |", "| --- | ---: |"]
    for name, count in counts:
        lines.append(f"| [{name}]({name}.md) | {count} |")
    lines += ["", f"**{total} rules across {len(counts)} functions.**", ""]
    return "\n".join(lines)


def write_all(version: str, destination: Path, decipherer: Decipherer) -> list[Path]:
    """Write the index and one page per logic function.

    The decipherer is required rather than defaulted. It used to fall back to
    ``Decipherer(version)``, which reads whatever Steam has installed -- so a
    caller naming an old version got the *new* build's rules written under the
    old name, silently. Making it an argument means the bundle is always a
    caller's decision, which is a structural fix rather than a check that has to
    be remembered.

    Returns:
        The paths written.
    """
    known = {
        name: {branch.key for branch in branches}
        for name, branches in decipherer.functions.items()
    }

    destination.mkdir(parents=True, exist_ok=True)
    written = [destination / "README.md"]

    counts = []
    records: dict[str, RuleRecord] = {}
    for name, _ in decipherer.names():
        rules = sorted(decipherer.decipher_all(name), key=lambda r: r.key.lower())
        page = destination / f"{name}.md"
        page.write_text(function_page(name, rules, known), encoding="utf-8")
        written.append(page)
        counts.append((name, len(rules)))
        records.update(records_from(name, rules))

    # Deciphered once, then written three ways: the pages above, the machine
    # `_rules.json` the diff compares (an old build cannot be fetched again, so
    # this is the only lasting record of its logic), and the `_residue.json` the
    # rule browser filters on. The comment said "once" and the code asked the
    # decipherer a second time, which doubled every per-run count it carries.
    bodies = {name: record.formula for name, record in records.items()}
    residue_flags = residue_of(bodies)
    written[0].write_text(
        index_page(sorted(counts, key=lambda c: -c[1]), version, len(residue_flags)),
        encoding="utf-8",
    )
    written.append(write_rules(records, destination))
    written.append(write_residue(bodies, destination))
    return written
