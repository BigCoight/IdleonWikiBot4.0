"""Build idleon.wiki's GameCalculator gadget with W28's additions on W25's build.

W25's `build_gadget.py` builds the gadget from mediawiki.org's revision 8138392
with the wiki's additions; this script runs that build and applies W28's
additions to its output, each an exact replacement that must match once. The
output is `.claude/context/state/mediawiki/Gadget-GameCalculator.js`, which the
maintainer installs as `MediaWiki:Gadget-GameCalculator.js`; the bot never
writes it.

    python .claude/scratch/W28/build_gadget.py            # writes the gadget
    python .claude/scratch/W28/build_gadget.py --patches  # prints the replacements as JSON

The additions (decisions 1, 2, 4, 5 and 7 in `context/decisions/calculators_w28.md`):

- `atlevel(level, expr)`: `expr` with `L` standing for `level`.
  `sumlevels(from, to, expr)`: `expr` summed with `L` from `from` to `to - 1`,
  whole levels; more than 1,000,000 levels gives NaN. `L` is bound only inside
  these two, and is not a dependency.
- A cost line (`<span class="gt-calc-cost" data-cost-what data-cost-formula
  data-cost-max data-cost-format>` from `Module:GameTable`'s `costs`) in a row
  naming its level box becomes a formula field on that box: `next` is the cost at
  the level, `spent` the sum from 0 to it, `tomax` the sum from it to the max.
  Its block (`.gt-calc-block`) shows the row's own text until a level is typed,
  and the cost lines after; an emptied box clears the lines' hover. Not
  `gt-cost`: that is the card foot's own class in `Template:GameTable/styles.css`.
- `coins` writes a figure below one coin (a cost of 0) as the figure, not as nothing.
- A per-level fill of kind `intervalAdd` (`x1 + 1 per x2 levels`) computes as
  `intervaladd(level, x1, x2)`, and every kind counts from the level plus its
  `data-offset` (`ceil` adds its own inside its rounding).
- `data-calculator-format="pick"` writes the entry of `data-calculator-choices`
  (a JSON list) at the value's index, as text: a per-level table's text column
  (the Emperor's reward by showdown).
- A scope holds up to 2,000 fields, not mediawiki.org's 200: a table of upgrades
  with a level box, a fill and three cost lines a row passes 200 at 40 rows
  (Upgrade Vault 445, Wind Walker's compass about 800). A formula still runs only
  when a field it reads changes.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W25 = HERE.parent / "W25" / "build_gadget.py"
OUT = HERE.parents[2] / ".claude" / "context" / "state" / "mediawiki" / "Gadget-GameCalculator.js"

HEADER_OLD = """ *  - a per-level fill (span.gt-per from Module:PerLevel) in a row naming its level box
 *    (data-gt-level) becomes a formula field reading that box, and the box keeps to
 *    whole levels within its min and max.
 */"""
HEADER_NEW = """ *  - a per-level fill (span.gt-per from Module:PerLevel) in a row naming its level box
 *    (data-gt-level) becomes a formula field reading that box, and the box keeps to
 *    whole levels within its min and max;
 *  - atlevel(level, expr) and sumlevels(from, to, expr): expr with L bound to a level,
 *    and summed over whole levels from `from` to `to` - 1 (the bot's cost formulas);
 *  - a cost line (span.gt-calc-cost from Module:GameTable's costs) in a row naming its level
 *    box becomes the next level's cost, the cost spent to reach the level, or the cost
 *    from it to the max; its block shows the row's own text until a level is typed;
 *  - data-calculator-format "pick" writes the entry of data-calculator-choices at the
 *    value's index;
 *  - a scope holds up to 2,000 fields (mediawiki.org's script: 200);
 *  - coins reads its coins from Module:CoinDisplay/coins.json (the full number until it
 *    arrives) and writes a figure below one coin as the figure;
 *  - a fill of kind intervalAdd computes as intervaladd(level, x1, x2), and every kind
 *    counts from the level plus data-offset.
 * Built by IdleonWikiBot from mediawiki.org's script and these additions; a change
 * goes into that build, not here.
 */"""

# The earlier build's own line names where it was built: the wiki's pages name no
# repository path or task, so it says only who builds the file.
BUILT_OLD = (" * script sees only its own fields. Built by IdleonWikiBot's .claude/scratch/W25/build_gadget.py;\n"
             " * a change goes there, not here.\n")
BUILT_NEW = " * script sees only its own fields.\n"

FUNCS_OLD = "'timer', 'timeriterations', 'timertime'\n\t];\n"
FUNCS_NEW = "'timer', 'timeriterations', 'timertime', 'atlevel', 'sumlevels'\n\t];\n"

IDENT_OLD = "\t\t\telm = elmList[ast.value];\n"
IDENT_NEW = """\t\t\t// idleon.wiki: L is the level atlevel() and sumlevels() bind.
\t\t\tif ( ast.value === 'L' && this.boundLevel !== undefined ) {
\t\t\t\treturn this.boundLevel;
\t\t\t}
\t\t\telm = elmList[ast.value];
"""

LEVELS_AT = "\t\t\t// Special case, index() does not directly eval first arg\n"
LEVELS = """\t\t\t// idleon.wiki: atlevel(level, expr) and sumlevels(from, to, expr) evaluate expr
\t\t\t// with L bound to each whole level; a sum over more than 1,000,000 levels is NaN.
\t\t\tif ( ast.op === 'atlevel' || ast.op === 'sumlevels' ) {
\t\t\t\tvar body = ast.args[ast.args.length - 1];
\t\t\t\tvar outer = this.boundLevel, total = 0, at, from, to;
\t\t\t\tif ( ast.op === 'atlevel' ) {
\t\t\t\t\tif ( ast.args.length !== 2 ) {
\t\t\t\t\t\treturn NaN;
\t\t\t\t\t}
\t\t\t\t\tthis.boundLevel = this.evaluate( ast.args[0] );
\t\t\t\t\ttotal = isNaN( this.boundLevel ) ? NaN : this.evaluate( body );
\t\t\t\t\tthis.boundLevel = outer;
\t\t\t\t\treturn total;
\t\t\t\t}
\t\t\t\tif ( ast.args.length !== 3 ) {
\t\t\t\t\treturn NaN;
\t\t\t\t}
\t\t\t\tfrom = Math.ceil( this.evaluate( ast.args[0] ) );
\t\t\t\tto = Math.ceil( this.evaluate( ast.args[1] ) );
\t\t\t\tif ( isNaN( from ) || isNaN( to ) || to - from > 1000000 ) {
\t\t\t\t\treturn NaN;
\t\t\t\t}
\t\t\t\tfor ( at = from; at < to; at++ ) {
\t\t\t\t\tthis.boundLevel = at;
\t\t\t\t\ttotal += this.evaluate( body );
\t\t\t\t}
\t\t\t\tthis.boundLevel = outer;
\t\t\t\treturn total;
\t\t\t}
"""

DEPS_AT = "\t\t\tif ( tree.op === 'index' && tree.args.length > 0 ) {\n"
DEPS = """\t\t\t// idleon.wiki: the L that atlevel() and sumlevels() bind is not a field.
\t\t\tif ( tree.op === 'atlevel' || tree.op === 'sumlevels' ) {
\t\t\t\ttree.args.forEach( function ( arg, at ) {
\t\t\t\t\tgetIdentifiers( arg ).forEach( function ( x ) {
\t\t\t\t\t\tif ( x !== 'L' || at < tree.args.length - 1 ) {
\t\t\t\t\t\t\tres.add( x );
\t\t\t\t\t\t}
\t\t\t\t\t} );
\t\t\t\t} );
\t\t\t\treturn res;
\t\t\t}
"""

PICK_OLD = "\tvar gameFormat = function ( elm, res ) {\n"
PICK_NEW = """\tvar gameFormat = function ( elm, res ) {
\t\t// idleon.wiki: "pick" writes the entry of data-calculator-choices at the value.
\t\tif ( elm.dataset.calculatorFormat === 'pick' ) {
\t\t\tvar choices = [];
\t\t\ttry {
\t\t\t\tchoices = JSON.parse( elm.dataset.calculatorChoices || '[]' );
\t\t\t} catch ( e ) {}
\t\t\tvar choice = choices[Math.floor( res )];
\t\t\telm.textContent = typeof choice === 'string' ? choice : '';
\t\t\treturn;
\t\t}
"""

COSTS_OLD = """\t\t\tthis.classList.add( 'gtc-field' );
\t\t} );
\t};
"""
COSTS_NEW = """\t\t\tthis.classList.add( 'gtc-field' );
\t\t} );
\t\t// idleon.wiki: each cost line becomes a field on its row's level box: the next
\t\t// level's cost, the cost spent from 0, or the cost from the level to the max.
\t\t$content.find( '[data-gt-level] .gt-calc-cost' ).each( function () {
\t\t\tvar level = this.closest( '[data-gt-level]' ).getAttribute( 'data-gt-level' );
\t\t\tvar cost = this.dataset.costFormula, max = parseFloat( this.dataset.costMax ), formula;
\t\t\tif ( !/^[a-zA-Z_][a-zA-Z0-9_]*$/.test( level ) || !cost || this.classList.contains( 'gtc-field' ) ) {
\t\t\t\treturn;
\t\t\t}
\t\t\tswitch ( this.dataset.costWhat ) {
\t\t\t\tcase 'next':
\t\t\t\t\tformula = 'atlevel(' + level + ', ' + cost + ')';
\t\t\t\t\tbreak;
\t\t\t\tcase 'spent':
\t\t\t\t\tformula = 'sumlevels(0, ' + level + ', ' + cost + ')';
\t\t\t\t\tbreak;
\t\t\t\tcase 'tomax':
\t\t\t\t\tif ( isNaN( max ) ) {
\t\t\t\t\t\treturn;
\t\t\t\t\t}
\t\t\t\t\tformula = 'sumlevels(' + level + ', ' + literal( max ) + ', ' + cost + ')';
\t\t\t\t\tbreak;
\t\t\t\tdefault:
\t\t\t\t\treturn;
\t\t\t}
\t\t\tthis.dataset.calculatorType = 'plain';
\t\t\tthis.dataset.calculatorFormula = formula;
\t\t\tthis.dataset.calculatorFormat = this.dataset.costFormat || 'game';
\t\t\tthis.classList.add( 'gtc-field' );
\t\t} );
\t};
"""

LIMIT_OLD = """		if (elms.length > 200) {
			console.log( "Too many calculator widgets on page" );
"""
LIMIT_NEW = """		// idleon.wiki: a table of upgrades with level boxes and cost lines holds hundreds.
		if (elms.length > 2000) {
			console.log( "Too many calculator widgets on page" );
"""

SHOW_AT = "\t\t\t// idleon.wiki: data-calculator-suffix follows a value, and only a value.\n"
SHOW = """\t\t\t// idleon.wiki: a cost block shows its row's own text until a level is typed.
\t\t\tif ( elm.classList.contains( 'gt-calc-cost' ) && elm.closest( '.gt-calc-block' ) ) {
\t\t\t\tvar block = elm.closest( '.gt-calc-block' ), typed = typeof res === 'number' && !isNaN( res );
\t\t\t\tArray.prototype.forEach.call( block.querySelectorAll( '.gt-calc-today' ), function ( part ) {
\t\t\t\t\tpart.style.display = typed ? 'none' : '';
\t\t\t\t} );
\t\t\t\tArray.prototype.forEach.call( block.querySelectorAll( '.gt-calc-lines' ), function ( part ) {
\t\t\t\t\tpart.style.display = typed ? 'block' : 'none';
\t\t\t\t} );
\t\t\t\tif ( !typed ) {
\t\t\t\t\telm.removeAttribute( 'title' );
\t\t\t\t}
\t\t\t}
"""

COINS_OLD = """\t\telm.title = fullNumber( Math.floor( res ) );
\t};
"""
COINS_NEW = """\t\t// idleon.wiki: a figure below one coin (a cost of 0) is written as the figure.
\t\tif ( !elm.firstChild ) {
\t\t\telm.textContent = fullNumber( Math.floor( res ) );
\t\t}
\t\telm.title = fullNumber( Math.floor( res ) );
\t};
"""

OFFSET_OLD = "\tvar curveFormula = function ( data, level ) {\n"
OFFSET_NEW = """\tvar curveFormula = function ( data, level ) {
\t\t// idleon.wiki: every kind counts from the level plus data-offset (Module:PerLevel's
\t\t// offset); ceil adds its own inside its rounding.
\t\tif ( data.kind !== 'ceil' && parseFloat( data.offset ) ) {
\t\t\tlevel = '(' + level + ' + ' + literal( parseFloat( data.offset ) ) + ')';
\t\t}
"""

INTERVAL_OLD = "\t\t\tdefault:\n\t\t\t\treturn null;\n"
INTERVAL_NEW = """\t\t\tcase 'intervalAdd':
\t\t\t\t// idleon.wiki: x1 + 1 per x2 levels, the game's intervalAdd.
\t\t\t\tvalue = 'intervaladd(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 1 ) + ')';
\t\t\t\tbreak;
\t\t\tdefault:
\t\t\t\treturn null;
"""


# Coins from Module:CoinDisplay/coins.json, read through the API once per page; two
# digits a coin from the right, the highest taking the rest; digits past the 15th a
# double holds are zeros. Matches Module:CoinDisplay's algorithm.
COIN_TIERS_OLD = "\t// Coins as the game draws them, from Polarity down to Copper, as Common.js's\n\t// coindisplay: each coin is a hundred of the one below.\n\tvar COINS = [ 'Copper', 'Silver', 'Gold', 'Platinum', 'Dementia', 'Void', 'Lustre', 'Starfire', 'Dreadlo',\n\t\t'Godshard', 'Sunder', 'Tydal', 'Marbiglass', 'Orberal', 'Eclipse', 'Neuro', 'Isometric', 'Cyber', 'Synthesis',\n\t\t'Polarity' ];\n\tvar coins = function ( elm, res ) {\n\t\tvar n = Math.floor( res );\n\t\telm.textContent = '';\n\t\tfor ( var i = 38; i >= 0; i -= 2 ) {\n\t\t\tvar expo = Math.pow( 10, i );\n\t\t\tif ( n > expo ) {\n\t\t\t\telm.appendChild( picture( COINS[i / 2] + '_Coin.png' ) );\n\t\t\t\telm.appendChild( document.createTextNode( Math.floor( n / expo ) + ' ' ) );\n\t\t\t\tn = n % expo;\n\t\t\t}\n\t\t}\n"
COIN_TIERS_NEW = "\t// The coins in the game, ordered by value, from Module:CoinDisplay/coins.json:\n\t// the one list every coin display on the wiki reads (Module:CoinDisplay and\n\t// Common.js read it too). A new coin is added there, not here. Each coin is a\n\t// hundred of the one below, and the highest takes whatever is left. Fetched\n\t// once per page through the API (index.php?action=raw is behind a Cloudflare\n\t// challenge for scripts); the browser keeps it for an hour.\n\tvar COINS = null;\n\tvar coinsLoaded = $.getJSON( mw.config.get( 'wgScriptPath' ) + '/api.php', {\n\t\taction: 'query', prop: 'revisions', rvprop: 'content', rvslots: 'main',\n\t\ttitles: 'Module:CoinDisplay/coins.json', format: 'json', formatversion: 2,\n\t\tmaxage: 3600, smaxage: 3600\n\t} ).then( function ( answer ) {\n\t\tCOINS = JSON.parse( answer.query.pages[ 0 ].revisions[ 0 ].slots.main.content );\n\t} );\n\t// A whole number's decimal digits: the 15 a double holds, zeros below them,\n\t// so a coin past the 15th digit shows nothing rather than rounding noise.\n\tvar digitsOf = function ( n ) {\n\t\tif ( n < 1e15 ) {\n\t\t\treturn String( n );\n\t\t}\n\t\tvar parts = n.toExponential( 14 ).split( 'e+' );\n\t\tvar digits = parts[ 0 ].replace( '.', '' );\n\t\tfor ( var zeros = Number( parts[ 1 ] ) - 14; zeros > 0; zeros-- ) {\n\t\t\tdigits += '0';\n\t\t}\n\t\treturn digits;\n\t};\n\tvar coins = function ( elm, res ) {\n\t\t// Before the list arrives: the full number, and the coins once it does, from\n\t\t// the field's latest value (a field drawn at page load is drawn again).\n\t\tif ( !COINS ) {\n\t\t\telm.gtCoinValue = res;\n\t\t\telm.textContent = fullNumber( Math.floor( res ) );\n\t\t\telm.title = fullNumber( Math.floor( res ) );\n\t\t\tcoinsLoaded.then( function () {\n\t\t\t\tcoins( elm, elm.gtCoinValue );\n\t\t\t} );\n\t\t\treturn;\n\t\t}\n\t\tvar digits = digitsOf( Math.floor( res ) );\n\t\telm.textContent = '';\n\t\tfor ( var coin = 0; digits.length > 0; coin++ ) {\n\t\t\tvar take = coin === COINS.length - 1 ? digits.length : Math.min( 2, digits.length );\n\t\t\tvar quantity = Number( digits.slice( -take ) );\n\t\t\tif ( quantity > 0 ) {\n\t\t\t\telm.insertBefore( document.createTextNode( quantity + ' ' ), elm.firstChild );\n\t\t\t\telm.insertBefore( picture( COINS[ coin ] + '_Coin.png' ), elm.firstChild );\n\t\t\t}\n\t\t\tdigits = digits.slice( 0, -take );\n\t\t}\n"


def patches() -> list[tuple[str, str]]:
    """Each W28 addition as (text in W25's build, its replacement)."""
    return [
        (HEADER_OLD, HEADER_NEW),
        (BUILT_OLD, BUILT_NEW),
        (FUNCS_OLD, FUNCS_NEW),
        (IDENT_OLD, IDENT_NEW),
        (LEVELS_AT, LEVELS + LEVELS_AT),
        (DEPS_AT, DEPS + DEPS_AT),
        (PICK_OLD, PICK_NEW),
        (COSTS_OLD, COSTS_NEW),
        (SHOW_AT, SHOW + SHOW_AT),
        (LIMIT_OLD, LIMIT_NEW),
        (COINS_OLD, COINS_NEW),
        (OFFSET_OLD, OFFSET_NEW),
        (INTERVAL_OLD, INTERVAL_NEW),
        (COIN_TIERS_OLD, COIN_TIERS_NEW),
    ]


def w25():
    """W25's build script as a module."""
    spec = importlib.util.spec_from_file_location("w25_build_gadget", W25)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build(base: str) -> str:
    """W25's gadget from `base`, then every W28 addition, each matched exactly once."""
    out = w25().build(base)
    for old, new in patches():
        if out.count(old) != 1:
            raise SystemExit(f"W25's build does not hold this exactly once:\n{old}")
        out = out.replace(old, new, 1)
    return out


def main() -> None:
    earlier = w25()
    raw = earlier.BASE.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(raw).hexdigest()[:16] != earlier.BASE_SHA256:
        raise SystemExit(f"{earlier.BASE.name} is not revision 8138392")
    if "--patches" in sys.argv:
        print(json.dumps(patches()))
        return
    out = build(raw.decode("utf-8"))
    OUT.write_bytes(out.encode("utf-8"))
    print(OUT, len(out), hashlib.sha256(out.encode("utf-8")).hexdigest()[:8])


if __name__ == "__main__":
    main()
