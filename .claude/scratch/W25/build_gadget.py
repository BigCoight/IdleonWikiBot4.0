"""Build idleon.wiki's GameCalculator gadget: mediawiki.org's script plus the wiki's additions.

The base is `MediaWiki:Gadget-Global-Calculator.js` revision 8138392
(mediawiki.org, CC BY-SA 3.0/4.0, by Bawolff), kept beside this file. Each
addition is an exact replacement that must match once, so a changed base
stops the build instead of being patched blind. The output is
`.claude/context/state/mediawiki/Gadget-GameCalculator.js`, which the maintainer installs as
`MediaWiki:Gadget-GameCalculator.js`; the bot never writes it.

The gadget runs beside the wiki's `Calculator` gadget (mediawiki.org's script,
unchanged): every class, id and CSS variable the script owns is renamed
(`calculator-field` to `gtc-field`, `calculator-container` to
`gtc-container`, ...), so each script sees only its own fields.
`Template:GameCalculator` writes this gadget's fields.

    python .claude/scratch/W25/build_gadget.py            # writes the gadget
    python .claude/scratch/W25/build_gadget.py --patches  # prints the replacements as JSON

The additions (decisions 1, 4, 6 in `context/decisions/calculators_w25.md`):

- The game's formula kinds as formula functions, as `MediaWiki:Common.js`'s
  `lavaFunc` writes them: `add`, `decay`, `decaymulti`, `adddecay`,
  `intervaladd`, `bigbase`, `reduce`, each `(level, x1, x2)`, and `cheaper`
  (`100 * (1 - 1 / (1 + x1 * level / 100))`, the game's "X% cheaper").
- `data-calculator-format`: `game` writes a number as `{{Numdisplay}}` does
  (Module:NumberFormater's ladder), `full` with thousands separators. Its
  hover is the wiki's own (Extension:SimpleTooltip): the fill's formula and,
  where the ladder rounded, the full figure.
- A per-level fill (`<span class="gt-per" data-kind ...>` from
  Module:PerLevel) inside a row naming its level box (`data-gt-level="lvl5"`)
  becomes a formula field reading that box. Before a level is typed it keeps
  its notation, and an emptied box brings the notation back.
- That level box holds whole levels from its min (0 unless the page sets one)
  to its max (the game's, where it has one); a level outside them is clamped.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE / "Global-Calculator-8138392.js"
BASE_SHA256 = "db346e8487127f39"
OUT = HERE.parents[2] / ".claude" / "context" / "state" / "mediawiki" / "Gadget-GameCalculator.js"

HEADER_AT = "(function () {\n"
HEADER = """/*
 * idleon.wiki's GameCalculator gadget: mediawiki.org's MediaWiki:Gadget-Global-Calculator.js
 * (revision 8138392, by Bawolff, CC BY-SA 3.0/4.0) with the wiki's additions, each
 * marked "idleon.wiki". It runs beside the Calculator gadget: its classes and ids
 * are gtc-field, gtc-container, ... (Template:GameCalculator writes them), so each
 * script sees only its own fields. Built by IdleonWikiBot's .claude/scratch/W25/build_gadget.py;
 * a change goes there, not here.
 *
 * Additions:
 *  - the game's formula kinds as formula functions: add, decay, decaymulti, adddecay,
 *    intervaladd, bigbase, reduce, each (level, x1, x2), as MediaWiki:Common.js's lavaFunc,
 *    and cheaper (level, x1): the game's "X% cheaper", 100 x (1 - 1 / (1 + x1 x level / 100));
 *  - data-calculator-format: "game" writes a number as {{Numdisplay}} does, "full" with
 *    thousands separators; the wiki's hover (SimpleTooltip) holds the formula and full figure;
 *  - a per-level fill (span.gt-per from Module:PerLevel) in a row naming its level box
 *    (data-gt-level) becomes a formula field reading that box, and the box keeps to
 *    whole levels within its min and max.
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
\t\tcheaper: function ( l, x1 ) { return 100 * ( 1 - 1 / ( 1 + x1 * l / 100 ) ); },
\t\t// The rest of lavaFunc's kinds, so any kind an editor writes has its function:
\t\t// the *lower kinds are the gain from one more level.
\t\tspecial1: function ( l, x1, x2 ) { return 100 - ( l * x1 ) / ( l + x2 ); },
\t\taddlower: function ( l, x1, x2 ) { return x1 + x2 * ( l + 1 ); },
\t\tdecaylower: function ( l, x1, x2 ) { return x1 * ( l + 1 ) / ( l + 1 + x2 ) - x1 * l / ( l + x2 ); },
\t\tdecaymultilower: function ( l, x1, x2 ) { return x1 * ( l + 1 ) / ( l + 1 + x2 ) - x1 * l / ( l + x2 ); },
\t\tbigbaselower: function ( l, x1, x2 ) { return x2; },
\t\tintervaladdlower: function ( l, x1, x2 ) {
\t\t\treturn Math.max( Math.floor( ( l + 1 ) / x2 ), 0 ) - Math.max( Math.floor( l / x2 ), 0 );
\t\t},
\t\treducelower: function ( l, x1, x2 ) { return x1 - x2 * ( l + 1 ); },
\t\tptsspentonguildbonus: function ( l, x1, x2 ) {
\t\t\treturn ( ( x1 + x2 ) / x2 + 0.5 * ( l - 1 ) ) / ( x1 / x2 ) * l * x1 - x2 * l;
\t\t},
\t\t// The percent of its most a decay or decayMulti bonus reaches at a level, and
\t\t// the level that reaches a percent (999999 for 100 or more), as Common.js's
\t\t// stamp and bubble calculators had them; addDecay's pair likewise.
\t\tdecaypct: function ( l, x1, x2 ) { return l <= 0 ? 0 : Math.min( 100, l / ( l + x2 ) * 100 ); },
\t\tdecaylevel: function ( p, x1, x2 ) {
\t\t\tif ( p <= 0 ) {
\t\t\t\treturn 0;
\t\t\t}
\t\t\tif ( p >= 100 ) {
\t\t\t\treturn 999999;
\t\t\t}
\t\t\t// In Common.js's order, so a level on a .5 boundary rounds as it did there.
\t\t\tvar target = x1 * ( p / 100 );
\t\t\treturn target >= x1 ? 999999 : Math.round( ( target * x2 ) / ( x1 - target ) );
\t\t},
\t\tdecaymultilevel: function ( p, x1, x2 ) {
\t\t\tif ( p <= 0 ) {
\t\t\t\treturn 0;
\t\t\t}
\t\t\tif ( p >= 100 ) {
\t\t\t\treturn 999999;
\t\t\t}
\t\t\tvar most = 1 + x1;
\t\t\tvar bonus = ( 1 + ( most - 1 ) * ( p / 100 ) ) - 1;
\t\t\treturn bonus >= x1 ? 999999 : Math.round( ( bonus * x2 ) / ( x1 - bonus ) );
\t\t},
\t\tadddecaypct: function ( l, x1 ) {
\t\t\treturn l <= 0 ? 0 : Math.min( 100, gameFuncs.adddecay( l, x1 ) / ( x1 * 100000 ) * 100 );
\t\t},
\t\tadddecaylevel: function ( p, x1 ) {
\t\t\tif ( p <= 0 ) {
\t\t\t\treturn 0;
\t\t\t}
\t\t\tif ( p >= 100 ) {
\t\t\t\treturn 999999;
\t\t\t}
\t\t\tvar target = ( x1 * 100000 ) * ( p / 100 );
\t\t\tif ( target <= x1 * 50000 ) {
\t\t\t\treturn Math.round( target / x1 );
\t\t\t}
\t\t\tvar diff = target - x1 * 50000, coef = x1 * 50000;
\t\t\treturn Math.round( ( -coef * 50000 - diff * 100000 ) / ( diff - coef ) );
\t\t},
\t\tlavalog: function ( x ) { return Math.log( Math.max( x, 1 ) ) / 2.303; },
\t\t// A golden food's bonus for a stack, and the smallest stack reaching a target.
\t\tgoldfood: function ( amount, stack ) {
\t\t\tvar log = gameFuncs.lavalog( 1 + stack );
\t\t\treturn Math.round( ( amount * 0.05 * log * ( 1 + log / 2.14 ) + Number.EPSILON ) * 100 ) / 100;
\t\t},
\t\tgoldfoodstack: function ( amount, target ) {
\t\t\tfor ( var stack = 1; stack <= 10000; stack++ ) {
\t\t\t\tif ( gameFuncs.goldfood( amount, stack ) >= target ) {
\t\t\t\t\treturn stack;
\t\t\t\t}
\t\t\t}
\t\t\treturn 0;
\t\t},
\t\t// A bubble's cost in one material (type 1 liquids, 2 bits, else materials),
\t\t// with the cauldron's eight cost settings, as Common.js's calcBubbleMatCost.
\t\tbubblecost: function ( l, base, type, number, cauld, costBubble, costVial, bargain, multClass, shopBargain, riftMastery, smrt ) {
\t\t\tvar shop = Math.max( 0.1, Math.pow( 0.75, shopBargain ) );
\t\t\tif ( type === 1 ) {
\t\t\t\treturn base + Math.floor( l / 20 );
\t\t\t}
\t\t\tif ( type === 2 ) {
\t\t\t\treturn base * Math.pow( 2, l ) * shop * ( 1 - 0.1 * smrt );
\t\t\t}
\t\t\tvar first = number > 15 ?
\t\t\t\tbase * Math.pow( 1.37 - ( 0.28 * l ) / ( 60 + l ), l ) :
\t\t\t\tbase * Math.pow( 1.35 - ( 0.3 * l ) / ( 50 + l ), l );
\t\t\tvar cauldBoost = Math.max( 0.1, 1 - ( Math.round( 10 * gameFuncs.decay( cauld, 90, 100 ) ) / 10 ) / 100 );
\t\t\tvar bubbleBoost = Math.max( 0.05, 1 - ( gameFuncs.decay( costBubble, 40, 70 ) +
\t\t\t\tgameFuncs.add( costVial, 1, 0 ) * ( 1 + 0.02 * riftMastery ) ) / 100 );
\t\t\tvar bargainBoost = Math.max( 0.05, 1 - ( gameFuncs.decay( bargain, 40, 12 ) / 100 ) *
\t\t\t\tgameFuncs.decaymulti( multClass, 2, 50 ) );
\t\t\treturn Math.min( 1000000000, Math.round( first * cauldBoost * bargainBoost * bubbleBoost * shop * ( 1 - 0.1 * smrt ) ) );
\t\t},
\t\t// The atoms a bubble's first material cost buys out, from 1e8; NaN below.
\t\tatomcost: function ( cost, number ) {
\t\t\treturn cost >= 1e8 ? Math.floor( ( cost / 1e9 ) * number * Math.pow( 1.04, number - 1 ) * 100 ) : NaN;
\t\t},
\t\t// A stamp's gold cost and its material cost at a level.
\t\tstampgold: function ( l, i4, i8, i9 ) {
\t\t\treturn i8 * Math.pow( i9 - ( l / ( l + 5 * i4 ) ) * 0.25, l * ( 10 / i4 ) );
\t\t},
\t\tstampmaterial: function ( l, i4, i6, i7 ) {
\t\t\treturn i6 * Math.pow( i7, Math.pow( Math.round( l / i4 ) - 1, 0.8 ) );
\t\t},
\t\t// A prayer's cost at a level (royal: The Royal Sampler's own factors).
\t\tprayercost: function ( l, mult, id, royal ) {
\t\t\tif ( l < 6 ) {
\t\t\t\treturn Math.round( mult * ( 1 + ( 4 + id / 25 ) * l ) );
\t\t\t}
\t\t\treturn Math.round( Math.min( 2000000000, mult * ( 1 + ( ( royal ? 2 : 1 ) + id / 25 ) * l ) * Math.pow( royal ? 1.3 : 1.12, l - 5 ) ) );
\t\t},
\t\tstatuecost: function ( l ) { return Math.round( Math.pow( l, 1.17 ) * Math.pow( 1.35, l / 10 ) + 1 ); },
\t\t// A guild bonus's total cost to a level: the sum of base + i x step, i < level.
\t\tguildtotal: function ( base, l, step ) { return l <= 0 ? 0 : l * base + step * l * ( l - 1 ) / 2; },
\t\t// The crop a Farm Market upgrade is paid in at a level (first: the Land Plots row).
\t\tcrop: function ( l, id, step, first ) {
\t\t\treturn Math.floor( id + step * ( first ? l + 2 * Math.floor( l / 3 ) + Math.floor( l / 4 ) : l ) );
\t\t}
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
\t\t\t} else if ( elm.dataset.calculatorFormat ) {
\t\t\t\t// idleon.wiki: a formatted field with no value shows its NaN text, or nothing.
\t\t\t\tif ( typeof res === 'number' && !isNaN( res ) ) {
\t\t\t\t\tgameFormat( elm, res );
\t\t\t\t} else {
\t\t\t\t\telm.textContent = elm.dataset.calculatorNanText || '';
\t\t\t\t}
\t\t\t} else {
\t\t\t\telm.textContent = format( res, elm.dataset, mappingOut );
\t\t\t}
\t\t\t// idleon.wiki: data-calculator-suffix follows a value, and only a value.
\t\t\tif ( elm.dataset.calculatorSuffix && typeof res === 'number' && !isNaN( res ) ) {
\t\t\t\telm.appendChild( document.createTextNode( elm.dataset.calculatorSuffix ) );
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
\t// A value with the wiki's hover (Extension:SimpleTooltip, as {{Numdisplay}} draws
\t// it): one span.simple-tooltip per field, its tooltip made once and its text
\t// replaced after. The extension binds tooltips at page load only, so the gadget
\t// binds its own with the extension's options. The hover is set as text, never
\t// as markup. Until the extension has loaded, the span's title holds the same text.
\tvar hover = function ( elm, shown, text ) {
\t\tvar tip = elm.firstElementChild;
\t\tif ( !tip || !tip.classList.contains( 'simple-tooltip' ) ) {
\t\t\tif ( !text ) {
\t\t\t\telm.textContent = shown;
\t\t\t\treturn;
\t\t\t}
\t\t\telm.textContent = '';
\t\t\ttip = document.createElement( 'span' );
\t\t\ttip.className = 'simple-tooltip simple-tooltip-inline';
\t\t\telm.appendChild( tip );
\t\t}
\t\ttip.textContent = shown;
\t\tif ( tip.getAttribute( 'data-calculator-hover' ) === text ) {
\t\t\treturn;
\t\t}
\t\ttip.setAttribute( 'data-calculator-hover', text );
\t\tif ( !$( tip ).hasClass( 'tooltipstered' ) ) {
\t\t\ttip.title = text;
\t\t}
\t\tmw.loader.using( 'ext.SimpleTooltip' ).then( function () {
\t\t\tvar content = $( '<span>' ).text( tip.getAttribute( 'data-calculator-hover' ) );
\t\t\ttip.removeAttribute( 'title' );
\t\t\tif ( $( tip ).hasClass( 'tooltipstered' ) ) {
\t\t\t\t$( tip ).tooltipster( 'content', content );
\t\t\t} else {
\t\t\t\t$( tip ).tooltipster( $.extend( {}, mw.libs.SimpleTooltip.defaultOptions, { content: content } ) );
\t\t\t}
\t\t} );
\t};
\t// A field's value in its format. The hover holds the fill's formula and, where
\t// the ladder rounded, the full figure: "5 per level = 7,500".
\t// A file by name, as the wiki serves it.
\tvar picture = function ( name, size ) {
\t\tvar img = document.createElement( 'img' );
\t\timg.src = mw.config.get( 'wgArticlePath' ).replace( '$1', 'Special:FilePath/' + encodeURIComponent( name ) );
\t\timg.alt = name;
\t\tif ( size ) {
\t\t\timg.width = Number( size );
\t\t}
\t\treturn img;
\t};
\t// Coins as the game draws them, from Polarity down to Copper, as Common.js's
\t// coindisplay: each coin is a hundred of the one below.
\tvar COINS = [ 'Copper', 'Silver', 'Gold', 'Platinum', 'Dementia', 'Void', 'Lustre', 'Starfire', 'Dreadlo',
\t\t'Godshard', 'Sunder', 'Tydal', 'Marbiglass', 'Orberal', 'Eclipse', 'Neuro', 'Isometric', 'Cyber', 'Synthesis',
\t\t'Polarity' ];
\tvar coins = function ( elm, res ) {
\t\tvar n = Math.floor( res );
\t\telm.textContent = '';
\t\tfor ( var i = 38; i >= 0; i -= 2 ) {
\t\t\tvar expo = Math.pow( 10, i );
\t\t\tif ( n > expo ) {
\t\t\t\telm.appendChild( picture( COINS[i / 2] + '_Coin.png' ) );
\t\t\t\telm.appendChild( document.createTextNode( Math.floor( n / expo ) + ' ' ) );
\t\t\t\tn = n % expo;
\t\t\t}
\t\t}
\t\telm.title = fullNumber( Math.floor( res ) );
\t};
\tvar gameFormat = function ( elm, res ) {
\t\tif ( elm.dataset.calculatorFormat === 'coins' ) {
\t\t\tcoins( elm, res );
\t\t\treturn;
\t\t}
\t\tif ( elm.dataset.calculatorFormat === 'picture' ) {
\t\t\t// data-calculator-picture names the file, $1 standing for the value.
\t\t\telm.textContent = '';
\t\t\telm.appendChild( picture( ( elm.dataset.calculatorPicture || '$1' ).replace( '$1', String( Math.floor( res ) ) ),
\t\t\t\telm.dataset.calculatorPictureSize ) );
\t\t\treturn;
\t\t}
\t\tvar shown = elm.dataset.calculatorFormat === 'full' ? fullNumber( res ) : gameNumber( res );
\t\tvar note = ( elm.dataset.calculatorNote || '' ).replace( /^\\{/, '' ).replace( /\\}$/, '' );
\t\tvar full = Math.abs( res ) >= 1000 ? fullNumber( Math.round( res ) ) : shown;
\t\thover( elm, shown, full !== shown ? ( note ? note + ' = ' : '' ) + full : note );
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
\t\t\t\tvalue = number( 'base', 0 ) + ' + decay(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 0 ) + ')';
\t\t\t\tbreak;
\t\t\tcase 'power':
\t\t\t\tvalue = 'pow(' + per + ', ' + level + ')';
\t\t\t\tbreak;
\t\t\tcase 'cheaper':
\t\t\t\tvalue = 'cheaper(' + level + ', ' + per + ')';
\t\t\t\tbreak;
\t\t\tcase 'decayMulti':
\t\t\t\treturn number( 'base', 0 ) + ' + decaymulti(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 0 ) + ')';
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
\t// A fill outside every row and every Module:GameTable block gets a level box of
\t// its own, placed before it; a fill in a table waits for its row's box.
\tvar ownBoxes = 0;
\tvar boxOfItsOwn = function ( $content ) {
\t\t$content.find( '.gt-per' ).each( function () {
\t\t\tif ( this.closest( '[data-gt-level], .gt-table, .gt-up, .gt-ncards, .gt-cards' ) ||
\t\t\t\tthis.classList.contains( 'calculator-field' ) || this.dataset.gtBox ) {
\t\t\t\treturn;
\t\t\t}
\t\t\townBoxes++;
\t\t\tvar name = 'lvlfill' + ownBoxes;
\t\t\tvar box = document.createElement( 'span' );
\t\t\tbox.className = 'calculator-field';
\t\t\tbox.id = 'calculator-field-' + name;
\t\t\tbox.dataset.calculatorType = 'number';
\t\t\tbox.dataset.calculatorPlaceholder = 'Level';
\t\t\tbox.dataset.calculatorSize = '5';
\t\t\tvar holder = document.createElement( 'span' );
\t\t\tholder.setAttribute( 'data-gt-level', name );
\t\t\tthis.parentNode.insertBefore( holder, this );
\t\t\tholder.appendChild( box );
\t\t\tholder.appendChild( document.createTextNode( ' ' ) );
\t\t\tholder.appendChild( this );
\t\t\tthis.dataset.gtBox = name;
\t\t} );
\t};
\tvar levelFills = function ( $content ) {
\t\tboxOfItsOwn( $content );
\t\t// The row's level box: whole levels from 0 unless the page says otherwise,
\t\t// held to its limits by clampLevel.
\t\t$content.find( '[data-gt-level]' ).each( function () {
\t\t\tvar level = this.getAttribute( 'data-gt-level' );
\t\t\tvar box = /^[a-zA-Z_][a-zA-Z0-9_]*$/.test( level ) && this.querySelector( '#calculator-field-' + level );
\t\t\tif ( !box || !box.classList.contains( 'calculator-field' ) ) {
\t\t\t\treturn;
\t\t\t}
\t\t\tbox.classList.add( 'calculator-level' );
\t\t\tif ( !box.dataset.calculatorMin ) {
\t\t\t\tbox.dataset.calculatorMin = '0';
\t\t\t}
\t\t\tif ( !box.dataset.calculatorStep ) {
\t\t\t\tbox.dataset.calculatorStep = '1';
\t\t\t}
\t\t} );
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

\t// A level box keeps to whole levels within its min and max, as the game does: a
\t// typed 80 where the max is 50 reads 50, and the row computes there.
\tvar clampLevel = function ( input ) {
\t\tif ( !input.classList || !input.classList.contains( 'calculator-level' ) || input.value === '' ) {
\t\t\treturn;
\t\t}
\t\tvar value = Number( input.value );
\t\tif ( isNaN( value ) ) {
\t\t\treturn;
\t\t}
\t\tvar low = input.min === '' ? 0 : Number( input.min );
\t\tvar high = input.max === '' ? Infinity : Number( input.max );
\t\tvar kept = Math.min( high, Math.max( low, Math.floor( value ) ) );
\t\tif ( kept !== value ) {
\t\t\tinput.value = String( kept );
\t\t}
\t};

\t// idleon.wiki: page fields. Every field outside a gtc-container is the page's;
\t// a name a scope does not define is read from them, and a change to one
\t// refreshes every scope that reads it (a cauldron page's settings box).
\tvar pageScope = null, scopes = [];
\tvar refreshReaders = function ( name ) {
\t\tfor ( var i = 0; i < scopes.length; i++ ) {
\t\t\tvar scope = scopes[i];
\t\t\tif ( scope.backlinks && scope.backlinks[name] ) {
\t\t\t\tscope.inProgressRefresh = Object.create( null );
\t\t\t\tscope.refresh( scope.backlinks[name] );
\t\t\t\tscope.inProgressRefresh = undefined;
\t\t\t}
\t\t}
\t};

\tvar setup = function ( $content ) {
\t\tlevelFills( $content );
\t\tscopes = [];
"""

IDENT_OLD = """\t\t\telm = elmList[ast.value];
\t\t\tif ( elm === undefined ) {
\t\t\t\tconsole.log( "Calculator: Reference to '" + ast.value + "' but there is no field by that name" );"""
IDENT_NEW = """\t\t\telm = elmList[ast.value];
\t\t\t// idleon.wiki: a name this scope does not define is read from the page fields.
\t\t\tif ( elm === undefined && pageScope && pageScope !== this && pageScope.elmList[ast.value] !== undefined ) {
\t\t\t\treturn pageScope.evaluate( ast );
\t\t\t}
\t\t\tif ( elm === undefined ) {
\t\t\t\tconsole.log( "Calculator: Reference to '" + ast.value + "' but there is no field by that name" );"""

SCOPES_OLD = """\t\t\tvar calc = new CalculatorWidgets( Array.from( containers[i].getElementsByClassName( 'calculator-field' ) ), containers[i] );
\t\t}
\t\t// Anything not in a container is scoped to the page.
\t\tvar elms = Array.from( $content.find( '.calculator-field' ) );
\t\tnew CalculatorWidgets( elms, $content[0] );"""
SCOPES_NEW = """\t\t\tvar calc = new CalculatorWidgets( Array.from( containers[i].getElementsByClassName( 'calculator-field' ) ), containers[i] );
\t\t\tscopes.push( calc );
\t\t}
\t\t// Anything not in a container is scoped to the page.
\t\tvar elms = Array.from( $content.find( '.calculator-field' ) );
\t\tpageScope = new CalculatorWidgets( elms, $content[0] );"""

READERS_OLD = """\t\tthis.refresh( itemsToRefresh.flat() );
\t\tthis.inProgressRefresh = undefined;
\t\tunsetBusy();
\t};"""
READERS_NEW = """\t\tthis.refresh( itemsToRefresh.flat() );
\t\tthis.inProgressRefresh = undefined;
\t\tunsetBusy();
\t\t// idleon.wiki: a page field's change reaches every scope that reads it.
\t\tif ( this === pageScope ) {
\t\t\trefreshReaders( itemId );
\t\t}
\t};"""

CHANGE_OLD = "\tCalculatorWidgets.prototype.changeHandler = function(e) {\n"
CHANGE_NEW = """\tCalculatorWidgets.prototype.changeHandler = function(e) {
\t\t// idleon.wiki: a level box keeps to its limits and to whole levels.
\t\tclampLevel( e.target );
"""


MARK_DEF_AT = "\tCalculatorWidgets.prototype.processMapping = function ( mappingText, itemId ) {\n"
MARK_DEF = """\t// idleon.wiki: every box the gadget makes follows the skin: a typed box or a list
\t// takes the chip's surface, border and radius and the text's font and colour; a
\t// tick box, a choice or a slider takes the accent colour. A page's own style on a
\t// field (a width, a weight) still wins.
\tvar THEME = 'input.gtc-field-live[type=number],input.gtc-field-live[type=text],select.gtc-field-live{' +
\t\t'box-sizing:border-box;font:inherit;color:inherit;background-color:var(--base-1);' +
\t\t'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 8px;line-height:1.4;max-width:100%}' +
\t\t'input.gtc-field-live:focus,select.gtc-field-live:focus{outline:none;border-color:var(--accent-1)}' +
\t\t'input.gtc-field-live::placeholder{color:inherit;opacity:0.5}' +
\t\t'input.gtc-field-live[type=checkbox],input.gtc-field-live[type=radio],input.gtc-field-live[type=range]' +
\t\t'{accent-color:var(--accent-1)}';
\tvar theme = document.createElement( 'style' );
\ttheme.textContent = THEME;
\tdocument.head.appendChild( theme );
\t// idleon.wiki: a box the reader types into (number or text) carries the calculator
\t// mark: a small calculator drawn inside the box at its left, in the box's own text
\t// colour so it follows the skin. The box gains the mark's room on its left; a box
\t// given a width as a whole (border-box) grows by that room, so its digits keep
\t// theirs; a box at its natural width takes the room outside it. The box and its
\t// mark sit in a label, never a span: the site's `.tooltip > span` rules hide and
\t// move a tooltip's span children, and a box can be one.
\tvar MARK = '<svg viewBox="0 0 16 16" width="100%" height="100%" aria-hidden="true" focusable="false"' +
\t\t' fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">' +
\t\t'<rect x="3" y="1.5" width="10" height="13" rx="2"/><rect x="5.2" y="3.6" width="5.6" height="2.6" rx=".6"/>' +
\t\t'<g fill="currentColor" stroke="none"><circle cx="6.2" cy="9" r=".9"/><circle cx="9.8" cy="9" r=".9"/>' +
\t\t'<circle cx="6.2" cy="12" r=".9"/><circle cx="9.8" cy="12" r=".9"/></g></svg>';
\tvar calcMark = function ( elm, input ) {
\t\tvar holder = document.createElement( 'label' );
\t\tholder.className = 'gtc-mark';
\t\tholder.style.cssText = 'position:relative;display:inline-block;max-width:100%;margin:0;padding:0;' +
\t\t\t'font:inherit;cursor:auto';
\t\tvar mark = document.createElement( 'span' );
\t\tmark.className = 'gtc-mark-icon';
\t\tmark.innerHTML = MARK;
\t\telm.replaceWith( holder );
\t\tholder.appendChild( mark );
\t\tholder.appendChild( input );
\t\tvar style = getComputedStyle( input );
\t\tvar size = Math.round( parseFloat( style.fontSize ) || 13 );
\t\tvar left = parseFloat( style.borderLeftWidth ) || 0;
\t\tvar room = size + 10 - ( parseFloat( style.paddingLeft ) || 0 );
\t\tmark.style.cssText = 'position:absolute;top:50%;display:flex;pointer-events:none;opacity:0.6;' +
\t\t\t'left:' + ( left + 6 ) + 'px;width:' + size + 'px;height:' + size + 'px;margin-top:' + ( -size / 2 ) + 'px;' +
\t\t\t'color:' + style.color;
\t\tif ( room <= 0 ) {
\t\t\treturn;
\t\t}
\t\tif ( style.boxSizing === 'border-box' && input.style.width ) {
\t\t\tinput.style.width = 'calc(' + input.style.width + ' + ' + room + 'px)';
\t\t}
\t\tinput.style.paddingLeft = ( size + 10 ) + 'px';
\t};
\t// idleon.wiki: a box given a width (a level box, a sized field) is drawn for its
\t// digits: data-calculator-size, else as many as its max has, else 3. Typed past
\t// them it widens a digit at a time, up to GROW_TO digits; past that it scrolls.
\tvar GROW_TO = 6;
\tvar growWithDigits = function ( elm, input ) {
\t\tif ( !input.style.width ) {
\t\t\treturn;
\t\t}
\t\tvar max = parseInt( elm.dataset.calculatorMax || '', 10 );
\t\tvar digits = parseInt( elm.dataset.calculatorSize || '', 10 ) ||
\t\t\tMath.max( 2, isNaN( max ) ? 3 : String( Math.abs( max ) ).length );
\t\tvar cap = Math.max( GROW_TO, digits );
\t\tvar width = input.style.width;
\t\tvar fit = function () {
\t\t\tvar extra = Math.min( input.value.length, cap ) - digits;
\t\t\tinput.style.width = extra > 0 ? 'calc(' + width + ' + ' + extra + 'ch)' : width;
\t\t};
\t\tinput.addEventListener( 'input', fit );
\t\tfit();
\t};

"""

MARK_OLD = "\t\t\t\tinput.id = id;\n\t\t\t\telm.replaceWith( input );\n"
MARK_NEW = """\t\t\t\tinput.id = id;
\t\t\t\tif ( type === 'number' || type === 'text' ) {
\t\t\t\t\tcalcMark( elm, input );
\t\t\t\t\tgrowWithDigits( elm, input );
\t\t\t\t} else {
\t\t\t\t\telm.replaceWith( input );
\t\t\t\t}
"""

SIZE_OLD = "\t\t\t\t\tinput.style.width = type === 'number' ? \"calc( \" + size + 'ch' + ' + 20px)': size + 'ch';\n"
SIZE_NEW = """\t\t\t\t\t// idleon.wiki: the theme draws boxes border-box, so a sized box also holds its
\t\t\t\t\t// padding and border (18px).
\t\t\t\t\tinput.style.width = 'calc(' + size + 'ch + ' + ( type === 'number' ? 38 : 18 ) + 'px)';
"""


def patches() -> list[tuple[str, str]]:
    """Each addition as (text in the base, its replacement)."""
    return [
        (HEADER_AT, HEADER + HEADER_AT),
        (FUNCS_AT, FUNCS_AT + FUNCS),
        (EVAL_AT, EVAL + EVAL_AT),
        (FORMAT_OLD, FORMAT_NEW),
        (SETUP_OLD, SETUP_NEW),
        (CHANGE_OLD, CHANGE_NEW),
        (IDENT_OLD, IDENT_NEW),
        (SCOPES_OLD, SCOPES_NEW),
        (READERS_OLD, READERS_NEW),
        (MARK_DEF_AT, MARK_DEF + MARK_DEF_AT),
        (MARK_OLD, MARK_NEW),
        (SIZE_OLD, SIZE_NEW),
    ]


#: The names the script owns, renamed so it runs beside the Calculator gadget.
#: The `data-calculator-*` attributes keep their names: a script reads them only
#: on fields it owns.
RENAMES = [
    ("calculator-field", "gtc-field"),
    ("calculator-container", "gtc-container"),
    ("calculator-button-", "gtc-button-"),
    ("calcdisambig-", "gtcdisambig-"),
    ("calcgadget-", "gtcgadget-"),
    ("'--calculator-'", "'--gtc-'"),
]


def build(base: str) -> str:
    """The gadget: `base` with every addition, each matched exactly once, then renamed."""
    for old, new in patches():
        if base.count(old) != 1:
            raise SystemExit(f"the base does not hold this exactly once:\n{old}")
        base = base.replace(old, new, 1)
    header, _, body = base.partition("*/")
    for old, new in RENAMES:
        if old not in body:
            raise SystemExit(f"nothing to rename: {old}")
        body = body.replace(old, new)
    # The header names the Calculator gadget's classes on purpose; the code may not.
    for old, _new in RENAMES[:2]:
        if old in body:
            raise SystemExit(f"a Calculator name survived the rename: {old}")
    return header + "*/" + body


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
