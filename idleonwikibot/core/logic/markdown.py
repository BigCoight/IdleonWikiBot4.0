"""Write the deciphered game logic out as readable markdown.

One page per logic function, plus an index. Each named rule gets its own section
with the formula in a code block, the ids resolved to names, and links to the
other rules it depends on -- so following "what feeds into crystal spawn rate"
is a matter of clicking through rather than grepping the bundle.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import NamedTuple

from idleonwikibot.core.logic.highlight import classify, to_document
from idleonwikibot.core.logic.layout import wrap as lay_out
from idleonwikibot.core.logic.report import Deciphered, Decipherer
from idleonwikibot.core.logic.residue import residue, residue_of, write_residue
from idleonwikibot.core.logic.rules import RuleRecord, records_from, write_rules

#: Formulas longer than this get folded onto several lines in the code block.
WRAP = 88


def anchor(text: str) -> str:
    """A GitHub-style heading anchor."""
    slug = re.sub(r"[^\w\s-]", "", text.lower()).strip().replace(" ", "-")
    return re.sub(r"-+", "-", slug)


def painted(formula: str, colour: bool = False) -> list[str]:
    """A laid-out formula as a code block, coloured or plain.

    **Colour costs the source, and the source is read too.** A `<pre>` of
    spans is the only way to have colour and marking in one block, and it is
    what the changelog needs -- but on a rule page there is no marking to
    protect, and every token becomes forty characters of `<span style>`. The
    57 logic pages go from **645,117 characters to 4,030,882**, and the longest
    line from 984 to 6,921, which is a file nobody can read raw or grep.

    So the rule pages take a fence unless colour is asked for. The fence
    renders nothing inside it -- that is the whole trade -- but a fenced page
    is small, greppable, and **tagged `python`, so GitHub's own lexer colours
    it server-side** where the `style` a `<pre>` carries would be stripped.

    A Python lexer is wrong about this language in the places decisions 62, 65
    and 21 made it deliberately not Python: `then` reads as a name,
    `is not set` as three, `[71 = Dungeon XP]` as arithmetic and `?name` as a
    stray operator. That is **763 of 13,744 lines**. Wrong on 6% and right on
    the rest beats plain grey, and it costs the file nothing.

    `<pre>` escapes `<`, `>` and `&` and leaves the rest of the build's own
    text alone, so the coloured form does not reopen the escaping the fence
    was avoiding: outside a `<pre>`, `Have_ban_i` and
    `save.OptionsListAccount[484]` are both markdown syntax. Inside one they
    are what the build wrote.
    """
    if not colour:
        return ["```python", *formula.splitlines(), "```"]
    return [
        "<pre>",
        *(to_document(classify(line)) for line in formula.splitlines()),
        "</pre>",
    ]


def rule_section(
    item: Deciphered,
    known: dict[str, set[str]],
    wrap: int = WRAP,
    colour: bool = False,
) -> str:
    """One rule, as a markdown section."""
    lines = [f"### {item.key}", ""]

    # A whole-function rule repeats its page's own name as its heading, which
    # on its own reads like a rule that happens to share the name. Saying which
    # it is costs a line and stops a reader looking for the other rules.
    if item.whole:
        lines += [
            "**The whole function.** It dispatches on no key, so all of it is "
            "one rule and every argument is an input.",
            "",
        ]

    # Said before the formula, not after it. A reader who is told at the end
    # that they were reading a tween curve has already read it as a bonus.
    if item.draws:
        lines += [f"**Presentation:** {item.draws}, rather than a game rule.", ""]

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

    # One read of the game to a line, with the width as a backstop -- the same
    # layout the changelog shows, from the same module (`logic.layout`). This
    # A width-only folder here instead would put one rule on a single line of
    # 3,552 characters, and would disagree with the changelog about the rest.
    formula = item.formula.removeprefix("return ").strip()
    lines += [*painted(lay_out(formula, deep=True, width=wrap), colour), ""]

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




def function_page(
    function: str,
    rules: list[Deciphered],
    known: dict[str, set[str]],
    colour: bool = False,
) -> str:
    """A page documenting one logic function."""
    lines = [
        f"# {function}",
        "",
        f"{len(rules)} rule{'' if len(rules) == 1 else 's'}, rewritten from "
        "the game bundle.",
        "",
        "[← index](README.md)",
        "",
        "## Contents",
        "",
    ]
    lines += [f"- [{r.key}](#{anchor(r.key)})" for r in rules]
    lines += ["", "---", ""]
    for rule in rules:
        lines.append(rule_section(rule, known, colour=colour))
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
        "The game keeps its rules in large functions. Most of those dispatch on a",
        "string, and each named rule inside one is a section here; the rest compute",
        "one answer, and the rule is the whole function, named after it.",
        "",
        "These are a faithful rewrite, not an evaluation: nothing is computed or",
        "guessed, and anything that could not be simplified is shown as it was.",
        "Numeric ids are resolved to names where `overrides/names/logic_ids.toml` knows",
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


def write_all(
    version: str,
    destination: Path,
    decipherer: Decipherer,
    colour: bool = False,
) -> list[Path]:
    """Write the index and one page per logic function.

    ``colour`` draws every rule in its kinds, at the cost of a source file six
    times the size whose longest line runs to 6,900 characters. Off by
    default, so what lands in the export stays readable as text; see
    :func:`painted`.

    The decipherer is required rather than defaulted. Falling back to
    ``Decipherer(version)`` reads whatever Steam has installed, so a caller
    naming an old version gets the *new* build's rules written under the old
    name, silently. As an argument the bundle is always a caller's decision,
    which is structural rather than a check that has to be remembered.

    Returns:
        The paths written, the index first.
    """
    pages = write_pages(destination, decipherer, colour)
    return [write_index(version, destination, pages), *pages.files]


class Pages(NamedTuple):
    """What :func:`write_pages` wrote: every file but the index, and what the index counts."""

    files: list[Path]
    counts: list[tuple[str, int]]
    residue: int


def write_index(version: str, destination: Path, pages: Pages) -> Path:
    """Write the index of ``pages``, the one file that names the build."""
    index = destination / "README.md"
    index.write_text(index_page(sorted(pages.counts, key=lambda c: -c[1]), version, pages.residue), encoding="utf-8")
    return index


def write_pages(destination: Path, decipherer: Decipherer, colour: bool = False) -> Pages:
    """Write one page per logic function, and the records the pages are made of."""
    known = {
        name: {branch.key for branch in branches}
        for name, branches in decipherer.functions.items()
    }

    destination.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    counts = []
    records: dict[str, RuleRecord] = {}
    for name, _ in decipherer.names():
        rules = sorted(decipherer.decipher_all(name), key=lambda r: r.key.lower())
        page = destination / f"{name}.md"
        page.write_text(function_page(name, rules, known, colour), encoding="utf-8")
        written.append(page)
        counts.append((name, len(rules)))
        records.update(records_from(name, rules))

    # Deciphered once, then written three ways: the pages above, the machine
    # `_rules.json` the diff compares (an old build cannot be fetched again, so
    # this is the only lasting record of its logic), and the `_residue.json` the
    # rule browser filters on. The comment said "once" and the code asked the
    # decipherer a second time, which doubled every per-run count it carries.
    bodies = {name: record.formula for name, record in records.items()}
    written.append(write_rules(records, destination))
    written.append(write_residue(bodies, destination))
    return Pages(written, counts, len(residue_of(bodies)))
