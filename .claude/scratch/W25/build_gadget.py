"""Build idleon.wiki's Calculator gadget: mediawiki.org's script plus the wiki's additions.

The base is `MediaWiki:Gadget-Global-Calculator.js` revision 8138392
(mediawiki.org, CC BY-SA 3.0/4.0, by Bawolff), kept beside this file. Each
addition is an exact replacement that must match once, so a changed base
stops the build instead of being patched blind. The output is
`wiki/MediaWiki_Gadget-Calculator.js`, which the maintainer installs as
`MediaWiki:Gadget-Calculator.js`; the bot never writes it.

    python .claude/scratch/W25/build_gadget.py            # writes the gadget
    python .claude/scratch/W25/build_gadget.py --patches  # prints the replacements as JSON

The additions (decisions 1, 4, 6 in `context/decisions/calculators_w25.md`):

- The game's formula kinds as formula functions, as `MediaWiki:Common.js`'s
  `lavaFunc` writes them: `add`, `decay`, `decaymulti`, `adddecay`,
  `intervaladd`, `bigbase`, `reduce`, each `(level, x1, x2)`, and `cheaper`
  (`100 * (1 - 1 / (1 + x1 * level / 100))`, the game's "X% cheaper").
- `data-calculator-format`: `game` writes a number as `{{Numdisplay}}` does
  (Module:NumberFormater's ladder), `full` with thousands separators. The
  title holds the fill's notation and, where the ladder rounded, the full
  figure.
- A per-level fill (`<span class="gt-per" data-kind ...>` from
  Module:PerLevel) inside a row naming its level box (`data-gt-level="lvl5"`)
  becomes a formula field reading that box. Before a level is typed it keeps
  its notation, and an emptied box brings the notation back.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE / "Global-Calculator-8138392.js"
BASE_SHA256 = "db346e8487127f39"
OUT = HERE.parents[2] / "wiki" / "MediaWiki_Gadget-Calculator.js"

HEADER_AT = "(function () {\n"
HEADER = """/*
 * idleon.wiki's Calculator gadget: mediawiki.org's MediaWiki:Gadget-Global-Calculator.js
 * (revision 8138392, by Bawolff, CC BY-SA 3.0/4.0) with the wiki's additions, each
 * marked "idleon.wiki". Built by IdleonWikiBot's .claude/scratch/W25/build_gadget.py;
 * a change goes there, not here.
 *
 * Additions:
 *  - the game's formula kinds as formula functions: add, decay, decaymulti, adddecay,
 *    intervaladd, bigbase, reduce, each (level, x1, x2), as MediaWiki:Common.js's lavaFunc,
 *    and cheaper (level, x1): the game's "X% cheaper", 100 x (1 - 1 / (1 + x1 x level / 100));
 *  - data-calculator-format: "game" writes a number as {{Numdisplay}} does, "full" with
 *    thousands separators; the title holds the notation and the full figure;
 *  - a per-level fill (span.gt-per from Module:PerLevel) in a row naming its level box
 *    (data-gt-level) becomes a formula field reading that box.
 */
"""

FUNCS_AT = "\tvar allFuncs = mathFuncs.concat(otherFuncs);\n"
FUNCS = """\t// idleon.wiki: the game's formula kinds, (level, x1, x2), as MediaWiki:Common.js's
\t// lavaFunc and the bot's per-level curves write them.
\tvar gameFuncs = {
\t\tadd: function ( l, x1, x2 ) {
\t\t\treturn x2 ? ( ( x1 + x2 ) / x2 + 0.5 * ( l - 1 ) ) / ( x1 / x2 ) * l * x1 : l * x1;
\t\t},
\t\tdecay: function ( l, x1, x2 ) { return l * x1 / ( l + x2 ); },
\t\tdecaymulti: function ( l, x1, x2 ) { return 1 + l * x1 / ( l + x2 ); },
\t\tadddecay: function ( l, x1 ) {
\t\t\treturn l <= 50001 ? x1 * l : x1 * 50000 + ( l - 50000 ) / ( l - 50000 + 150000 ) * x1 * 50000;
\t\t},
\t\tintervaladd: function ( l, x1, x2 ) { return x1 + Math.floor( l / x2 ); },
\t\tbigbase: function ( l, x1, x2 ) { return x1 + x2 * l; },
\t\treduce: function ( l, x1, x2 ) { return x1 - x2 * l; },
\t\t// "X% cheaper": 100 x (1 - 1 / (1 + x1 x level / 100)).
\t\tcheaper: function ( l, x1 ) { return 100 * ( 1 - 1 / ( 1 + x1 * l / 100 ) ); }
\t};
\tallFuncs = allFuncs.concat( Object.keys( gameFuncs ) );
"""

EVAL_AT = "\t\t\t// js Math.round is weird."
EVAL = """\t\t\t// idleon.wiki: the game's formula kinds.
\t\t\tif ( Object.prototype.hasOwnProperty.call( gameFuncs, ast.op ) ) {
\t\t\t\treturn gameFuncs[ast.op].apply( null, evaledArgs );
\t\t\t}

"""

FORMAT_OLD = """\t\t} else if ( elm.dataset.calculatorType !== 'passthru' ) {
\t\t\t// plain type.
\t\t\telm.setAttribute( 'data-calculator-real-value', res );
\t\t\telm.textContent = format( res, elm.dataset, mappingOut );
\t\t}"""
FORMAT_NEW = """\t\t} else if ( elm.dataset.calculatorType !== 'passthru' ) {
\t\t\t// plain type.
\t\t\telm.setAttribute( 'data-calculator-real-value', res );
\t\t\tif ( elm.dataset.calculatorNote !== undefined && isNaN( res ) ) {
\t\t\t\t// idleon.wiki: no level typed, so the fill reads as its notation again.
\t\t\t\telm.textContent = elm.dataset.calculatorNote;
\t\t\t\telm.removeAttribute( 'title' );
\t\t\t} else if ( elm.dataset.calculatorFormat && typeof res === 'number' && !isNaN( res ) ) {
\t\t\t\tgameFormat( elm, res );
\t\t\t} else {
\t\t\t\telm.textContent = format( res, elm.dataset, mappingOut );
\t\t\t}
\t\t}"""

SETUP_OLD = "\tvar setup = function ( $content ) {\n"
SETUP_NEW = """\t// idleon.wiki: numbers as {{Numdisplay}} writes them (Module:NumberFormater): digits
\t// below a thousand, a fraction to three significant figures, then K M B T Q QQ with
\t// three significant figures rounded up, and past QQ an exponent.
\tvar SUFFIXES = [ 'K', 'M', 'B', 'T', 'Q', 'QQ' ];
\tvar trimZeros = function ( text ) {
\t\treturn text.indexOf( '.' ) === -1 ? text : text.replace( /0+$/, '' ).replace( /\\.$/, '' );
\t};
\tvar roundTo = function ( value, places ) {
\t\tvar scale = Math.pow( 10, places );
\t\treturn trimZeros( ( Math.floor( value * scale + 0.5 ) / scale ).toFixed( places ) );
\t};
\t// The whole part's digits, from the number as written (3e35 is a 3 and 35 zeros),
\t// as the module reads the text it is given.
\tvar wholeDigits = function ( value ) {
\t\tvar whole = Math.floor( value );
\t\tif ( whole < 1e21 ) {
\t\t\treturn whole.toFixed( 0 );
\t\t}
\t\tvar written = String( whole ).split( 'e+' ), mantissa = written[0].split( '.' );
\t\tvar digits = mantissa[0] + ( mantissa[1] || '' );
\t\twhile ( digits.length < Number( written[1] ) + 1 ) {
\t\t\tdigits += '0';
\t\t}
\t\treturn digits;
\t};
\tvar shifted = function ( whole, places ) {
\t\tif ( places === 0 ) {
\t\t\treturn whole;
\t\t}
\t\twhile ( whole.length <= places ) {
\t\t\twhole = '0' + whole;
\t\t}
\t\treturn trimZeros( whole.slice( 0, whole.length - places ) + '.' + whole.slice( whole.length - places ) );
\t};
\tvar ceiled = function ( whole, keep ) {
\t\tif ( keep >= whole.length ) {
\t\t\treturn whole;
\t\t}
\t\tvar head = whole.slice( 0, keep );
\t\treturn /^0*$/.test( whole.slice( keep ) ) ? head : String( Number( head ) + 1 );
\t};
\tvar significant = function ( value ) {
\t\tif ( value === 0 ) {
\t\t\treturn '0';
\t\t}
\t\tif ( value < 0.001 ) {
\t\t\tvar power = Math.floor( Math.log10( value ) );
\t\t\treturn roundTo( value / Math.pow( 10, power ), 2 ) + ' E' + power;
\t\t}
\t\treturn roundTo( value, Math.max( 0, 2 - Math.floor( Math.log10( value ) ) ) );
\t};
\tvar gameNumber = function ( value ) {
\t\tif ( !isFinite( value ) ) {
\t\t\treturn String( value );
\t\t}
\t\tvar size = Math.abs( value ), said;
\t\tif ( size < 1000 && size !== Math.floor( size ) ) {
\t\t\tsaid = significant( size );
\t\t} else {
\t\t\tvar whole = wholeDigits( size );
\t\t\tif ( whole.length <= 3 ) {
\t\t\t\tsaid = whole;
\t\t\t} else {
\t\t\t\tvar at = Math.floor( ( whole.length - 4 ) / 3 ), band = ( whole.length - 4 ) % 3;
\t\t\t\tif ( at >= SUFFIXES.length ) {
\t\t\t\t\tsaid = shifted( whole.slice( 0, 3 ), 2 ) + ' E' + ( whole.length - 1 );
\t\t\t\t} else {
\t\t\t\t\tsaid = shifted( ceiled( whole, whole.length - ( 3 * at + 1 + band ) ), 2 - band ) +
\t\t\t\t\t\t' ' + SUFFIXES[at];
\t\t\t\t}
\t\t\t}
\t\t}
\t\treturn value < 0 && said !== '0' ? '-' + said : said;
\t};
\t// A number in full: thousands separators on the whole part, two decimals at most.
\tvar fullNumber = function ( value ) {
\t\tif ( !isFinite( value ) ) {
\t\t\treturn String( value );
\t\t}
\t\tvar size = Math.abs( value );
\t\tvar decimals = roundTo( size - Math.floor( size ), 2 );
\t\tvar whole = wholeDigits( size );
\t\tif ( decimals === '1' ) {
\t\t\twhole = wholeDigits( size + 1 );
\t\t\tdecimals = '0';
\t\t}
\t\twhole = whole.replace( /\\B(?=(\\d{3})+(?!\\d))/g, ',' );
\t\treturn ( value < 0 ? '-' : '' ) + whole + ( decimals === '0' ? '' : decimals.slice( 1 ) );
\t};
\t// A field's value in its format, titled with its notation and, where the ladder
\t// rounded, the full figure: "5 per level = 7,500".
\tvar gameFormat = function ( elm, res ) {
\t\tvar shown = elm.dataset.calculatorFormat === 'full' ? fullNumber( res ) : gameNumber( res );
\t\tvar note = ( elm.dataset.calculatorNote || '' ).replace( /^\\{/, '' ).replace( /\\}$/, '' );
\t\tvar full = Math.abs( res ) >= 1000 ? fullNumber( Math.round( res ) ) : shown;
\t\tvar title = full !== shown ? ( note ? note + ' = ' : '' ) + full : note;
\t\telm.textContent = shown;
\t\tif ( title ) {
\t\t\telm.title = title;
\t\t} else {
\t\t\telm.removeAttribute( 'title' );
\t\t}
\t};

\t// idleon.wiki: a per-level fill's curve as a formula on its row's level box.
\tvar literal = function ( value ) {
\t\tvar text = String( value );
\t\tif ( /e/i.test( text ) ) {
\t\t\ttext = value.toFixed( 20 ).replace( /0+$/, '' ).replace( /\\.$/, '' );
\t\t}
\t\treturn value < 0 ? '(0 - ' + text.slice( 1 ) + ')' : text;
\t};
\tvar curveFormula = function ( data, level ) {
\t\tvar number = function ( key, fallback ) {
\t\t\tvar value = parseFloat( data[key] );
\t\t\treturn literal( isNaN( value ) ? fallback : value );
\t\t};
\t\tvar per = number( 'per', 1 ), value;
\t\tswitch ( data.kind ) {
\t\t\tcase 'add':
\t\t\t\tvalue = number( 'base', 0 ) + ' + ' + per + ' * ' + level;
\t\t\t\tbreak;
\t\t\tcase 'addDecay':
\t\t\t\tvalue = number( 'base', 0 ) + ' + adddecay(' + level + ', ' + per + ')';
\t\t\t\tbreak;
\t\t\tcase 'decay':
\t\t\t\tvalue = 'decay(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 0 ) + ')';
\t\t\t\tbreak;
\t\t\tcase 'cheaper':
\t\t\t\tvalue = 'cheaper(' + level + ', ' + per + ')';
\t\t\t\tbreak;
\t\t\tcase 'decayMulti':
\t\t\t\treturn 'decaymulti(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 0 ) + ')';
\t\t\tcase 'double':
\t\t\t\tvalue = per + ' * ' + level + ' * pow(2, floor(' + level + ' / ' + number( 'every', 1 ) + '))';
\t\t\t\tbreak;
\t\t\tcase 'ceil':
\t\t\t\tvalue = per + ' * ceil((' + level + ' + ' + number( 'offset', 0 ) + ') / ' + number( 'every', 1 ) + ')';
\t\t\t\tbreak;
\t\t\tdefault:
\t\t\t\treturn null;
\t\t}
\t\tif ( data.form === 'multi' ) {
\t\t\treturn '1 + (' + value + ') / 100';
\t\t}
\t\tif ( data.form === 'up' ) {
\t\t\treturn 'ceil(' + value + ')';
\t\t}
\t\treturn value;
\t};
\t// Each fill in a row that names its level box (data-gt-level) becomes a formula
\t// field on it. A fill counted by something other than the level is left as text.
\tvar levelFills = function ( $content ) {
\t\t$content.find( '[data-gt-level] .gt-per' ).each( function () {
\t\t\tvar level = this.closest( '[data-gt-level]' ).getAttribute( 'data-gt-level' );
\t\t\tif ( !/^[a-zA-Z_][a-zA-Z0-9_]*$/.test( level ) || this.classList.contains( 'calculator-field' ) ||
\t\t\t\t( this.dataset.counter && this.dataset.counter !== 'level' ) ) {
\t\t\t\treturn;
\t\t\t}
\t\t\tvar formula = curveFormula( this.dataset, level );
\t\t\tif ( formula === null ) {
\t\t\t\treturn;
\t\t\t}
\t\t\tthis.dataset.calculatorNote = this.textContent;
\t\t\tthis.dataset.calculatorType = 'plain';
\t\t\tthis.dataset.calculatorFormula = formula;
\t\t\tif ( !this.dataset.calculatorFormat ) {
\t\t\t\tthis.dataset.calculatorFormat = 'game';
\t\t\t}
\t\t\tthis.classList.add( 'calculator-field' );
\t\t} );
\t};

\tvar setup = function ( $content ) {
\t\tlevelFills( $content );
"""


def patches() -> list[tuple[str, str]]:
    """Each addition as (text in the base, its replacement)."""
    return [
        (HEADER_AT, HEADER + HEADER_AT),
        (FUNCS_AT, FUNCS_AT + FUNCS),
        (EVAL_AT, EVAL + EVAL_AT),
        (FORMAT_OLD, FORMAT_NEW),
        (SETUP_OLD, SETUP_NEW),
    ]


def build(base: str) -> str:
    """The gadget: `base` with every addition, each matched exactly once."""
    for old, new in patches():
        if base.count(old) != 1:
            raise SystemExit(f"the base does not hold this exactly once:\n{old}")
        base = base.replace(old, new, 1)
    return base


def main() -> None:
    # A checkout may write the base with CRLF; the revision is LF.
    raw = BASE.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(raw).hexdigest()[:16] != BASE_SHA256:
        raise SystemExit(f"{BASE.name} is not revision 8138392")
    if "--patches" in sys.argv:
        print(json.dumps(patches()))
        return
    out = build(raw.decode("utf-8"))
    OUT.write_bytes(out.encode("utf-8"))
    print(OUT, len(out), hashlib.sha256(out.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
