"""Build idleon.wiki's GameCalculator gadget with the game's rising `add`, on W36's build.

W36's `build_gadget.py` builds the gadget as installed (W28's build with the
bits format); this script runs that build, checks it is the installed file,
and adds one per-level kind to its output, an exact replacement that must
match once. The output is `.claude/context/state/mediawiki/Gadget-GameCalculator.js`,
which the maintainer installs as `MediaWiki:Gadget-GameCalculator.js`; the bot
never writes it.

    python .claude/scratch/W32/build_gadget.py            # writes the gadget
    python .claude/scratch/W32/build_gadget.py --check    # builds, compares, writes nothing

The addition (`context/decisions/bonus_lists_w32.md`, 39): a fill of kind
`addRising` is the game's `add` with an x2, `x1 * level + x2 * level * (level +
1) / 2`, which `Module:PerLevel` writes as `{1 × level + 0.02 × level × (level +
1) ÷ 2}`. The game's `reduce` needs nothing here: it is `add` with a negative
`per`, which the gadget already computes.
"""

from __future__ import annotations

import hashlib
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W36 = HERE.parent / "W36" / "build_gadget.py"
OUT = HERE.parents[2] / ".claude" / "context" / "state" / "mediawiki" / "Gadget-GameCalculator.js"

HEADER_OLD = """ *  - a fill of kind intervalAdd computes as intervaladd(level, x1, x2), and every kind
 *    counts from the level plus data-offset.
"""
HEADER_NEW = """ *  - a fill of kind intervalAdd computes as intervaladd(level, x1, x2), a fill of kind
 *    addRising (the game's add with an x2) as x1 * level + x2 * level * (level + 1) / 2,
 *    a fill of kind charm as a Sneaking charm's stat, min(x1 + x2 L / (50 + L), x2) +
 *    x2 L / (900 + L), and every kind counts from the level plus data-offset; a fill counting something
 *    other than the level computes from its row's box where the row's data-gt-counter
 *    names the same thing (a card's tier); a fill with data-form="down" computes
 *    rounded down (a value the game floors).
"""

CASE_OLD = """\t\t\tcase 'intervalAdd':
\t\t\t\t// idleon.wiki: x1 + 1 per x2 levels, the game's intervalAdd.
\t\t\t\tvalue = 'intervaladd(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 1 ) + ')';
\t\t\t\tbreak;
"""
CASE_NEW = CASE_OLD + """\t\t\tcase 'charm':
\t\t\t\t// idleon.wiki: a Sneaking charm's stat, min(x1 + x2 L / (50 + L), x2) + x2 L / (900 + L).
\t\t\t\tvalue = 'min(' + number( 'x1', 0 ) + ' + ' + number( 'x2', 0 ) + ' * ' + level + ' / (50 + ' + level + '), ' +
\t\t\t\t\tnumber( 'x2', 0 ) + ') + ' + number( 'x2', 0 ) + ' * ' + level + ' / (900 + ' + level + ')';
\t\t\t\tbreak;
\t\t\tcase 'addRising':
\t\t\t\t// idleon.wiki: the game's add with an x2: x1 a level, and x2 more each level after.
\t\t\t\tvalue = number( 'x1', 0 ) + ' * ' + level + ' + ' + number( 'x2', 0 ) + ' * ' + level + ' * (' + level + ' + 1) / 2';
\t\t\t\tbreak;
"""


#: A curve the game floors (a shrine's) computes rounded down: Module:PerLevel
#: writes its span with data-form="down".
FORM_OLD = """		if ( data.form === 'up' ) {
			return 'ceil(' + value + ')';
		}
"""
FORM_NEW = FORM_OLD + """		if ( data.form === 'down' ) {
			// idleon.wiki: a value the game floors.
			return 'floor(' + value + ')';
		}
"""


#: A fill counting something other than the level (a card's tier) computes from
#: its row's box where the row says its box counts that (`data-gt-counter`,
#: from Module:GameTable), and is left as written elsewhere.
COUNTER_OLD = """				( this.dataset.counter && this.dataset.counter !== 'level' ) ) {
"""
COUNTER_NEW = """				( this.dataset.counter && this.dataset.counter !== 'level' &&
					this.dataset.counter !== this.closest( '[data-gt-level]' ).getAttribute( 'data-gt-counter' ) ) ) {
"""


def patches() -> list[tuple[str, str]]:
    """Each addition as (text in W36's build, its replacement)."""
    return [(HEADER_OLD, HEADER_NEW), (CASE_OLD, CASE_NEW), (COUNTER_OLD, COUNTER_NEW), (FORM_OLD, FORM_NEW)]


def w36():
    """W36's build script as a module."""
    spec = importlib.util.spec_from_file_location("w36_build_gadget", W36)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build() -> str:
    """W36's gadget, checked against the installed file, then every addition here."""
    out = w36().build()
    installed = OUT.read_bytes().decode("utf-8").replace("\r\n", "\n")
    if out != installed and "case 'addRising'" not in installed:
        raise SystemExit(f"W36's build is not {OUT.name} as it stands: the state file moved")
    for old, new in patches():
        if out.count(old) != 1:
            raise SystemExit(f"W36's build does not hold this exactly once:\n{old}")
        out = out.replace(old, new, 1)
    return out


def main() -> None:
    out = build()
    if "--check" in sys.argv:
        print(f"built {len(out)} characters, {hashlib.sha256(out.encode('utf-8')).hexdigest()[:8]}; nothing written")
        return
    OUT.write_bytes(out.encode("utf-8"))
    print(OUT, len(out), hashlib.sha256(out.encode("utf-8")).hexdigest()[:8])


if __name__ == "__main__":
    main()
