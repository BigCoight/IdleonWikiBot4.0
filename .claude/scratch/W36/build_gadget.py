"""Build idleon.wiki's GameCalculator gadget with a bits format, on W28's build.

W28's `build_gadget.py` builds the gadget from mediawiki.org's revision 8138392
with the wiki's earlier additions; this script runs that build and adds the
`bits` format to its output, each an exact replacement that must match once.
The output is `.claude/context/state/mediawiki/Gadget-GameCalculator.js`,
which the maintainer installs as `MediaWiki:Gadget-GameCalculator.js`; the bot
never writes it.

    python .claude/scratch/W36/build_gadget.py            # writes the gadget
    python .claude/scratch/W36/build_gadget.py --check    # builds, compares, writes nothing

The addition (`context/decisions/gaming_w36.md`, answers 2 and 3):
`data-calculator-format="bits"` (and a cost line's `data-cost-format="bits"`)
writes an amount as the game writes bits: the colours from
`Module:BitDisplay/bits.json`, fetched once per page through the API as the
coins are; the figure floored on the game's ladder in the colour it is counted
in, then the colour's picture, the full amount on hover. `Module:BitDisplay`
draws the same from the same list.
"""

from __future__ import annotations

import hashlib
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W28 = HERE.parent / "W28" / "build_gadget.py"
OUT = HERE.parents[2] / ".claude" / "context" / "state" / "mediawiki" / "Gadget-GameCalculator.js"

HEADER_OLD = """ *  - coins reads its coins from Module:CoinDisplay/coins.json (the full number until it
 *    arrives) and writes a figure below one coin as the figure;
"""
HEADER_NEW = HEADER_OLD + """ *  - bits reads its colours from Module:BitDisplay/bits.json and writes an amount as the
 *    game writes bits: floored on its ladder, in the colour it is counted in;
"""

FORMAT_OLD = """\t\tif ( elm.dataset.calculatorFormat === 'coins' ) {
\t\t\tcoins( elm, res );
\t\t\treturn;
\t\t}
"""
FORMAT_NEW = FORMAT_OLD + """\t\t// idleon.wiki: "bits" writes an amount of Gaming bits as the game does.
\t\tif ( elm.dataset.calculatorFormat === 'bits' ) {
\t\t\tbits( elm, res );
\t\t\treturn;
\t\t}
"""

BITS_AT = "\tvar gameFormat = function ( elm, res ) {\n"
BITS = """\t// idleon.wiki: Gaming bits as the game writes them (NotateNumber with "Bits"). The
\t// colours are Module:BitDisplay/bits.json, the one list every bit price on the wiki
\t// reads (Module:BitDisplay reads it too); each has its picture's name and the power
\t// of ten one bit of it is worth. While the amount is above the next colour's worth
\t// it is divided by the step and counted in that colour. The figure is floored, not
\t// rounded: under 10,000 whole, then K, M, B, T and Q at three figures; the last
\t// colour writes 1e18 or more as 4.2e35, its exponent from the game's own logarithm
\t// (natural logarithm / 2.30259). The full amount is on hover. Fetched once per page
\t// through the API, as the coins are.
\tvar BITS = null;
\tvar bitsLoaded = $.getJSON( mw.config.get( 'wgScriptPath' ) + '/api.php', {
\t\taction: 'query', prop: 'revisions', rvprop: 'content', rvslots: 'main',
\t\ttitles: 'Module:BitDisplay/bits.json', format: 'json', formatversion: 2,
\t\tmaxage: 3600, smaxage: 3600
\t} ).then( function ( answer ) {
\t\tBITS = JSON.parse( answer.query.pages[ 0 ].revisions[ 0 ].slots.main.content );
\t} );
\t// Below each limit: the amount divided by `by`, floored to `places` decimals, and
\t// the suffix; divided in the game's order, so each figure floors where the game's does.
\tvar BIT_LADDER = [
\t\t[ 1e4, 1, 0, '' ], [ 1e5, 1e3, 1, 'K' ], [ 1e6, 1e3, 0, 'K' ],
\t\t[ 1e7, 1e6, 2, 'M' ], [ 1e8, 1e6, 1, 'M' ], [ 1e9, 1e6, 0, 'M' ],
\t\t[ 1e10, 1e9, 2, 'B' ], [ 1e11, 1e9, 1, 'B' ], [ 1e12, 1e9, 0, 'B' ],
\t\t[ 1e13, 1e12, 2, 'T' ], [ 1e14, 1e12, 1, 'T' ], [ 1e15, 1e12, 0, 'T' ],
\t\t[ 1e16, 1e15, 2, 'Q' ], [ 1e17, 1e15, 1, 'Q' ], [ 1e18, 1e15, 0, 'Q' ]
\t];
\tvar bitFigure = function ( value ) {
\t\tfor ( var i = 0; i < BIT_LADDER.length; i++ ) {
\t\t\tvar step = BIT_LADDER[ i ];
\t\t\tif ( value < step[ 0 ] ) {
\t\t\t\tvar scale = Math.pow( 10, step[ 2 ] );
\t\t\t\treturn Math.floor( value / ( step[ 1 ] / scale ) ) / scale + step[ 3 ];
\t\t\t}
\t\t}
\t\tvar power = Math.floor( Math.log( Math.max( value, 1 ) ) / 2.30259 );
\t\treturn Math.floor( value / Math.pow( 10, power ) * 100 ) / 100 + 'e' + power;
\t};
\t// The colour an amount is counted in and the amount in it.
\tvar bitColour = function ( value ) {
\t\tvar colour = 0;
\t\twhile ( colour < BITS.length - 1 ) {
\t\t\tvar step = Math.pow( 10, BITS[ colour + 1 ].power - BITS[ colour ].power );
\t\t\tif ( !( value > step ) ) {
\t\t\t\tbreak;
\t\t\t}
\t\t\tvalue = value / step;
\t\t\tcolour++;
\t\t}
\t\treturn [ colour, value ];
\t};
\tvar bits = function ( elm, res ) {
\t\tif ( !isFinite( res ) || res < 0 ) {
\t\t\telm.textContent = String( res );
\t\t\treturn;
\t\t}
\t\t// Before the list arrives: the full number, and the bits once it does, from
\t\t// the field's latest value (a field drawn at page load is drawn again).
\t\tif ( !BITS ) {
\t\t\telm.gtBitValue = res;
\t\t\telm.textContent = fullNumber( Math.floor( res ) );
\t\t\tbitsLoaded.then( function () {
\t\t\t\tbits( elm, elm.gtBitValue );
\t\t\t} );
\t\t\treturn;
\t\t}
\t\tvar counted = bitColour( res );
\t\tvar shown = bitFigure( counted[ 1 ] );
\t\tvar full = fullNumber( Math.floor( res ) );
\t\telm.textContent = '';
\t\tvar figure = document.createElement( 'span' );
\t\telm.appendChild( figure );
\t\thover( figure, shown, full !== shown ? full : '' );
\t\telm.appendChild( document.createTextNode( ' ' ) );
\t\telm.appendChild( picture( 'Gaming_Bits_-_' + BITS[ counted[ 0 ] ].name + '.png' ) );
\t};
"""


def patches() -> list[tuple[str, str]]:
    """Each addition as (text in W28's build, its replacement)."""
    return [(HEADER_OLD, HEADER_NEW), (FORMAT_OLD, FORMAT_NEW), (BITS_AT, BITS + BITS_AT)]


def w28():
    """W28's build script as a module."""
    spec = importlib.util.spec_from_file_location("w28_build_gadget", W28)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build() -> str:
    """W28's gadget, then every addition here, each matched exactly once."""
    earlier = w28()
    w25 = earlier.w25()
    raw = w25.BASE.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(raw).hexdigest()[:16] != w25.BASE_SHA256:
        raise SystemExit(f"{w25.BASE.name} is not revision 8138392")
    out = earlier.build(raw.decode("utf-8"))
    if out != OUT.read_bytes().decode("utf-8").replace("\r\n", "\n") and "bits( elm, res )" not in OUT.read_text(
            encoding="utf-8"):
        raise SystemExit(f"W28's build is not {OUT.name} as it stands: the state file moved")
    for old, new in patches():
        if out.count(old) != 1:
            raise SystemExit(f"W28's build does not hold this exactly once:\n{old}")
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
