/**
 * On-Wiki calculator script. See [[Template:Calculator]]. Created by [[User:Bawolff]]
 * License: Creative Commons Attribution-ShareAlike 3.0 and 4.0 International Public License
 * Canonical source: https://mdwiki.org/wiki/MediaWiki:Gadget-calculator.js
 *
 * This script is designed with security in mind. Possible security risks:
 *  * Having a formula that executes JS
 *  ** To prevent this we do not use eval(). Instead we parse the formula with our own parser into an abstract tree that we evaluate by walking through it
 *  * Form submission & DOM clobbering - we prefix the name (and id) attribute of all fields to prevent conflicts
 *  * Style injection - we take the style attribute from an existing element that was sanitized by MW. We do not take style from a data attribute.
 *  * Client-side DoS - Formulas aren't evaluated without user interaction. Formulas have a max length. Max number of widgets per page. Ultimately, easy to revert slow formulas just like any other vandalism.
 *  * Prototype pollution - We use objects with null prototypes and also reject fields named __proto__ just in case.
 *
 * Essentially the code works by replacing certain <span> tags with <input>, parsing a custom formula language, setting up a dependency graph based on identifiers, and re-evaluating formulas on change.
 */
/*
 * idleon.wiki's GameCalculator gadget: mediawiki.org's MediaWiki:Gadget-Global-Calculator.js
 * (revision 8138392, by Bawolff, CC BY-SA 3.0/4.0) with the wiki's additions, each
 * marked "idleon.wiki". It runs beside the Calculator gadget: its classes and ids
 * are gtc-field, gtc-container, ... (Template:GameCalculator writes them), so each
 * script sees only its own fields.
 *
 * Additions:
 *  - the game's formula kinds as formula functions: add, decay, decaymulti, adddecay,
 *    intervaladd, bigbase, reduce, each (level, x1, x2), as MediaWiki:Common.js's lavaFunc,
 *    and cheaper (level, x1): the game's "X% cheaper", 100 x (1 - 1 / (1 + x1 x level / 100));
 *  - data-calculator-format: "game" writes a number as {{Numdisplay}} does, "full" with
 *    thousands separators; the wiki's hover (SimpleTooltip) holds the formula and full figure;
 *  - a per-level fill (span.gt-per from Module:PerLevel) in a row naming its level box
 *    (data-gt-level) becomes a formula field reading that box, and the box keeps to
 *    whole levels within its min and max;
 *  - atlevel(level, expr) and sumlevels(from, to, expr): expr with L bound to a level,
 *    and summed over whole levels from `from` to `to` - 1 (the bot's cost formulas);
 *  - a cost line (span.gt-calc-cost from Module:GameTable's costs) in a row naming its level
 *    box becomes the next level's cost, the cost spent to reach the level, or the cost
 *    from it to the max; its block shows the row's own text until a level is typed;
 *  - data-calculator-format "pick" writes the entry of data-calculator-choices at the
 *    value's index;
 *  - a value that is no number writes data-calculator-nan-text where the field has one
 *    (a Gambit bonus below the points it needs: "locked");
 *  - a scope holds up to 2,000 fields (mediawiki.org's script: 200);
 *  - coins reads its coins from Module:CoinDisplay/coins.json (the full number until it
 *    arrives) and writes a figure below one coin as the figure;
 *  - bits reads its colours from Module:BitDisplay/bits.json and writes an amount as the
 *    game writes bits: floored on its ladder, in the colour it is counted in;
 *  - a fill of kind intervalAdd computes as intervaladd(level, x1, x2), a fill of kind
 *    addRising (the game's add with an x2) as x1 * level + x2 * level * (level + 1) / 2,
 *    a fill of kind charm as a Sneaking charm's stat, min(x1 + x2 L / (50 + L), x2) +
 *    x2 L / (900 + L), a fill of kind power with a data-base as base x per^level, and every
 *    kind counts from the level plus data-offset; a fill counting something
 *    other than the level computes from its row's box where the row's data-gt-counter
 *    names the same thing (a card's tier); a fill with data-form="down" computes
 *    rounded down (a value the game floors); a fill with data-from reads its data-below text
 *    while its row's box holds less (an object below its first depth);
 *  - a link to a place inside a collapsed block (mw-collapsible mw-collapsed) opens that
 *    block, and every collapsed block around it, before the page goes there: a picker of
 *    collapsed sections (the Justice monument's NPCs). An address arriving with such a
 *    place does the same.
 * Built by IdleonWikiBot from mediawiki.org's script and these additions; a change
 * goes into that build, not here.
 */
(function () {

	var mathFuncs = [ 'abs', 'acos', 'acosh', 'asin', 'asinh', 'atan', 'atan2', 'atanh', 'cbrt', 'ceil', 'cos', 'cosh', 'exp', 'expm1', 'floor', 'hypot',
		'log', 'log10', 'log2', 'log1p', 'max', 'min', 'pow', 'random', 'sign', 'sin', 'sinh', 'sqrt', 'tan', 'tanh', 'trunc', 'clz32' ];
	var otherFuncs = [
		'ifzero', 'coalesce', 'iffinite', 'ifnan', 'ifpositive', 'ifequal', 'round', 'jsround', 'not', 'and', 'or', 'bool', 'ifless', 'iflessorequal', 'ifgreater', 'ifgreaterorequal', 'ifbetween', 'xor',
		'index', 'switch', 'radiogroup', 'bitand', 'bitor', 'bitxor', 'bitnot', 'bitleftshift', 'bitlogicrightshift', 'bitarithrightshift', 'if', 'getclick', 'timer', 'timeriterations', 'timertime', 'atlevel', 'sumlevels'
	];
	var allFuncs = mathFuncs.concat(otherFuncs);
	// idleon.wiki: the game's formula kinds, (level, x1, x2), as MediaWiki:Common.js's
	// lavaFunc and the bot's per-level curves write them.
	var gameFuncs = {
		add: function ( l, x1, x2 ) {
			return x2 ? ( ( x1 + x2 ) / x2 + 0.5 * ( l - 1 ) ) / ( x1 / x2 ) * l * x1 : l * x1;
		},
		decay: function ( l, x1, x2 ) { return l * x1 / ( l + x2 ); },
		decaymulti: function ( l, x1, x2 ) { return 1 + l * x1 / ( l + x2 ); },
		adddecay: function ( l, x1 ) {
			return l <= 50001 ? x1 * l : x1 * 50000 + ( l - 50000 ) / ( l - 50000 + 150000 ) * x1 * 50000;
		},
		intervaladd: function ( l, x1, x2 ) { return x1 + Math.floor( l / x2 ); },
		bigbase: function ( l, x1, x2 ) { return x1 + x2 * l; },
		reduce: function ( l, x1, x2 ) { return x1 - x2 * l; },
		// "X% cheaper": 100 x (1 - 1 / (1 + x1 x level / 100)).
		cheaper: function ( l, x1 ) { return 100 * ( 1 - 1 / ( 1 + x1 * l / 100 ) ); },
		// The rest of lavaFunc's kinds, so any kind an editor writes has its function:
		// the *lower kinds are the gain from one more level.
		special1: function ( l, x1, x2 ) { return 100 - ( l * x1 ) / ( l + x2 ); },
		addlower: function ( l, x1, x2 ) { return x1 + x2 * ( l + 1 ); },
		decaylower: function ( l, x1, x2 ) { return x1 * ( l + 1 ) / ( l + 1 + x2 ) - x1 * l / ( l + x2 ); },
		decaymultilower: function ( l, x1, x2 ) { return x1 * ( l + 1 ) / ( l + 1 + x2 ) - x1 * l / ( l + x2 ); },
		bigbaselower: function ( l, x1, x2 ) { return x2; },
		intervaladdlower: function ( l, x1, x2 ) {
			return Math.max( Math.floor( ( l + 1 ) / x2 ), 0 ) - Math.max( Math.floor( l / x2 ), 0 );
		},
		reducelower: function ( l, x1, x2 ) { return x1 - x2 * ( l + 1 ); },
		ptsspentonguildbonus: function ( l, x1, x2 ) {
			return ( ( x1 + x2 ) / x2 + 0.5 * ( l - 1 ) ) / ( x1 / x2 ) * l * x1 - x2 * l;
		},
		// The percent of its most a decay or decayMulti bonus reaches at a level, and
		// the level that reaches a percent (999999 for 100 or more), as Common.js's
		// stamp and bubble calculators had them; addDecay's pair likewise.
		decaypct: function ( l, x1, x2 ) { return l <= 0 ? 0 : Math.min( 100, l / ( l + x2 ) * 100 ); },
		decaylevel: function ( p, x1, x2 ) {
			if ( p <= 0 ) {
				return 0;
			}
			if ( p >= 100 ) {
				return 999999;
			}
			// In Common.js's order, so a level on a .5 boundary rounds as it did there.
			var target = x1 * ( p / 100 );
			return target >= x1 ? 999999 : Math.round( ( target * x2 ) / ( x1 - target ) );
		},
		decaymultilevel: function ( p, x1, x2 ) {
			if ( p <= 0 ) {
				return 0;
			}
			if ( p >= 100 ) {
				return 999999;
			}
			var most = 1 + x1;
			var bonus = ( 1 + ( most - 1 ) * ( p / 100 ) ) - 1;
			return bonus >= x1 ? 999999 : Math.round( ( bonus * x2 ) / ( x1 - bonus ) );
		},
		adddecaypct: function ( l, x1 ) {
			return l <= 0 ? 0 : Math.min( 100, gameFuncs.adddecay( l, x1 ) / ( x1 * 100000 ) * 100 );
		},
		adddecaylevel: function ( p, x1 ) {
			if ( p <= 0 ) {
				return 0;
			}
			if ( p >= 100 ) {
				return 999999;
			}
			var target = ( x1 * 100000 ) * ( p / 100 );
			if ( target <= x1 * 50000 ) {
				return Math.round( target / x1 );
			}
			var diff = target - x1 * 50000, coef = x1 * 50000;
			return Math.round( ( -coef * 50000 - diff * 100000 ) / ( diff - coef ) );
		},
		lavalog: function ( x ) { return Math.log( Math.max( x, 1 ) ) / 2.303; },
		// A golden food's bonus for a stack, and the smallest stack reaching a target.
		goldfood: function ( amount, stack ) {
			var log = gameFuncs.lavalog( 1 + stack );
			return Math.round( ( amount * 0.05 * log * ( 1 + log / 2.14 ) + Number.EPSILON ) * 100 ) / 100;
		},
		goldfoodstack: function ( amount, target ) {
			for ( var stack = 1; stack <= 10000; stack++ ) {
				if ( gameFuncs.goldfood( amount, stack ) >= target ) {
					return stack;
				}
			}
			return 0;
		},
		// A bubble's cost in one material (type 1 liquids, 2 bits, else materials),
		// with the cauldron's eight cost settings, as Common.js's calcBubbleMatCost.
		bubblecost: function ( l, base, type, number, cauld, costBubble, costVial, bargain, multClass, shopBargain, riftMastery, smrt ) {
			var shop = Math.max( 0.1, Math.pow( 0.75, shopBargain ) );
			if ( type === 1 ) {
				return base + Math.floor( l / 20 );
			}
			if ( type === 2 ) {
				return base * Math.pow( 2, l ) * shop * ( 1 - 0.1 * smrt );
			}
			var first = number > 15 ?
				base * Math.pow( 1.37 - ( 0.28 * l ) / ( 60 + l ), l ) :
				base * Math.pow( 1.35 - ( 0.3 * l ) / ( 50 + l ), l );
			var cauldBoost = Math.max( 0.1, 1 - ( Math.round( 10 * gameFuncs.decay( cauld, 90, 100 ) ) / 10 ) / 100 );
			var bubbleBoost = Math.max( 0.05, 1 - ( gameFuncs.decay( costBubble, 40, 70 ) +
				gameFuncs.add( costVial, 1, 0 ) * ( 1 + 0.02 * riftMastery ) ) / 100 );
			var bargainBoost = Math.max( 0.05, 1 - ( gameFuncs.decay( bargain, 40, 12 ) / 100 ) *
				gameFuncs.decaymulti( multClass, 2, 50 ) );
			return Math.min( 1000000000, Math.round( first * cauldBoost * bargainBoost * bubbleBoost * shop * ( 1 - 0.1 * smrt ) ) );
		},
		// The atoms a bubble's first material cost buys out, from 1e8; NaN below.
		atomcost: function ( cost, number ) {
			return cost >= 1e8 ? Math.floor( ( cost / 1e9 ) * number * Math.pow( 1.04, number - 1 ) * 100 ) : NaN;
		},
		// A stamp's gold cost and its material cost at a level.
		stampgold: function ( l, i4, i8, i9 ) {
			return i8 * Math.pow( i9 - ( l / ( l + 5 * i4 ) ) * 0.25, l * ( 10 / i4 ) );
		},
		stampmaterial: function ( l, i4, i6, i7 ) {
			return i6 * Math.pow( i7, Math.pow( Math.round( l / i4 ) - 1, 0.8 ) );
		},
		// A prayer's cost at a level (royal: The Royal Sampler's own factors).
		prayercost: function ( l, mult, id, royal ) {
			if ( l < 6 ) {
				return Math.round( mult * ( 1 + ( 4 + id / 25 ) * l ) );
			}
			return Math.round( Math.min( 2000000000, mult * ( 1 + ( ( royal ? 2 : 1 ) + id / 25 ) * l ) * Math.pow( royal ? 1.3 : 1.12, l - 5 ) ) );
		},
		statuecost: function ( l ) { return Math.round( Math.pow( l, 1.17 ) * Math.pow( 1.35, l / 10 ) + 1 ); },
		// A guild bonus's total cost to a level: the sum of base + i x step, i < level.
		guildtotal: function ( base, l, step ) { return l <= 0 ? 0 : l * base + step * l * ( l - 1 ) / 2; },
		// The crop a Farm Market upgrade is paid in at a level (first: the Land Plots row).
		crop: function ( l, id, step, first ) {
			return Math.floor( id + step * ( first ? l + 2 * Math.floor( l / 3 ) + Math.floor( l / 4 ) : l ) );
		}
	};
	allFuncs = allFuncs.concat( Object.keys( gameFuncs ) );

	var convertFloat = function ( f ) {
		if ( typeof f === 'number' ) {
			return f;
		}
		f = f.replace( /×\s?10/, 'e' );
		return parseFloat( f.replace( /[×⁰¹²³⁴⁵⁶⁷⁸⁹⁻]/g, function (m) {
			return ({'⁰': 0,'¹': 1,'²': 2,'³': 3,'⁴': 4,'⁵': 5,'⁶': 6,'⁷': 7,'⁸': 8,'⁹': 9, '⁻': "-", "×": "e"})[m];
		} ) );
	};

	// Start parser code.
	var Numb = function(n) {
		if ( typeof n === 'number' ) {
			this.value = n;
		}
		this.value = parseFloat(n);
	};
	Numb.prototype.toString = function () { return 'Number<' + this.value + '>'; };

	var Ident = function(n) {
		this.value = n;
	};
	Ident.prototype.toString = function () { return 'IDENT<' + this.value + '>'; };

	var Operator = function(val, args) {
		this.op = val;
		this.args = args;
	};
	
	var Null = function() { };

	var Parser = function( text ) {
		this.text = text;
	};

	var terminals = {
		'IDENT': /^[a-zA-Z_][a-zA-Z0-9_]*/,
		'NUMBER': /^-?[0-9]+(?:\.[0-9]+)?(?:[eE][0-9]+|×10⁻?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)*/,
		'WS': /^\s*/,
		'PLUSMINUS': /^[+-]/,
		'pi': /^(?:pi|π)(?![A-z_0-9-])/i,
		'true': /^(?:true)(?![A-z_0-9-])/,
		'false': /^(?:false)(?![A-z_0-9-])/,
		'epsilon': /^EPSILON(?![A-z_0-9-])/,
		'Infinity': /^Infinity(?![A-z_0-9-])/i,
		'-Infinity': /^Infinity(?![A-z_0-9-])/i,
		'NaN': /^NaN(?![A-z_0-9-])/i,
		'MULTIPLYDIV': /^[*\/%×÷]/i,
	};

	Parser.prototype = {
		check: function(id) {
			if ( terminals[id] ) {
				return !!(this.text.match(terminals[id]));
			}
			return this.text.startsWith( id );
		},
		consume: function(id) {
			if ( terminals[id] ) {
				var res = this.text.match(terminals[id]);
				this.text = this.text.substring( res[0].length );
				return res[0];
			}
			if ( this.text.startsWith( id ) ) {
				this.text = this.text.substring(id.length);
				return id;
			}
			throw new Error( "Expected " + id + " near " + this.text.substring(0,15) );
		},

		parse: function () {
			if ( this.text === undefined || this.text === '' ) return new Null();
			this.consume( 'WS' );
			res = this.expression();
			if( this.text.length !== 0 ) {
				throw new Error( "Unexpected end of formula. Perhaps you forgot to close a parenthesis or are using an invalid function." );
			}
			return res;
		},

		expression: function () {
			var text2, res, res2;
			res = this.term();
			this.consume( 'WS' );
			while ( this.check( "PLUSMINUS" )) {
				var op = this.consume( "PLUSMINUS" );
				this.consume( 'WS' );
				res2 = this.term();
				this.consume( 'WS' );
				res = new Operator( op, [ res, res2 ] );
			}
			return res;
		},

		argList: function () {
			var args = [];
			this.consume( 'WS' );
			if ( this.check( ')' ) ) {
				this.consume( ')' );
				return args;
			}
			args[args.length] = this.expression();
			this.consume( 'WS' );

			while ( this.check( ',' ) ) {
				this.consume( ',' );
				this.consume( 'WS' );
				args[args.length] = this.expression();
			}
			this.consume( 'WS' );
			this.consume( ')' );
			return args;
		},
		term: function () {
			var text2, res, res2;
			res = this.factor();
			this.consume( 'WS' );
			while ( this.check( "MULTIPLYDIV" )) {
				var op = this.consume( "MULTIPLYDIV" );
				if ( op === '×' ) op = '*';
				if ( op === '÷' ) op = '/';
				this.consume( 'WS' );
				res2 = this.factor();
				this.consume( 'WS' );
				res = new Operator( op, [ res, res2 ] );
			}
			return res;
		},
		factor: function () {
			this.consume( 'WS' );
			var res;
			if ( this.check( 'pi' ) ) {
				this.consume( 'pi' );
				return new Numb( Math.PI );
			}
			if ( this.check( 'true' ) ) {
				this.consume( 'true' );
				return new Numb( 1 );
			}
			if ( this.check( 'false' ) ) {
				this.consume( 'false' );
				return new Numb( 0 );
			}
			if ( this.check( 'Infinity' ) ) {
				this.consume( 'Infinity'  );
				return new Numb( Infinity );
			}
			if ( this.check( '-Infinity' ) ) {
				this.consume( '-Infinity'  );
				return new Numb( -Infinity );
			}
			if ( this.check( 'NaN' ) ) {
				this.consume( 'NaN'  );
				return new Numb( NaN );
			}
			if ( this.check( 'epsilon' ) ) {
				this.consume( 'epsilon' );
				return new Numb( Number.EPSILON );
			}

			for ( var i in allFuncs ) {
				if ( this.check( allFuncs[i] + '(' ) ) {
					this.consume(allFuncs[i] + '(');
					var argList = this.argList();
					return new Operator( allFuncs[i], argList );
				}
			}

			if ( this.check( 'IDENT' ) ) {
				return new Ident( this.consume( 'IDENT' ) );
			}
			if ( this.check( 'NUMBER' ) ) {
				return new Numb( convertFloat( this.consume( 'NUMBER' ) ) );
			}

			if ( this.check( '(' ) ) {
				this.consume( '(' );
				this.consume( 'WS' );
				res = this.expression();
				this.consume( 'WS' );
				this.consume( ')' );
				return res;
			}
			// unary minus
			if ( this.check( '-' ) ) {
				this.consume( '-' );
				this.consume( 'WS' );
				if ( this.check( '-' ) ) {
					throw new Error( "Double unary minus without parenthesis not allowed near " + this.text.substring(0,15));
				}
				res = this.factor();
				return new Operator( '*', [new Numb(-1), res] );
			}
			throw new Error( "Expected to see a term (e.g. an identifier, number, function, opening parenthesis, etc) near " + this.text.substring(0,15));
		},
	};
	// End parser code.

	// Based on https://floating-point-gui.de/errors/comparison/
	var almostEquals = function( a, b ) {
		var absA = Math.abs(a);
		var absB = Math.abs(b);
		var diff = Math.abs(a-b);
		var epsilon = Number.EPSILON; /// Not sure if this is a good value for epsilon
		var minNormal = Math.pow( 2, -1022 );
		if ( a===b) {
			return true;
		}
		// Min normal of double = 2^-1022
		if ( a==0 || b==0 || absA+absB < minNormal ) {
			return diff < epsilon * minNormal;
		}

		return diff / Math.min((absA + absB), Number.MAX_VALUE) < epsilon;
	};

	// elm: Element to get value of
	// Mapping to process value with (usually this.mappingInput[element item id])
	var getValueOfElm = function (elm, mapping) {
		var val;
		if ( elm.hasAttribute( 'data-calculator-real-value' ) ) {
			// We have a non-formatted value set. Use that and skip any mappings.
			return parseFloat( elm.getAttribute( 'data-calculator-real-value' ) );
		} else if ( elm.tagName === 'INPUT' || elm.tagName === 'SELECT' ) {
			if ( elm.type === 'radio' || elm.type === 'checkbox' ) {
				// Radio/checkboxes are not allowed to have mappings
				return elm.checked ? convertFloat( elm.value ) : 0;
			}
			val = elm.value;
		} else {
			val = elm.textContent;
		}
		if ( typeof val === 'string' ) {
			val = val.trim();
			var mapVals = [ val, val.toLowerCase() ];
			for ( var k = 0; k < mapVals.length; k++ ) {
				if (mapping && typeof mapping[mapVals[k]] === 'number' ) {
					return mapping[mapVals[k]];
				} else if ( mapping && [ 'Infinity', '-Infinity', 'NaN' ].indexOf( mapping[mapVals[k]] ) !== -1 ) {
					return parseFloat( mapping[mapVals[k]] );
				}
			}
		}

		return convertFloat( val );
	};

	// Evaluate the value of an AST at runtime.
	var evaluate = function( ast ) {
		var that = this;
		var elmList = this.elmList;
		var i, then, ielse, res, elm;
		if ( ast instanceof Numb ) {
			return ast.value;
		}
		if ( ast instanceof Ident ) {
			// idleon.wiki: L is the level atlevel() and sumlevels() bind.
			if ( ast.value === 'L' && this.boundLevel !== undefined ) {
				return this.boundLevel;
			}
			elm = elmList[ast.value];
			// idleon.wiki: a name this scope does not define is read from the page fields.
			if ( elm === undefined && pageScope && pageScope !== this && pageScope.elmList[ast.value] !== undefined ) {
				return pageScope.evaluate( ast );
			}
			if ( elm === undefined ) {
				console.log( "Calculator: Reference to '" + ast.value + "' but there is no field by that name" );
				return NaN;
			}
			return getValueOfElm( elm, this.mappingInput[elm.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' )] );
		}
		if ( ast instanceof Operator ) {
			// idleon.wiki: atlevel(level, expr) and sumlevels(from, to, expr) evaluate expr
			// with L bound to each whole level; a sum over more than 1,000,000 levels is NaN.
			if ( ast.op === 'atlevel' || ast.op === 'sumlevels' ) {
				var body = ast.args[ast.args.length - 1];
				var outer = this.boundLevel, total = 0, at, from, to;
				if ( ast.op === 'atlevel' ) {
					if ( ast.args.length !== 2 ) {
						return NaN;
					}
					this.boundLevel = this.evaluate( ast.args[0] );
					total = isNaN( this.boundLevel ) ? NaN : this.evaluate( body );
					this.boundLevel = outer;
					return total;
				}
				if ( ast.args.length !== 3 ) {
					return NaN;
				}
				from = Math.ceil( this.evaluate( ast.args[0] ) );
				to = Math.ceil( this.evaluate( ast.args[1] ) );
				if ( isNaN( from ) || isNaN( to ) || to - from > 1000000 ) {
					return NaN;
				}
				for ( at = from; at < to; at++ ) {
					this.boundLevel = at;
					total += this.evaluate( body );
				}
				this.boundLevel = outer;
				return total;
			}
			// Special case, index() does not directly eval first arg
			// index() is like an array index operator (sort of)
			// It evaluates its second argument and concats that to the first identifier
			if ( 'index' === ast.op ) {
				if ( ast.args.length < 2 || !( ast.args[0] instanceof Ident ) ) {
					return NaN;
				}
				var indexValue = Math.floor(this.evaluate( ast.args[1] ));
				if ( !Number.isSafeInteger( indexValue ) || indexValue < 0 ) {
					return NaN;
				}
				res = elmList[ast.args[0].value + indexValue];
				if ( res === undefined ) {
					return ast.args.length >= 3 ? this.evaluate( ast.args[2] ) : NaN;
				}
				return getValueOfElm( res, this.mappingInput[res.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' )] );
			}
			// Get the value of the checked element of a radio group or NaN if none checked
			// Unlike most things, first args identifies the radio group name and not an id.
			if ( ast.op === 'radiogroup' ) {
				if ( ast.args.length < 1 || !( ast.args[0] instanceof Ident ) ) {
					return NaN;
				}
				var radioName = ast.args[0].value;
				elm = this.parent.querySelector( 'input:checked[type=radio][name=' + CSS.escape( 'gtcgadget-' + this.rand + '-' + radioName ) + ']' );
				if ( !elm ) {
					return NaN;
				}
				return this.evaluate( new Ident( elm.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' ) ) );
			}
			if ( ast.op === 'getclick' ) {
				if ( ast.args.length < 1 || !( ast.args[0] instanceof Ident ) ) {
					return NaN;
				}
				switch( ast.args[0].value.toLowerCase() ) {
					case 'x':
						return this.clickX;
					case 'prevx':
						return this.clickPrevX;
					case 'prevpercentx':
						return this.clickPrevPercentX;
					case 'startpercentx':
						return this.clickStartPercentX;
					case 'startx':
						return this.clickStartX;
					case 'percentx':
						return this.clickPercentX;
					case 'y':
						return this.clickY;
					case 'percenty':
						return this.clickPercentY;
					case 'prevy':
						return this.clickPrevY;
					case 'prevpercenty':
						return this.clickPrevPercentY;
					case 'starty':
						return this.clickStartY;
					case 'startpercenty':
						return this.clickStartPercentY;
					case 'inprogress':
						return this.clickInProgress;
					case 'type':
						// 1 = start, 2 - move, 3 = done, 4 = cancel
						return this.clickType;
					default:
						return NaN;
				}
			}
			// Check if a specific timer is running.
			// timer() returns 0 or 1 if any timer
			// timer( timerName) checks for that sepcific timer
			// timer(timerName, trueValue, falseValue ) returns specific value.
			if ( ast.op === 'timer' ) {
				if (!this.repeatInfo) {
					return ast.args.length >= 3 ? this.evaluate( ast.args[2] ) : 0;
				}
				if (ast.args.length < 1 || (ast.args[0] instanceof Ident && ast.args[0].value === this.repeatInfo.id) ) {
					return ast.args.length >= 2 ? this.evaluate( ast.args[1] ) : 1;
				}
				return ast.args.length >= 3 ? this.evaluate( ast.args[2] ) : 0;
			}
			if ( ast.op === 'timeriterations' ) {
				if (!this.repeatInfo) {
					return NaN;
				}
				if (ast.args.length < 1 || (ast.args[0] instanceof Ident && ast.args[0].value === this.repeatInfo.id) ) {
					return this.repeatInfo.iterationsSoFar;
				}
				return NaN;
			}
			if ( ast.op === 'timertime' ) {
				if (!this.repeatInfo) {
					return NaN;
				}
				if (ast.args.length < 1 || (ast.args[0] instanceof Ident && ast.args[0].value === this.repeatInfo.id) ) {
					return (Date.now() - this.repeatInfo.timeStart)/1000;
				}
				return NaN;
			}
			// Start of functions that evaluate their arguments.
			evaledArgs = ast.args.map( function (i) { return that.evaluate( i ) } );
			if ( mathFuncs.indexOf(ast.op) !== -1 ) {
				return Math[ast.op].apply( Math, evaledArgs );
			}
			if ( 'coalesce' === ast.op ) {
				for ( var k = 0; k < evaledArgs.length; k++ ) {
					if ( !isNaN( evaledArgs[k] ) ) {
						return evaledArgs[k];
					}
				}
				return NaN;
			}
			if ( 'ifzero' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				then = evaledArgs.length < 2 ? 1 : evaledArgs[1];
				ielse = evaledArgs.length < 3 ? 0 : evaledArgs[2]; 
				return almostEquals( evaledArgs[0], 0 ) ? then : ielse;
			}
			// Opposite of ifzero
			if ( 'if' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				then = evaledArgs.length < 2 ? 1 : evaledArgs[1];
				ielse = evaledArgs.length < 3 ? 0 : evaledArgs[2]; 
				return !almostEquals( evaledArgs[0], 0 ) ? then : ielse;
			}
			if ( 'ifequal' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				then = evaledArgs.length < 3 ? 1 : evaledArgs[2];
				ielse = evaledArgs.length < 4 ? 0 : evaledArgs[3]; 
				return almostEquals( evaledArgs[0], evaledArgs[1] ) ? then : ielse;
			}
			if ( 'iffinite' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				then = evaledArgs.length < 2 ? 1 : evaledArgs[1];
				ielse = evaledArgs.length < 3 ? 0 : evaledArgs[2]; 
				return isFinite( evaledArgs[0] ) ? then : ielse;
			}
			if ( 'ifnan' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				then = evaledArgs.length < 2 ? 1 : evaledArgs[1];
				ielse = evaledArgs.length < 3 ? 0 : evaledArgs[2]; 
				return isNaN( evaledArgs[0] ) ? then : ielse;
			}
			if ( 'ifpositive' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				then = evaledArgs.length < 2 ? 1 : evaledArgs[1];
				ielse = evaledArgs.length < 3 ? 0 : evaledArgs[2]; 
				return evaledArgs[0] >= 0 ? then : ielse;
			}

			// I am a bit unsure what the proper thing to do about floating point rounding issues here
			// These will err on the side of returning true given rounding error. People can use ifpositive() if they
			// need precise.
			if ( 'ifless' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				then = evaledArgs.length < 3 ? 1 : evaledArgs[2];
				ielse = evaledArgs.length < 4 ? 0 : evaledArgs[3]; 
				return evaledArgs[0] < evaledArgs[1] && !almostEquals( evaledArgs[0], evaledArgs[1] ) ? then : ielse;
			}
			if ( 'ifgreater' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				then = evaledArgs.length < 3 ? 1 : evaledArgs[2];
				ielse = evaledArgs.length < 4 ? 0 : evaledArgs[3]; 
				return evaledArgs[0] > evaledArgs[1] && !almostEquals( evaledArgs[0], evaledArgs[1] ) ? then : ielse;
			}
			if ( 'iflessorequal' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				then = evaledArgs.length < 3 ? 1 : evaledArgs[2];
				ielse = evaledArgs.length < 4 ? 0 : evaledArgs[3]; 
				return evaledArgs[0] <= evaledArgs[1] || almostEquals( evaledArgs[0], evaledArgs[1] ) ? then : ielse;
			}
			if ( 'ifgreaterorequal' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				then = evaledArgs.length < 3 ? 1 : evaledArgs[2];
				ielse = evaledArgs.length < 4 ? 0 : evaledArgs[3]; 
				return evaledArgs[0] >= evaledArgs[1] || almostEquals( evaledArgs[0], evaledArgs[1] ) ? then : ielse;
			}
			// Should this use almostEquals???
			if ( 'ifbetween' === ast.op ) {
				if ( evaledArgs.length < 3 ) {
					return NaN;
				}
				then = evaledArgs.length < 4 ? 1 : evaledArgs[3];
				ielse = evaledArgs.length < 5 ? 0 : evaledArgs[4]; 
				return evaledArgs[0] >= evaledArgs[1] && evaledArgs[0] <= evaledArgs[2] ? then : ielse;
			}
			if ( 'bool' === ast.op ) {
				if ( evaledArgs.length !== 1 ) {
					return NaN;
				}
				return isNaN( evaledArgs[0] ) || almostEquals( evaledArgs[0], 0.0 ) ? 0 : 1;
			}
			if ( 'not' === ast.op ) {
				if ( evaledArgs.length !== 1 ) {
					return NaN;
				}
				return isNaN( evaledArgs[0] ) || almostEquals( evaledArgs[0], 0.0 ) ? 1 : 0;
			}
			if ( 'xor' === ast.op ) {
				if ( evaledArgs.length !== 2 ) {
					return NaN;
				}
				if (
					( ( isNaN( evaledArgs[0] ) || almostEquals( evaledArgs[0], 0.0 ) ) && !( isNaN( evaledArgs[1] ) || almostEquals( evaledArgs[1], 0.0 ) ) ) ||
					( ( isNaN( evaledArgs[1] ) || almostEquals( evaledArgs[1], 0.0 ) ) && !( isNaN( evaledArgs[0] ) || almostEquals( evaledArgs[0], 0.0 ) ) )
				) {
					return 1;
				} else {
					return 0;
				}
			}
			// Short circuit like in lua
			if ( 'and' === ast.op ) {
				for ( i = 0; i < evaledArgs.length; i++ ) {
					if ( isNaN( evaledArgs[i] ) || almostEquals( evaledArgs[i], 0.0 ) ) {
						return evaledArgs[i];
					}
				}
				return evaledArgs.length >= 1 ? evaledArgs[evaledArgs.length-1] : 1;
			}
			if ( 'or' === ast.op ) {
				for ( i = 0; i < evaledArgs.length; i++ ) {
					if ( !isNaN( evaledArgs[i] ) && !almostEquals( evaledArgs[i], 0.0 ) ) {
						return evaledArgs[i];
					}
				}
				return evaledArgs.length >= 1 ? evaledArgs[evaledArgs.length-1] : 0;
			}

			// Bitwise operators (numbers treated like 32bit integer). The binary ones can take any number of args.
			if ( 'bitand' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				res = evaledArgs[0];
				for ( i = 1; i < evaledArgs.length; i++ ) {
					res = res & evaledArgs[i];
				}
				return res;
			}
			if ( 'bitor' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				res = evaledArgs[0];
				for ( i = 1; i < evaledArgs.length; i++ ) {
					res = res | evaledArgs[i];
				}
				return res;
			}
			if ( 'bitxor' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				res = evaledArgs[0];
				for ( i = 1; i < evaledArgs.length; i++ ) {
					res = res ^ evaledArgs[i];
				}
				return res;
			}
			// Bitwise operators that don't take infinite amount of ops.
			if ( 'bitnot' === ast.op ) {
				if ( evaledArgs.length < 1 ) {
					return NaN;
				}
				return ~evaledArgs[0];
			}
			if ( 'bitleftshift' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				return evaledArgs[0] << evaledArgs[1];
			}
			if ( 'bitlogicrightshift' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				return evaledArgs[0] >>> evaledArgs[1];
			}
			if ( 'bitarithrightshift' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				return evaledArgs[0] >> evaledArgs[1];
			}
			// switch(value,2,valueFor2,5,valueFor5,...,valueIfNoneMatch)
			// select the arg where the test <= value.
			if ( 'switch' === ast.op ) {
				if ( evaledArgs.length < 2 ) {
					return NaN;
				}
				var defaultVal = NaN;
				if ( evaledArgs.length % 2 === 0 ) {
					// Last arg is default if even number of args.
					defaultVal = evaledArgs[evaledArgs.length-1];
				}
				for ( i = 1; i < evaledArgs.length-1; i+=2 ) {
					if ( evaledArgs[0] <= evaledArgs[i] || almostEquals( evaledArgs[i], evaledArgs[0] ) ) {
						return evaledArgs[i+1];
					}
				}
				return defaultVal;
			}

			// idleon.wiki: the game's formula kinds.
			if ( Object.prototype.hasOwnProperty.call( gameFuncs, ast.op ) ) {
				return gameFuncs[ast.op].apply( null, evaledArgs );
			}

			// js Math.round is weird. Do our own version. Based on https://stackoverflow.com/questions/11832914/how-to-round-to-at-most-2-decimal-places-if-necessary
			// This does round-half away from zero, with floating point error correction.
			if ( 'round' === ast.op ) {
				var decimals = evaledArgs.length >= 2 ? evaledArgs[1] : 0;
				var p = Math.pow( 10,  decimals );
				var n = (evaledArgs[0] * p) * (1 + Number.EPSILON);
				return Math.round(n)/p;
			}

			// In case anyone wants normal js round.
			if ( ast.op === 'jsround' ) {
				return Math.round.apply( Math, evaledArgs );
			}

			if ( evaledArgs.length !== 2 ) {
				throw new Error( "Unexpected number of args for " + ast.op );
			}
			if ( ast.op === '*' ) return evaledArgs[0]*evaledArgs[1];
			if ( ast.op === '/' ) return evaledArgs[0]/evaledArgs[1];
			if ( ast.op === '+' ) return evaledArgs[0]+evaledArgs[1];
			if ( ast.op === '-' ) return evaledArgs[0]-evaledArgs[1];
			if ( ast.op === '%' ) return evaledArgs[0]%evaledArgs[1];
			throw new Error( "Unrecognized operator " + ast.op );
		}
		return NaN;
	};

	// Start dependency graph code

	var getIdentifiers = function( tree ) {
		if ( tree instanceof Ident ) {
			return new Set([tree.value]);
		}
		if ( tree instanceof Operator ) {
			var res = new Set([]);
			var i = 0;
			// idleon.wiki: the L that atlevel() and sumlevels() bind is not a field.
			if ( tree.op === 'atlevel' || tree.op === 'sumlevels' ) {
				tree.args.forEach( function ( arg, at ) {
					getIdentifiers( arg ).forEach( function ( x ) {
						if ( x !== 'L' || at < tree.args.length - 1 ) {
							res.add( x );
						}
					} );
				} );
				return res;
			}
			if ( tree.op === 'index' && tree.args.length > 0 ) {
				// Special case - index allows indirect references decided at runtime
				// A future version might handle this more dynamically.
				i++;
				getIdentifiers( tree.args[0] ).forEach( function (x) { res.add(x + '*') } );
			} else if ( (tree.op === 'radiogroup' ) && tree.args.length > 0 && tree.args[0] instanceof Ident ) {
				i++;
				res.add( '--radio-' + tree.args[0].value );
			} else if ( (tree.op === 'timer' ) ) {
				if ( tree.args.length > 0 && tree.args[0] instanceof Ident ) {
					i++;
					res.add( '--timer-active-' + tree.args[0].value );
				} else {
					res.add( '--timer-active' );
				}
			} else if ( tree.op === 'timertime' || tree.op === 'timeriterations' ) {
				res.add( '--timer-iteration' );
				if ( tree.args.length > 0 && tree.args[0] instanceof Ident ) {
					res.add( '--timer-iteration-' + tree.args[0].value );
				} else {
					res.add( '--timer-iteration' );
				}
				return res;
			} else if ( tree.op === 'getclick' ) {
				res.add( '--click' );
				return res;
			}
			for ( ; i < tree.args.length; i++ ) {
				getIdentifiers( tree.args[i] ).forEach( function (x) { res.add(x) } );
			}
			return res;
		}
		return new Set();
	};

	// e.g. if a=foo+1 then backlinks['foo'] = ['a',...]
	var buildBacklinks = function (items, radioGroups) {
		var backlinks = Object.create(null);
		for ( var item in items ) {
			var idents = getIdentifiers( items[item] );
			// Set does not do for..in loops, and this version MW forbids for..of
			idents.forEach( function (ident) {
				if ( !backlinks[ident] ) {
						backlinks[ident] = [];
				}
				backlinks[ident].push( item );
			} );
		}
		// We use identifiers starting with -- as special purpose
		// Each radio item should depend on each other, since if one gets checked the others get unchecked.
		var identPrefix = '--radio-';
		for ( var groupName in radioGroups ) {
			if ( backlinks[identPrefix + groupName] == undefined ) {
				backlinks[identPrefix + groupName] = [];
			}
			for ( var i = 0; i < radioGroups[groupName].length; i++ ) {
				backlinks[identPrefix + groupName].push( radioGroups[groupName][i] );
				if ( backlinks[radioGroups[groupName][i]] == undefined ) {
					backlinks[radioGroups[groupName][i]] = [];
				}
				backlinks[radioGroups[groupName][i]].push( identPrefix + groupName );
			}
		}
		return backlinks;
	};

	// End dependency graph code

	// Start code that does setup and HTML interaction.

	// idleon.wiki: numbers as {{Numdisplay}} writes them (Module:NumberFormater): digits
	// below a thousand, a fraction to three significant figures, then K M B T Q QQ with
	// three significant figures rounded up, and past QQ an exponent.
	var SUFFIXES = [ 'K', 'M', 'B', 'T', 'Q', 'QQ' ];
	var trimZeros = function ( text ) {
		return text.indexOf( '.' ) === -1 ? text : text.replace( /0+$/, '' ).replace( /\.$/, '' );
	};
	var roundTo = function ( value, places ) {
		var scale = Math.pow( 10, places );
		return trimZeros( ( Math.floor( value * scale + 0.5 ) / scale ).toFixed( places ) );
	};
	// The whole part's digits, from the number as written (3e35 is a 3 and 35 zeros),
	// as the module reads the text it is given.
	var wholeDigits = function ( value ) {
		var whole = Math.floor( value );
		if ( whole < 1e21 ) {
			return whole.toFixed( 0 );
		}
		var written = String( whole ).split( 'e+' ), mantissa = written[0].split( '.' );
		var digits = mantissa[0] + ( mantissa[1] || '' );
		while ( digits.length < Number( written[1] ) + 1 ) {
			digits += '0';
		}
		return digits;
	};
	var shifted = function ( whole, places ) {
		if ( places === 0 ) {
			return whole;
		}
		while ( whole.length <= places ) {
			whole = '0' + whole;
		}
		return trimZeros( whole.slice( 0, whole.length - places ) + '.' + whole.slice( whole.length - places ) );
	};
	var ceiled = function ( whole, keep ) {
		if ( keep >= whole.length ) {
			return whole;
		}
		var head = whole.slice( 0, keep );
		return /^0*$/.test( whole.slice( keep ) ) ? head : String( Number( head ) + 1 );
	};
	var significant = function ( value ) {
		if ( value === 0 ) {
			return '0';
		}
		if ( value < 0.001 ) {
			var power = Math.floor( Math.log10( value ) );
			return roundTo( value / Math.pow( 10, power ), 2 ) + ' E' + power;
		}
		return roundTo( value, Math.max( 0, 2 - Math.floor( Math.log10( value ) ) ) );
	};
	var gameNumber = function ( value ) {
		if ( !isFinite( value ) ) {
			return String( value );
		}
		var size = Math.abs( value ), said;
		if ( size < 1000 && size !== Math.floor( size ) ) {
			said = significant( size );
		} else {
			var whole = wholeDigits( size );
			if ( whole.length <= 3 ) {
				said = whole;
			} else {
				var at = Math.floor( ( whole.length - 4 ) / 3 ), band = ( whole.length - 4 ) % 3;
				if ( at >= SUFFIXES.length ) {
					said = shifted( whole.slice( 0, 3 ), 2 ) + ' E' + ( whole.length - 1 );
				} else {
					said = shifted( ceiled( whole, whole.length - ( 3 * at + 1 + band ) ), 2 - band ) +
						' ' + SUFFIXES[at];
				}
			}
		}
		return value < 0 && said !== '0' ? '-' + said : said;
	};
	// A number in full: thousands separators on the whole part, two decimals at most.
	var fullNumber = function ( value ) {
		if ( !isFinite( value ) ) {
			return String( value );
		}
		var size = Math.abs( value );
		var decimals = roundTo( size - Math.floor( size ), 2 );
		var whole = wholeDigits( size );
		if ( decimals === '1' ) {
			whole = wholeDigits( size + 1 );
			decimals = '0';
		}
		whole = whole.replace( /\B(?=(\d{3})+(?!\d))/g, ',' );
		return ( value < 0 ? '-' : '' ) + whole + ( decimals === '0' ? '' : decimals.slice( 1 ) );
	};
	// A value with the wiki's hover (Extension:SimpleTooltip, as {{Numdisplay}} draws
	// it): one span.simple-tooltip per field, its tooltip made once and its text
	// replaced after. The extension binds tooltips at page load only, so the gadget
	// binds its own with the extension's options. The hover is set as text, never
	// as markup. Until the extension has loaded, the span's title holds the same text.
	var hover = function ( elm, shown, text ) {
		var tip = elm.firstElementChild;
		// No hover: the value as plain text. A tooltip an earlier value made goes with
		// its span, unbound first where the extension had bound it, so no blank
		// tooltip is left behind.
		if ( !text ) {
			if ( tip && tip.classList.contains( 'simple-tooltip' ) && $( tip ).hasClass( 'tooltipstered' ) ) {
				$( tip ).tooltipster( 'destroy' );
			}
			elm.textContent = shown;
			return;
		}
		if ( !tip || !tip.classList.contains( 'simple-tooltip' ) ) {
			elm.textContent = '';
			tip = document.createElement( 'span' );
			tip.className = 'simple-tooltip simple-tooltip-inline';
			elm.appendChild( tip );
		}
		tip.textContent = shown;
		if ( tip.getAttribute( 'data-calculator-hover' ) === text ) {
			return;
		}
		tip.setAttribute( 'data-calculator-hover', text );
		if ( !$( tip ).hasClass( 'tooltipstered' ) ) {
			tip.title = text;
		}
		mw.loader.using( 'ext.SimpleTooltip' ).then( function () {
			var content = $( '<span>' ).text( tip.getAttribute( 'data-calculator-hover' ) );
			tip.removeAttribute( 'title' );
			if ( $( tip ).hasClass( 'tooltipstered' ) ) {
				$( tip ).tooltipster( 'content', content );
			} else {
				$( tip ).tooltipster( $.extend( {}, mw.libs.SimpleTooltip.defaultOptions, { content: content } ) );
			}
		} );
	};
	// A field's value in its format. The hover holds the fill's formula and, where
	// the ladder rounded, the full figure: "5 per level = 7,500".
	// A file by name, as the wiki serves it.
	var picture = function ( name, size ) {
		var img = document.createElement( 'img' );
		img.src = mw.config.get( 'wgArticlePath' ).replace( '$1', 'Special:FilePath/' + encodeURIComponent( name ) );
		img.alt = name;
		if ( size ) {
			img.width = Number( size );
		}
		return img;
	};
	// The coins in the game, ordered by value, from Module:CoinDisplay/coins.json:
	// the one list every coin display on the wiki reads (Module:CoinDisplay and
	// Common.js read it too). A new coin is added there, not here. Each coin is a
	// hundred of the one below, and the highest takes whatever is left. Fetched
	// once per page through the API (index.php?action=raw is behind a Cloudflare
	// challenge for scripts); the browser keeps it for an hour.
	var COINS = null;
	var coinsLoaded = $.getJSON( mw.config.get( 'wgScriptPath' ) + '/api.php', {
		action: 'query', prop: 'revisions', rvprop: 'content', rvslots: 'main',
		titles: 'Module:CoinDisplay/coins.json', format: 'json', formatversion: 2,
		maxage: 3600, smaxage: 3600
	} ).then( function ( answer ) {
		COINS = JSON.parse( answer.query.pages[ 0 ].revisions[ 0 ].slots.main.content );
	} );
	// A whole number's decimal digits: the 15 a double holds, zeros below them,
	// so a coin past the 15th digit shows nothing rather than rounding noise.
	var digitsOf = function ( n ) {
		if ( n < 1e15 ) {
			return String( n );
		}
		var parts = n.toExponential( 14 ).split( 'e+' );
		var digits = parts[ 0 ].replace( '.', '' );
		for ( var zeros = Number( parts[ 1 ] ) - 14; zeros > 0; zeros-- ) {
			digits += '0';
		}
		return digits;
	};
	var coins = function ( elm, res ) {
		// Before the list arrives: the full number, and the coins once it does, from
		// the field's latest value (a field drawn at page load is drawn again).
		if ( !COINS ) {
			elm.gtCoinValue = res;
			elm.textContent = fullNumber( Math.floor( res ) );
			elm.title = fullNumber( Math.floor( res ) );
			coinsLoaded.then( function () {
				coins( elm, elm.gtCoinValue );
			} );
			return;
		}
		var digits = digitsOf( Math.floor( res ) );
		elm.textContent = '';
		for ( var coin = 0; digits.length > 0; coin++ ) {
			var take = coin === COINS.length - 1 ? digits.length : Math.min( 2, digits.length );
			var quantity = Number( digits.slice( -take ) );
			if ( quantity > 0 ) {
				elm.insertBefore( document.createTextNode( quantity + ' ' ), elm.firstChild );
				elm.insertBefore( picture( COINS[ coin ] + '_Coin.png' ), elm.firstChild );
			}
			digits = digits.slice( 0, -take );
		}
		// idleon.wiki: a figure below one coin (a cost of 0) is written as the figure.
		if ( !elm.firstChild ) {
			elm.textContent = fullNumber( Math.floor( res ) );
		}
		elm.title = fullNumber( Math.floor( res ) );
	};
	// idleon.wiki: Gaming bits as the game writes them (NotateNumber with "Bits"). The
	// colours are Module:BitDisplay/bits.json, the one list every bit price on the wiki
	// reads (Module:BitDisplay reads it too); each has its picture's name and the power
	// of ten one bit of it is worth. While the amount is above the next colour's worth
	// it is divided by the step and counted in that colour. The figure is floored, not
	// rounded: under 10,000 whole, then K, M, B, T and Q at three figures; the last
	// colour writes 1e18 or more as 4.2e35, its exponent from the game's own logarithm
	// (natural logarithm / 2.30259). The full amount is on hover. Fetched once per page
	// through the API, as the coins are.
	var BITS = null;
	var bitsLoaded = $.getJSON( mw.config.get( 'wgScriptPath' ) + '/api.php', {
		action: 'query', prop: 'revisions', rvprop: 'content', rvslots: 'main',
		titles: 'Module:BitDisplay/bits.json', format: 'json', formatversion: 2,
		maxage: 3600, smaxage: 3600
	} ).then( function ( answer ) {
		BITS = JSON.parse( answer.query.pages[ 0 ].revisions[ 0 ].slots.main.content );
	} );
	// Below each limit: the amount divided by `by`, floored to `places` decimals, and
	// the suffix; divided in the game's order, so each figure floors where the game's does.
	var BIT_LADDER = [
		[ 1e4, 1, 0, '' ], [ 1e5, 1e3, 1, 'K' ], [ 1e6, 1e3, 0, 'K' ],
		[ 1e7, 1e6, 2, 'M' ], [ 1e8, 1e6, 1, 'M' ], [ 1e9, 1e6, 0, 'M' ],
		[ 1e10, 1e9, 2, 'B' ], [ 1e11, 1e9, 1, 'B' ], [ 1e12, 1e9, 0, 'B' ],
		[ 1e13, 1e12, 2, 'T' ], [ 1e14, 1e12, 1, 'T' ], [ 1e15, 1e12, 0, 'T' ],
		[ 1e16, 1e15, 2, 'Q' ], [ 1e17, 1e15, 1, 'Q' ], [ 1e18, 1e15, 0, 'Q' ]
	];
	var bitFigure = function ( value ) {
		for ( var i = 0; i < BIT_LADDER.length; i++ ) {
			var step = BIT_LADDER[ i ];
			if ( value < step[ 0 ] ) {
				var scale = Math.pow( 10, step[ 2 ] );
				return Math.floor( value / ( step[ 1 ] / scale ) ) / scale + step[ 3 ];
			}
		}
		var power = Math.floor( Math.log( Math.max( value, 1 ) ) / 2.30259 );
		return Math.floor( value / Math.pow( 10, power ) * 100 ) / 100 + 'e' + power;
	};
	// The colour an amount is counted in and the amount in it.
	var bitColour = function ( value ) {
		var colour = 0;
		while ( colour < BITS.length - 1 ) {
			var step = Math.pow( 10, BITS[ colour + 1 ].power - BITS[ colour ].power );
			if ( !( value > step ) ) {
				break;
			}
			value = value / step;
			colour++;
		}
		return [ colour, value ];
	};
	var bits = function ( elm, res ) {
		if ( !isFinite( res ) || res < 0 ) {
			elm.textContent = String( res );
			return;
		}
		// Before the list arrives: the full number, and the bits once it does, from
		// the field's latest value (a field drawn at page load is drawn again).
		if ( !BITS ) {
			elm.gtBitValue = res;
			elm.textContent = fullNumber( Math.floor( res ) );
			bitsLoaded.then( function () {
				bits( elm, elm.gtBitValue );
			} );
			return;
		}
		var counted = bitColour( res );
		var shown = bitFigure( counted[ 1 ] );
		var full = fullNumber( Math.floor( res ) );
		elm.textContent = '';
		var figure = document.createElement( 'span' );
		elm.appendChild( figure );
		hover( figure, shown, full !== shown ? full : '' );
		elm.appendChild( document.createTextNode( ' ' ) );
		elm.appendChild( picture( 'Gaming_Bits_-_' + BITS[ counted[ 0 ] ].name + '.png' ) );
	};
	var gameFormat = function ( elm, res ) {
		// idleon.wiki: a value that is no number writes data-calculator-nan-text where the field has one.
		if ( isNaN( res ) && elm.dataset.calculatorNanText ) {
			elm.textContent = elm.dataset.calculatorNanText;
			return;
		}
		// idleon.wiki: "pick" writes the entry of data-calculator-choices at the value.
		if ( elm.dataset.calculatorFormat === 'pick' ) {
			var choices = [];
			try {
				choices = JSON.parse( elm.dataset.calculatorChoices || '[]' );
			} catch ( e ) {}
			var choice = choices[Math.floor( res )];
			elm.textContent = typeof choice === 'string' ? choice : '';
			return;
		}
		if ( elm.dataset.calculatorFormat === 'coins' ) {
			coins( elm, res );
			return;
		}
		// idleon.wiki: "bits" writes an amount of Gaming bits as the game does.
		if ( elm.dataset.calculatorFormat === 'bits' ) {
			bits( elm, res );
			return;
		}
		if ( elm.dataset.calculatorFormat === 'picture' ) {
			// data-calculator-picture names the file, $1 standing for the value.
			elm.textContent = '';
			elm.appendChild( picture( ( elm.dataset.calculatorPicture || '$1' ).replace( '$1', String( Math.floor( res ) ) ),
				elm.dataset.calculatorPictureSize ) );
			return;
		}
		var shown = elm.dataset.calculatorFormat === 'full' ? fullNumber( res ) : gameNumber( res );
		var note = ( elm.dataset.calculatorNote || '' ).replace( /^\{/, '' ).replace( /\}$/, '' );
		var full = Math.abs( res ) >= 1000 ? fullNumber( Math.round( res ) ) : shown;
		hover( elm, shown, full !== shown ? ( note ? note + ' = ' : '' ) + full : note );
	};

	// idleon.wiki: a per-level fill's curve as a formula on its row's level box.
	var literal = function ( value ) {
		var text = String( value );
		// idleon.wiki: from 1e21 toFixed writes an exponent too, which the parser
		// cannot read; such a number is written as m * pow(10, e).
		if ( Math.abs( value ) >= 1e21 ) {
			var parts = value.toExponential().split( 'e' );
			return '(' + literal( parseFloat( parts[0] ) ) + ' * pow(10, ' + parseInt( parts[1], 10 ) + '))';
		}
		if ( /e/i.test( text ) ) {
			text = value.toFixed( 20 ).replace( /0+$/, '' ).replace( /\.$/, '' );
		}
		return value < 0 ? '(0 - ' + text.slice( 1 ) + ')' : text;
	};
	var curveFormula = function ( data, level ) {
		// idleon.wiki: a value that depends on more than the level carries its formula over L.
		if ( data.formula ) {
			return data.formula.replace( /\bL\b/g, level );
		}
		// idleon.wiki: every kind counts from the level plus data-offset (Module:PerLevel's
		// offset); ceil adds its own inside its rounding.
		if ( data.kind !== 'ceil' && parseFloat( data.offset ) ) {
			level = '(' + level + ' + ' + literal( parseFloat( data.offset ) ) + ')';
		}
		var number = function ( key, fallback ) {
			var value = parseFloat( data[key] );
			return literal( isNaN( value ) ? fallback : value );
		};
		var per = number( 'per', 1 ), value;
		switch ( data.kind ) {
			case 'add':
				value = number( 'base', 0 ) + ' + ' + per + ' * ' + level;
				break;
			case 'addDecay':
				value = number( 'base', 0 ) + ' + adddecay(' + level + ', ' + per + ')';
				break;
			case 'decay':
				value = number( 'base', 0 ) + ' + decay(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 0 ) + ')';
				break;
			case 'power':
				// idleon.wiki: base x per^level where the fill carries a base.
				value = ( data.base ? number( 'base', 1 ) + ' * ' : '' ) + 'pow(' + per + ', ' + level + ')';
				break;
			case 'cheaper':
				value = 'cheaper(' + level + ', ' + per + ')';
				break;
			case 'decayMulti':
				return number( 'base', 0 ) + ' + decaymulti(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 0 ) + ')';
			case 'double':
				value = per + ' * ' + level + ' * pow(2, floor(' + level + ' / ' + number( 'every', 1 ) + '))';
				break;
			case 'ceil':
				value = per + ' * ceil((' + level + ' + ' + number( 'offset', 0 ) + ') / ' + number( 'every', 1 ) + ')';
				break;
			case 'intervalAdd':
				// idleon.wiki: x1 + 1 per x2 levels, the game's intervalAdd.
				value = 'intervaladd(' + level + ', ' + number( 'x1', 0 ) + ', ' + number( 'x2', 1 ) + ')';
				break;
			case 'charm':
				// idleon.wiki: a Sneaking charm's stat, min(x1 + x2 L / (50 + L), x2) + x2 L / (900 + L).
				value = 'min(' + number( 'x1', 0 ) + ' + ' + number( 'x2', 0 ) + ' * ' + level + ' / (50 + ' + level + '), ' +
					number( 'x2', 0 ) + ') + ' + number( 'x2', 0 ) + ' * ' + level + ' / (900 + ' + level + ')';
				break;
			case 'addRising':
				// idleon.wiki: the game's add with an x2: x1 a level, and x2 more each level after.
				value = number( 'x1', 0 ) + ' * ' + level + ' + ' + number( 'x2', 0 ) + ' * ' + level + ' * (' + level + ' + 1) / 2';
				break;
			default:
				return null;
		}
		if ( data.form === 'multi' ) {
			return '1 + (' + value + ') / 100';
		}
		if ( data.form === 'up' ) {
			return 'ceil(' + value + ')';
		}
		if ( data.form === 'down' ) {
			// idleon.wiki: a value the game floors.
			return 'floor(' + value + ')';
		}
		return value;
	};
	// Each fill in a row that names its level box (data-gt-level) becomes a formula
	// field on it. A fill counted by something other than the level is left as text.
	// A fill outside every row and every Module:GameTable block gets a level box of
	// its own, placed before it; a fill in a table waits for its row's box.
	var ownBoxes = 0;
	var boxOfItsOwn = function ( $content ) {
		$content.find( '.gt-per' ).each( function () {
			if ( this.closest( '[data-gt-level], .gt-table, .gt-up, .gt-ncards, .gt-cards' ) ||
				this.classList.contains( 'gtc-field' ) || this.dataset.gtBox ) {
				return;
			}
			ownBoxes++;
			var name = 'lvlfill' + ownBoxes;
			var box = document.createElement( 'span' );
			box.className = 'gtc-field';
			box.id = 'gtc-field-' + name;
			box.dataset.calculatorType = 'number';
			box.dataset.calculatorPlaceholder = 'Level';
			box.dataset.calculatorSize = '5';
			var holder = document.createElement( 'span' );
			holder.setAttribute( 'data-gt-level', name );
			this.parentNode.insertBefore( holder, this );
			holder.appendChild( box );
			holder.appendChild( document.createTextNode( ' ' ) );
			holder.appendChild( this );
			this.dataset.gtBox = name;
		} );
	};
	var levelFills = function ( $content ) {
		boxOfItsOwn( $content );
		// The row's level box: whole levels from 0 unless the page says otherwise,
		// held to its limits by clampLevel.
		$content.find( '[data-gt-level]' ).each( function () {
			var level = this.getAttribute( 'data-gt-level' );
			var box = /^[a-zA-Z_][a-zA-Z0-9_]*$/.test( level ) && this.querySelector( '#gtc-field-' + level );
			if ( !box || !box.classList.contains( 'gtc-field' ) ) {
				return;
			}
			box.classList.add( 'calculator-level' );
			if ( !box.dataset.calculatorMin ) {
				box.dataset.calculatorMin = '0';
			}
			if ( !box.dataset.calculatorStep ) {
				box.dataset.calculatorStep = '1';
			}
		} );
		$content.find( '[data-gt-level] .gt-per' ).each( function () {
			var level = this.closest( '[data-gt-level]' ).getAttribute( 'data-gt-level' );
			if ( !/^[a-zA-Z_][a-zA-Z0-9_]*$/.test( level ) || this.classList.contains( 'gtc-field' ) ||
				( this.dataset.counter && this.dataset.counter !== 'level' &&
					this.dataset.counter !== this.closest( '[data-gt-level]' ).getAttribute( 'data-gt-counter' ) ) ) {
				return;
			}
			var formula = curveFormula( this.dataset, level );
			if ( formula === null ) {
				return;
			}
			this.dataset.calculatorNote = this.textContent;
			this.dataset.calculatorType = 'plain';
			this.dataset.calculatorFormula = formula;
			if ( !this.dataset.calculatorFormat ) {
				this.dataset.calculatorFormat = 'game';
			}
			this.classList.add( 'gtc-field' );
		} );
		// idleon.wiki: each cost line becomes a field on its row's level box: the next
		// level's cost, the cost spent from 0, or the cost from the level to the max.
		$content.find( '[data-gt-level] .gt-calc-cost' ).each( function () {
			var level = this.closest( '[data-gt-level]' ).getAttribute( 'data-gt-level' );
			var cost = this.dataset.costFormula, max = parseFloat( this.dataset.costMax ), formula;
			if ( !/^[a-zA-Z_][a-zA-Z0-9_]*$/.test( level ) || !cost || this.classList.contains( 'gtc-field' ) ) {
				return;
			}
			switch ( this.dataset.costWhat ) {
				case 'next':
					formula = 'atlevel(' + level + ', ' + cost + ')';
					break;
				case 'spent':
					formula = 'sumlevels(0, ' + level + ', ' + cost + ')';
					break;
				case 'tomax':
					if ( isNaN( max ) ) {
						return;
					}
					formula = 'sumlevels(' + level + ', ' + literal( max ) + ', ' + cost + ')';
					break;
				default:
					return;
			}
			this.dataset.calculatorType = 'plain';
			this.dataset.calculatorFormula = formula;
			this.dataset.calculatorFormat = this.dataset.costFormat || 'game';
			this.classList.add( 'gtc-field' );
		} );
	};

	// A level box keeps to whole levels within its min and max, as the game does: a
	// typed 80 where the max is 50 reads 50, and the row computes there.
	var clampLevel = function ( input ) {
		if ( !input.classList || !input.classList.contains( 'calculator-level' ) || input.value === '' ) {
			return;
		}
		var value = Number( input.value );
		if ( isNaN( value ) ) {
			return;
		}
		var low = input.min === '' ? 0 : Number( input.min );
		var high = input.max === '' ? Infinity : Number( input.max );
		var kept = Math.min( high, Math.max( low, Math.floor( value ) ) );
		if ( kept !== value ) {
			input.value = String( kept );
		}
	};

	// idleon.wiki: page fields. Every field outside a gtc-container is the page's;
	// a name a scope does not define is read from them, and a change to one
	// refreshes every scope that reads it (a cauldron page's settings box).
	var pageScope = null, scopes = [];
	var refreshReaders = function ( name ) {
		for ( var i = 0; i < scopes.length; i++ ) {
			var scope = scopes[i];
			if ( scope.backlinks && scope.backlinks[name] ) {
				scope.inProgressRefresh = Object.create( null );
				scope.refresh( scope.backlinks[name] );
				scope.inProgressRefresh = undefined;
			}
		}
	};

	var setup = function ( $content ) {
		levelFills( $content );
		scopes = [];
		// We allow users to group calculator widgets inside a <div class="gtc-container"> to scope
		// ids just to that group. That way you can use a specific template multiple times on the same page.
		// (Perhaps we should turn it into a <fieldset>?).
		var containers = Array.from( $content.find( '.gtc-container' ) );
		for ( var i = 0; i < containers.length; i++ ) {
			var calc = new CalculatorWidgets( Array.from( containers[i].getElementsByClassName( 'gtc-field' ) ), containers[i] );
			scopes.push( calc );
		}
		// Anything not in a container is scoped to the page.
		var elms = Array.from( $content.find( '.gtc-field' ) );
		pageScope = new CalculatorWidgets( elms, $content[0] );

		$content.find( '.gtc-field-label').replaceWith( function() {
			var l = $( '<label>' );
			// For accessibility reasons with codex, we sometimes have to make a label with no for attribute (e.g. radiogroups)
			if ( this.dataset.for !== undefined ) {
				if (  !this.dataset.for.match( /^(?:gtcdisambig-\d+-)?gtc-field-[a-zA-Z_][a-zA-Z0-9_]*$/ ) || !$content.find( '#' + $.escapeSelector( this.dataset.for ) ).length ) {
					return this;
				}
				l.attr( 'for', this.dataset.for );
			}
			if ( this.id ) {
				l.attr( 'id', this.id );
			}
			if ( this.title ) {
				l.attr( 'title', this.title );
			}
			if ( this.style.cssText ) {
				l.attr( 'style', this.style.cssText );
			}
			if ( this.classList.contains( 'cdx-label__label' ) ) {
				mw.loader.load( '@wikimedia/codex' );
			}
			if ( this.className !== 'gtc-field-label' ) {
				var extraClass = this.dataset.calculatorClass === undefined ? '' : ' ' + this.dataset.calculatorClass;
				l.attr( 'class', this.className.replace( /(^| )gtc-field-label( |$)/g, ' ' ) + extraClass );
			}

			l.append( this.childNodes );
			return l;
		} );
	};

	var doStats = function () {
		if ( window.calculatorStatsAlreadyDone !== true ) {
			window.calculatorStatsAlreadyDone = true;
			mw.track( 'stats.mediawiki_gadget_calculator_total' );
			mw.track( 'stats.mediawiki_gadget_calculator_wiki_total', 1, { wiki: mw.config.get( 'wgDBname' ) } );
			var pageName = encodeURIComponent( mw.config.get( 'wgTitle' ).replace( / /g, '_' ) );
			// alphanumeric and underscore only.
			pageName = pageName.replace( /[^a-zA-Z0-9_]/g, '_' );
			mw.track( 'stats.mediawiki_gadget_calculator_page_total', 1, { wiki: mw.config.get( 'wgDBname' ), page: pageName, NS: mw.config.get( 'wgNamespaceNumber' ) } );
		}
	};

	var createSelect = function( elm ) {
		var sel = document.createElement( 'select' );
		var mapping;
		try {
			mapping = JSON.parse( elm.dataset.calculatorMapping );
		} catch(e) {
			console.log( "Calculator: Error processing mapping of " + elm.id + ". " + e.message );
			return sel;
		}
		if ( typeof mapping !== 'object' ) {
			console.log( "Calculator: Error processing mapping of " + elm.id + ". unexpected type" );
			return sel;
		}
		var opt;
		for ( var i in mapping ) {
			if ( typeof mapping[i] === 'object' ) {
				var optgroup = document.createElement( 'optgroup' );
				optgroup.label = i;
				sel.appendChild( optgroup );
				// Note: optgroup cannot be nested.
				for ( var j in mapping[i] ) {
					if ( typeof mapping[i][j] === 'number' || [ 'Infinity', '-Infinity', 'NaN' ].indexOf( mapping[i][j] ) !== -1 )  {
						opt = document.createElement( 'option' );
						opt.value = mapping[i][j];
						opt.appendChild( document.createTextNode( j ) );
						optgroup.appendChild( opt );
					}
				}
			} else if ( typeof mapping[i] === 'number' || [ 'Infinity', '-Infinity', 'NaN' ].indexOf( mapping[i] ) !== -1 )  {
				opt = document.createElement( 'option' );
				opt.value = mapping[i];
				opt.appendChild( document.createTextNode( i ) );
				sel.appendChild( opt );
			}
		}
		return sel;
	};

	var CalculatorWidgets = function( elms, parent ) {
		this.parent = parent;
		this.rand = Math.floor(Math.random()*1000000000);
		this.itemList = Object.create(null);
		this.elmList = Object.create(null);
		this.backlinks = Object.create(null);
		this.inProgressRefresh = undefined;
		this.clickX = this.clickY = this.clickPercentX = this.clickPercentY = NaN;
		this.clickPrevX = this.clickPrevY = this.clickPrevPercentX = this.clickPrevPercentY = NaN;
		this.clickStartX = this.clickStartY = this.clickStartPercentX = this.clickStartPercentY = NaN;
		this.clickType = NaN;
		this.clickInProgress = 0;
		this.repeatInfo = null;
		var that = this;
		var radioGroups = Object.create(null);
		this.buttonInfo = Object.create(null);
		this.mappingInput = Object.create(null);
		this.mappingOutput = Object.create(null);
		this.repeatInfo = null;

		// idleon.wiki: a table of upgrades with level boxes and cost lines holds hundreds.
		if (elms.length > 2000) {
			console.log( "Too many calculator widgets on page" );
			return;
		}
		for ( var i in elms ) {
			var elm = elms[i];
			var formula = elm.dataset.calculatorFormula;
			if ( formula && formula.length > 2000 ) {
				console.log( "Skipping element with too long formula" );
				continue;
			}
			var type = elm.dataset.calculatorType;
			var readonly = !!elm.dataset.calculatorReadonly;
			var id = elm.id.toString();
			if ( id.match( /^(?:gtcdisambig-\d+-)?gtc-field-__proto__$/ ) || elm.dataset.calculatorName === '__proto__' ) {
				// be paranoid
				throw new Error( "Invalid calculator id: " + id );
			}
			if ( !id ) {
				id = 'gtc-field-auto' + Math.floor( Math.random()*10000000 ) + 'unnamed';
			}
			if ( this.parent.classList.contains( 'gtc-container' ) && document.getElementById( id ) !== elm ) {
				// There is a duplicate id, and we are not at the top level.
				// This is not ideal, as you can't reference it using other attributes (e.g. aria-labelledby, aria-describedby) or link targets, but at least we won't label the wrong thing.
				var labelsToUpdate = this.parent.querySelectorAll( ":scope .gtc-field-label[data-for=\"" + CSS.escape( id ) + "\"]" );
				id = 'gtcdisambig-' + this.rand + '-' + id;
				for ( var l = 0; l < labelsToUpdate.length; l++ ) {
					labelsToUpdate[l].dataset.for = id;
				}
			}
			var defaultVal = ("" + elm.textContent).trim();
			if ( type === undefined || !id.match( /^(?:gtcdisambig-\d+-)?gtc-field-[a-zA-Z_][a-zA-Z0-9_]*$/ ) ) {
				console.log( "Skipping " + id );
				continue;
			}

			var formulaAST;
			try {
				formulaAST = (new Parser( formula )).parse();
			} catch( e ) {
				console.log( "Error parsing formula of " + id + ": " + e.message + ". Formula given:" + formula );
				continue;
			}
			if ( elm.className.match( /(^| )cdx-/ ) || ( elm.dataset.calculatorClass && elm.dataset.calculatorClass.match( /(^| )cdx-/ ) ) ) {
				// The input is using CSS-only codex modules. Unfortunately i think we have to load the whole thing.
				// we are going to have a flash of unstyled content no matter what we do since we are converting elements at load time, so don't worry about that.
				mw.loader.load( '@wikimedia/codex' );
			}
			if ( type !== 'plain' && type !== 'passthru' ) {
				var input = type === 'select' ? createSelect( elm ) : document.createElement( 'input' );
				input.className = 'gtc-field-live';
				if ( elm.className !== 'gtc-field' ) input.className += ' ' + elm.className.replace( /(^| )gtc-field($| )/g, ' ' );
				input.readOnly = readonly;
				// If defaultVal is empty, we start the textbox value out as empty instead of NaN.
				if ( defaultVal !== '' ) {
					input.value = convertFloat(defaultVal);
				}
				input.style.cssText = elm.style.cssText; // This should be safe because elm's css was sanitized by MW
				if ( elm.dataset.calculatorSize ) {
					var size = parseInt( elm.dataset.calculatorSize );
					input.size = size;
					// Browsers are pretty inconsistent so also set as css
					// Firefox shows a number selector that seems to always be 20px wide regardless of font.
					// Chrome shows the selector only on hover.
					// idleon.wiki: the theme draws boxes border-box, so a sized box also holds its
					// padding and border (18px).
					input.style.width = 'calc(' + size + 'ch + ' + ( type === 'number' ? 38 : 18 ) + 'px)';
				}
				// Add css class, but only if the gadget is enabled.
				if ( elm.dataset.calculatorClass ) input.className += ' ' + elm.dataset.calculatorClass;
				if ( elm.dataset.calculatorSize ) input.size = elm.dataset.calculatorSize;
				if ( elm.dataset.calculatorMax ) input.max = elm.dataset.calculatorMax;
				if ( elm.dataset.calculatorMin ) input.min = elm.dataset.calculatorMin;
				if ( elm.dataset.calculatorPlaceholder ) input.placeholder = elm.dataset.calculatorPlaceholder;
				if ( elm.dataset.calculatorStep ) input.step = elm.dataset.calculatorStep;
				if ( elm.dataset.calculatorPrecision ) input.dataset.calculatorPrecision = elm.dataset.calculatorPrecision;
				if ( elm.dataset.calculatorExponentialPrecision ) input.dataset.calculatorExponentialPrecision = elm.dataset.calculatorExponentialPrecision;
				if ( elm.dataset.calculatorDecimals ) input.dataset.calculatorDecimals = elm.dataset.calculatorDecimals;
				if ( elm.dataset.calculatorNanText ) input.dataset.calculatorNanText = elm.dataset.calculatorNanText;
				if ( type === 'radio' ) {
					// Name is primarily for radio groups. Prefix to prevent dom clobbering or in case it ends up in a form somehow. Add rand to make unique between scoping containers
					if ( elm.dataset.calculatorName ) input.name = 'gtcgadget-' + this.rand + '-' + elm.dataset.calculatorName;
					if ( radioGroups[elm.dataset.calculatorName] === undefined ) {
						radioGroups[elm.dataset.calculatorName] = [];
					}
					radioGroups[elm.dataset.calculatorName][radioGroups[elm.dataset.calculatorName].length] = id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' );
				}
				if ( elm.dataset.calculatorInputmode ) input.inputMode = elm.dataset.calculatorInputmode;
				if ( elm.dataset.calculatorEnterkeyhint ) input.enterKeyHint = elm.dataset.calculatorEnterkeyhint;
				if ( elm.getAttribute( 'aria-describedby' ) !== null ) input.setAttribute( 'aria-describedby', elm.getAttribute( 'aria-describedby' ) );
				if ( elm.getAttribute( 'aria-labelledby' ) !== null ) input.setAttribute( 'aria-labelledby', elm.getAttribute( 'aria-labelledby' ) );
				if ( elm.getAttribute( 'aria-label' ) !== null ) input.setAttribute( 'aria-label', elm.getAttribute( 'aria-label' ) );
				if ( elm.getAttribute( 'aria-owns' ) !== null ) input.setAttribute( 'aria-owns', elm.getAttribute( 'aria-owns' ) );
				if ( elm.getAttribute( 'aria-flowto' ) !== null ) input.setAttribute( 'aria-flowto', elm.getAttribute( 'aria-flowto' ) );
				if ( elm.getAttribute( 'role' ) !== null ) input.setAttribute( 'role', elm.getAttribute( 'role' ) );
				// To support only setting the role if gadget is enabled
				if ( elm.dataset.calculatorAriaRole ) input.setAttribute( 'role', elm.dataset.calculatorAriaRole );
				if ( ['true', 'false'].indexOf( elm.dataset.calculatorAriaAtomic ) !== -1 ) input.setAttribute( 'aria-atomic', elm.dataset.calculatorAriaAtomic );
				if ( elm.dataset.calculatorAriaRelevant ) input.setAttribute( 'aria-relevant', elm.dataset.calculatorAriaRelevant );


				if ( ['off', 'polite', 'assertive'].indexOf( elm.dataset.calculatorAriaLive ) !== -1 ) {
					input.setAttribute( 'aria-live', elm.dataset.calculatorAriaLive );
				} else {
					// We treat invalid values as set nothing, which inherits from parent which is different than setting off. This allows user to override
					// We also set a default of polite for cells with a formula
					if ( formula ) {
						input.setAttribute( 'aria-live', 'polite' );
					}
				}
				if ( type === 'number' || type === 'text' || type === 'radio' || type === 'checkbox' || type === "hidden" || type === "range" ) {
					input.type = type;
				}
				if ( type === 'select' ) {
					if ( elm.dataset.calculatorValue ) {
						// Allow people to override the default value for select with attribute, as the value might not be a good non-js fallback.
						input.value = elm.dataset.calculatorValue;
					}
				}
				if ( type === 'radio' || type === 'checkbox' ) {
					input.onchange = this.changeHandler.bind(this); // some browsers dont fire oninput for checkboxes/radio
					if ( elm.dataset.calculatorChecked === 'true' || elm.dataset.calculatorChecked === '1' ) {
						input.checked = true;
					} else if ( elm.dataset.calculatorChecked === 'false' || elm.dataset.calculatorChecked === '0' ) {
						input.checked = false;
					} else if ( !isNaN( defaultVal ) && !almostEquals( defaultVal, 0 ) ) {
						// If all else fails, use the default value to decide if it is checked
						input.checked = true;
					}
					// Allow user to set a different checked value other than 1. This will be the value when checked by human, but not neccesarily if by formula
					// We use a specific data-calculator-value if set and true, otherwise we use the defaultVal (text firstChild) if true, and 1 as a last resort.
					var checkValue = convertFloat( elm.dataset.calculatorValue || '' );
					if ( !isNaN( checkValue ) && !almostEquals( checkValue, 0 ) ) {
						input.value = checkValue;
						input.dataset.calculatorValue = checkValue;
					} else if ( !isNaN( defaultVal ) && !almostEquals( defaultVal, 0 ) ) {
						input.value = defaultVal;
						input.dataset.calculatorValue = defaultVal;
					} else {
						input.value = 1;
						input.dataset.calculatorValue = 1;
					}
				}
				if ( elm.dataset.calculatorMapping && type === 'text') {
					this.processMapping( elm.dataset.calculatorMapping, id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' ) );
				}

				input.id = id;
				if ( type === 'number' || type === 'text' ) {
					calcMark( elm, input );
					growWithDigits( elm, input );
				} else {
					elm.replaceWith( input );
				}
				elm = input;
				input.addEventListener( 'input', this.changeHandler.bind(this) );
			} else {
				elm.classList.remove( 'gtc-field' );
				elm.classList.add( 'gtc-field-live' );
				if ( elm.dataset.calculatorClass ) elm.className += ' ' + elm.dataset.calculatorClass;
				if ( ['off', 'polite', 'assertive' ].indexOf( elm.dataset.calculatorAriaLive ) !== -1 ) {
					elm.setAttribute( 'aria-live', elm.dataset.calculatorAriaLive );
				} else if ( formula && type !== 'passthru' && !elm.dataset.calculatorAriaLive ) {
					// Announce plain outputs by default, but allow user to override. Treat invalid value as do not set, since not setting is slightly different then the value off.
					elm.setAttribute( 'aria-live', 'polite' );
				}
				if ( ['true', 'false'].indexOf( elm.dataset.calculatorAriaAtomic ) !== -1 ) elm.setAttribute( 'aria-atomic', elm.dataset.calculatorAriaAtomic );
				// Support either directly setting role or using data attribute, in case people only want to set the role in the JS case.
				if ( elm.dataset.calculatorAriaRole ) elm.setAttribute( 'role', elm.dataset.calculatorAriaRole );
				if ( elm.dataset.calculatorAriaRelevant ) elm.setAttribute( 'aria-relevant', elm.dataset.calculatorAriaRelevant );

				if ( elm.id === '' ) {
					elm.id = id;
				}
				if ( elm.dataset.calculatorMapping && type === 'plain') {
					this.processMapping( elm.dataset.calculatorMapping, id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' ) );
				}
			}
			var itemId = id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' );
			this.itemList[itemId] = formulaAST;
			this.elmList[itemId] = elm;
		}
		this.backlinks = buildBacklinks( this.itemList, radioGroups );
		if ( this.parent.dataset.calculatorRefreshOnLoad && this.parent.dataset.calculatorRefreshOnLoad === 'true' ) {
			this.inProgressRefresh = Object.create(null);
			var unsetBusy = this.setBusy();
			this.refresh( Object.keys( this.itemList ).filter( function (a) { return !(that.itemList[a] instanceof Null); } ) );
			this.inProgressRefresh = undefined;
			unsetBusy();
		}
		this.setupButtons();
	};

	// MappingText is a json blob of {"some string": number}
	// Used to map between numbers <-> strings during input/output.
	// idleon.wiki: every box the gadget makes follows the skin: a typed box or a list
	// takes the chip's surface, border and radius and the text's font and colour; a
	// tick box, a choice or a slider takes the accent colour. A page's own style on a
	// field (a width, a weight) still wins.
	var THEME = 'input.gtc-field-live[type=number],input.gtc-field-live[type=text],select.gtc-field-live{' +
		'box-sizing:border-box;font:inherit;color:inherit;background-color:var(--base-1);' +
		'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 8px;line-height:1.4;max-width:100%}' +
		'input.gtc-field-live:focus,select.gtc-field-live:focus{outline:none;border-color:var(--accent-1)}' +
		'input.gtc-field-live::placeholder{color:inherit;opacity:0.5}' +
		'input.gtc-field-live[type=checkbox],input.gtc-field-live[type=radio],input.gtc-field-live[type=range]' +
		'{accent-color:var(--accent-1)}';
	var theme = document.createElement( 'style' );
	theme.textContent = THEME;
	document.head.appendChild( theme );
	// idleon.wiki: a box the reader types into (number or text) carries the calculator
	// mark: a small calculator drawn inside the box at its left, in the box's own text
	// colour so it follows the skin. The box gains the mark's room on its left; a box
	// given a width as a whole (border-box) grows by that room, so its digits keep
	// theirs; a box at its natural width takes the room outside it. The box and its
	// mark sit in a label, never a span: the site's `.tooltip > span` rules hide and
	// move a tooltip's span children, and a box can be one.
	var MARK = '<svg viewBox="0 0 16 16" width="100%" height="100%" aria-hidden="true" focusable="false"' +
		' fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">' +
		'<rect x="3" y="1.5" width="10" height="13" rx="2"/><rect x="5.2" y="3.6" width="5.6" height="2.6" rx=".6"/>' +
		'<g fill="currentColor" stroke="none"><circle cx="6.2" cy="9" r=".9"/><circle cx="9.8" cy="9" r=".9"/>' +
		'<circle cx="6.2" cy="12" r=".9"/><circle cx="9.8" cy="12" r=".9"/></g></svg>';
	var calcMark = function ( elm, input ) {
		var holder = document.createElement( 'label' );
		holder.className = 'gtc-mark';
		holder.style.cssText = 'position:relative;display:inline-block;max-width:100%;margin:0;padding:0;' +
			'font:inherit;cursor:auto';
		var mark = document.createElement( 'span' );
		mark.className = 'gtc-mark-icon';
		mark.innerHTML = MARK;
		elm.replaceWith( holder );
		holder.appendChild( mark );
		holder.appendChild( input );
		var style = getComputedStyle( input );
		var size = Math.round( parseFloat( style.fontSize ) || 13 );
		var left = parseFloat( style.borderLeftWidth ) || 0;
		var room = size + 10 - ( parseFloat( style.paddingLeft ) || 0 );
		mark.style.cssText = 'position:absolute;top:50%;display:flex;pointer-events:none;opacity:0.6;' +
			'left:' + ( left + 6 ) + 'px;width:' + size + 'px;height:' + size + 'px;margin-top:' + ( -size / 2 ) + 'px;' +
			'color:' + style.color;
		if ( room <= 0 ) {
			return;
		}
		if ( style.boxSizing === 'border-box' && input.style.width ) {
			input.style.width = 'calc(' + input.style.width + ' + ' + room + 'px)';
		}
		input.style.paddingLeft = ( size + 10 ) + 'px';
	};
	// idleon.wiki: a box given a width (a level box, a sized field) is drawn for its
	// digits: data-calculator-size, else as many as its max has, else 3. Typed past
	// them it widens a digit at a time, up to GROW_TO digits; past that it scrolls.
	var GROW_TO = 6;
	var growWithDigits = function ( elm, input ) {
		if ( !input.style.width ) {
			return;
		}
		var max = parseInt( elm.dataset.calculatorMax || '', 10 );
		var digits = parseInt( elm.dataset.calculatorSize || '', 10 ) ||
			Math.max( 2, isNaN( max ) ? 3 : String( Math.abs( max ) ).length );
		var cap = Math.max( GROW_TO, digits );
		var width = input.style.width;
		var fit = function () {
			var extra = Math.min( input.value.length, cap ) - digits;
			input.style.width = extra > 0 ? 'calc(' + width + ' + ' + extra + 'ch)' : width;
		};
		input.addEventListener( 'input', fit );
		fit();
	};

	CalculatorWidgets.prototype.processMapping = function ( mappingText, itemId ) {
		var mapping;
		try {
			mapping = JSON.parse( mappingText );
		} catch(e) {
			console.log( "Calculator: Error processing mapping of " + itemId + ". " + e.message );
			return;
		}
		if ( typeof mapping !== 'object' ) {
			console.log( "Calculator: Error processing mapping of " + itemId + ". unexpected type" );
			return;
		}

		this.mappingInput[itemId] = mapping;
		var mapOut = Object.create(null);
		for (var i in mapping) {
			if ( typeof mapping[i] === 'number' || [ 'default', 'Infinity', '-Infinity', 'NaN' ].indexOf( mapping[i] ) !== -1 ) {
				mapOut[mapping[i]] = i;
			}
		}
		this.mappingOutput[itemId] = mapOut;
	};

	CalculatorWidgets.prototype.stopRepeat = function () {
		if ( this.repeatInfo ) {
			if ( this.repeatInfo.cancelIdentifier ) {
				// If until param is immediately true, the interval may not have been set yet.
				window.clearInterval( this.repeatInfo.cancelIdentifier );
			}
			var id = this.repeatInfo.id;
			this.repeatInfo = null;
			this.inProgressRefresh = Object.create(null);
			var unsetBusy = this.setBusy();
			this.refresh( [ '--timer-active', '--timer-active-' + id, '--timer-iteration', '--timer-iteration-' + id ] );
			this.inProgressRefresh = undefined;
			unsetBusy();
		}
		this.repeatInfo = null;
	};

	CalculatorWidgets.prototype.startRepeat = function (maxIterations, id) {
		if ( this.repeatInfo ) {
			console.log( "Calculator: Trying to start a repeat when one is already in progress. This should not happen" );
		}
		this.repeatInfo = {
			maxIterations: maxIterations,
			iterationsSoFar: 0,
			cancelIdentifier: null,
			timeStart: Date.now(),
			id: id
		};
		// Not 100% clear if we should immediately refresh or wait for after first iteration.
		if ( this.inProgressRefresh ) {
			console.log( "Calculator: Refresh already in progress. This probably indicates a bug" );
		} else {
			this.inProgressRefresh = Object.create(null);
		}
		var unsetBusy = this.setBusy();
		this.refresh( [ '--timer-active', '--timer-active-' + id, '--timer-iteration', '--timer-iteration-' + id ] );
		this.inProgressRefresh = undefined;
		unsetBusy();
	};

	CalculatorWidgets.prototype.incrementRepeatIteration = function (until) {
		this.repeatInfo.iterationsSoFar++;
		if ( this.repeatInfo.iterationsSoFar > this.repeatInfo.maxIterations ) {
			this.stopRepeat();
			return false;
		}
		if ( until ) {
			var untilRes = this.evaluate( until );
			if ( !isNaN( untilRes ) && !almostEquals( untilRes, 0 ) ) {
				this.stopRepeat();
				return false;
			}
		}
		// Update fields that depend on the iteration number
		var id = this.repeatInfo.id;
		if ( this.inProgressRefresh ) {
			console.log( "Calculator: Refresh already in progress. This probably indicates a bug" );
		} else {
			this.inProgressRefresh = Object.create(null);
		}
		var unsetBusy = this.setBusy();
		this.refresh( [ '--timer-iteration', '--timer-iteration-' + id ] );
		this.inProgressRefresh = undefined;
		unsetBusy();
		return true;
	};

	var convertEventTypeToNumber = function ( type ) {
		switch( type ) {
			case 'pointerdown':
				return 1;
			case 'pointermove':
				return 2;
			case 'pointerup':
			case 'click':
				return 3;
			case 'pointerleave':
				return 4;
			default:
				throw new Error( "Unrecognized event type: " + type );
		}
	};

	var updateClick = function(calc) {
		if ( calc.inProgressRefresh ) {
			console.log( "Calculator: Refresh already in progress. This probably indicates a bug" );
		} else {
			calc.inProgressRefresh = Object.create(null);
		}
		var unsetBusy = calc.setBusy();
		calc.refresh( [ '--click' ] );
		calc.inProgressRefresh = undefined;
		unsetBusy();
	};

	// Handler for click events on button.
	var makeButtonCallback  = function ( calc, forElms, formulaASTs, repeat, maxIterations, toggle, until ) {
		return function buttonCallback (event) {
			if ( event.type !== 'click' ) {
				if ( !event.isPrimary || ( !calc.clickInProgress && event.type !== 'pointerdown' ) ) {
					return; // Skip secondary pointers.
				}
			}
			event.preventDefault();
			doStats();
			var unsetBusy = calc.setBusy(); // stopping previous repeats might have side effects so set busy.
			if ( toggle && calc.repeatInfo && calc.repeatInfo.id === event.currentTarget.id ) {
				// If we click a toggle button a second time, all we do is stop the repeat.
				calc.stopRepeat();
				unsetBusy();
				return;
			}
			if ( maxIterations !== undefined || repeat !== undefined ) {
				// Only one repeating callback allowed at a time.
				calc.stopRepeat();
				if ( maxIterations > 1 ) {
					// Start a new repeat
					calc.startRepeat( maxIterations, event.currentTarget.id );
				}
			}
			var doStuff = function(event) {
				var unsetBusyInner = calc.setBusy();
				var stillGoing = true;
				if ( calc.repeatInfo ) {
					stillGoing = calc.incrementRepeatIteration(until);
				}
				if ( stillGoing ) {
					for ( var i = 0; i < forElms.length; i++ ) {
						if ( !formulaASTs[i] || !forElms[i] ) {
							console.log( "Skipping button update due to invalid formula or for attribute" );
							continue;
						}
						var res = calc.evaluate( formulaASTs[i] );
						calc.setValue( forElms[i], res );
						forElms[i].dispatchEvent( new InputEvent( 'input' ) );
					}
				}
				unsetBusyInner();
			};
			if ( maxIterations === undefined || maxIterations >= 1 ) {
				// click coordinates can be negative or > 100% if user clicked border
				if ( calc.clickInProgress ) {
					calc.clickPrevX = calc.clickX;
					calc.clickPrevY = calc.clickY;
					calc.clickPrevPercentX = calc.clickPercentX;
					calc.clickPrevPercentY = calc.clickPercentY;
				}
				if ( event.type === 'pointerdown' ) {
					// This ensures better consistency between mouse and touchscreen.
					event.currentTarget.setPointerCapture( event.pointerId );
				}
				if ( event.type !== 'pointerleave' ) {
					// The coordinates returned for pointerleave events are inconsistent.
					// Especially in firefox when a context menu is opened from right click.
					calc.clickX = event.offsetX; 
					calc.clickY = event.offsetY;
					calc.clickPercentX = 100*event.offsetX/event.currentTarget.clientWidth;
					calc.clickPercentY = 100*event.offsetY/event.currentTarget.clientHeight;
					calc.clickInProgress = 1;
				}
				calc.clickType = convertEventTypeToNumber( event.type );
				if ( event.type === 'click' || event.type === 'pointerdown' ) {
					calc.clickPrevX = calc.clickStartX = calc.clickX;
					calc.clickPrevY = calc.clickStartY = calc.clickY;
					calc.clickPrevPercentX = calc.clickStartPercentX = calc.clickPercentX;
					calc.clickPrevPercentY = calc.clickStartPercentY = calc.clickPercentY;
				}
				updateClick(calc);
				doStuff();
				// We are done with the click events.
				if ( calc.clickType >= 3 ) {
					calc.clickX = calc.clickY = calc.clickPercentX = calc.clickPercentY = NaN;
					calc.clickPrevX = calc.clickPrevY = calc.clickPrevPercentX = calc.clickPrevPercentY = NaN;
					calc.clickStartX = calc.clickStartY = calc.clickStartPercentX = calc.clickStartPercentY = NaN;
					calc.clickInProgress = 0;
					calc.clickType = NaN;
					updateClick(calc);
				}
			}
			unsetBusy();
			// repeatInfo will be null if until formula evaluates to true on first iteration
			if ( calc.repeatInfo && maxIterations > 1 && repeat >= 500 ) {
				calc.repeatInfo.cancelIdentifier = window.setInterval( doStuff, repeat );
			}
		};
	};

	var connectButtonToFormula = function ( calc, $button, forAttr, formulaAttr, repeatDuration, maxIterations, toggle, untilAttr, draggable ) {
		// The intended use case for repeats is something like a chess board that automatically plays the next move.
		// We don't want it to be used for animation or otherwise harm performance, so we limit to once per 500ms and
		// only allow one repeat per container to be active at a time.
		if ( repeatDuration !== undefined ) {
			repeatDuration = Math.max( 500, Math.ceil(parseFloat( repeatDuration )*1000 ) );
			if ( isNaN( repeatDuration ) ) {
				repeatDuration = undefined;
			}
		}
		if ( toggle === 'false' ) {
			toggle = false;
		}
		// If neither repeatDuration or maxIterations is set then the button is normal and does not repeat but does not cancel
		// if repeatDuration is set and no maxIterations, then maxIterations is infinite
		// If maxIterations is 0, then this cancels the current repeat without doing anything
		// If maxIterations is 1, then cancel but do normal button op (but don't repeat)
		if ( maxIterations !== undefined ) {
			maxIterations = parseInt( maxIterations );
		} else if( repeatDuration ) {
			maxIterations = Infinity;
		}
		if ( typeof forAttr !== 'string' || typeof formulaAttr !== 'string' ) {
			// Nothing to do. Skip.
			return;
		}
		if ( formulaAttr.length > 2000 ||  (untilAttr && untilAttr.length > 2000 ) ) {
			console.log( "Skipping button with too long formula" );
			return;
		}
		var until = null;
		try {
			until = (new Parser( untilAttr )).parse();
		} catch( e ) {
				console.log( "Calculator: Error parsing until formula of button " + $button[0].id + ": " + e.message );
		}
		var forList = forAttr.split( ';' );
		var formulaList = formulaAttr.split( ';' );
		var forElms = [];
		var formulaASTs = [];
		for ( var i = 0; i < forList.length; i++ ) {
			if (formulaList[i] === undefined) {
				break;
			}
			forElms[i] = calc.elmList[forList[i]];
			try {
				formulaASTs[i] = (new Parser( formulaList[i] )).parse();
			} catch( e ) {
				formulaASTs[i] = null;
				console.log( "Calculator: Error parsing formula of button " + $button[0].id + " for " + forList[i] + ": " + e.message );
			}
		}
		if ( draggable ) {
			$button[0].addEventListener( 'pointerdown', makeButtonCallback( calc, forElms, formulaASTs, repeatDuration, maxIterations, toggle, until ) );
			$button[0].addEventListener( 'pointerup', makeButtonCallback( calc, forElms, formulaASTs, repeatDuration, maxIterations, toggle, until ) );
			$button[0].addEventListener( 'pointerleave', makeButtonCallback( calc, forElms, formulaASTs, repeatDuration, maxIterations, toggle, until ) );
			$button[0].addEventListener( 'pointermove', makeButtonCallback( calc, forElms, formulaASTs, repeatDuration, maxIterations, toggle, until ) );
		} else {
			$button[0].addEventListener( 'click', makeButtonCallback( calc, forElms, formulaASTs, repeatDuration, maxIterations, toggle, until ) );
		}
	};

	CalculatorWidgets.prototype.connectButtonDisable = function ( button, formula ) {
		if ( formula === '' || formula === '0' || formula === 'false' ) {
			return;
		}
		if ( formula.length > 2000 ) {
			console.log( "Calculator: Disable formula for button " + button.id + " is too long" );
			return;
		}
		var formulaAST;
		try {
			formulaAST = (new Parser( formula )).parse();
		} catch( e ) {
			console.log( "Error parsing disable formula of button " + button.id + ": " + e.message );
			return;
		}
		this.buttonInfo[button.id] = {
			elm: button,
			formula: formulaAST,
		};
		// Add disabled formula's dependencies to the dependency tree.
		var idents = getIdentifiers( formulaAST );
		var that = this;
		var item = '--button-disable-' + button.id;
		idents.forEach( function (ident) {
			if ( !that.backlinks[ident] ) {
				that.backlinks[ident] = [];
			}
			that.backlinks[ident].push( item );
		} );

		// Now set the initial value.
		var curValue = this.evaluate( formulaAST );
		if ( !isNaN( curValue ) && !almostEquals( curValue, 0 ) ) {
			button.disabled = true;
		}
	};

	CalculatorWidgets.prototype.setupButtons = function() {
		var calc = this;
		$( this.parent ).find( '.gtc-field-button' ).replaceWith( function () {
			var b = $( '<button type="button">' );
			if ( this.id && this.id !== '__proto__' ) {
				b.attr( 'id', this.id );
			} else {
				b.attr( 'id', 'gtc-button-' + Math.ceil(Math.random()*100000000000) );
			}
			if ( this.title ) {
				b.attr( 'title', this.title );
			}
			if ( this.style.cssText ) {
				b.attr( 'style', this.style.cssText );
			}
			if ( this.classList.contains( 'cdx-button' ) ) {
				mw.loader.load( '@wikimedia/codex' );
			}
			if ( this.className !== 'gtc-field-button' ) {
				var extraClass = this.dataset.calculatorClass === undefined ? '' : ' ' + this.dataset.calculatorClass;
				b.attr( 'class', this.className.replace( /(^| )gtc-field-button( |$)/g, ' ' ) + extraClass );
			}
			if ( this.dataset.calculatorAlt ) {
				b.attr( 'aria-label', this.dataset.calculatorAlt );
			}
			if ( this.dataset.calculatorAriaLive ) {
				b.attr( 'aria-live', this.dataset.calculatorAriaLive );
			}
			if ( this.getAttribute( 'role' ) ) {
				b.attr( 'role', this.getAttribute( 'role' ) );
			}
			if ( this.getAttribute( 'aria-owns' ) ) {
				b.attr( 'aria-owns', this.getAttribute( 'aria-owns' ) );
			}
			if ( this.getAttribute( 'aria-flowto' ) ) {
				b.attr( 'aria-flowto', this.getAttribute( 'aria-flowto' ) );
			}
			if ( this.dataset.calculatorDisabled !== undefined ) {
				// TODO: Would be cool if this was a formula.
				if ( this.dataset.calculatorDisabled === 'true' || this.dataset.calculatorDisabled === '1' ) {
					// Simple case
					b.attr( 'disabled', true );
				} else {
					calc.connectButtonDisable( b[0], this.dataset.calculatorDisabled );
				}
			}
			// This will be a no-op if no formula or for specified.
			connectButtonToFormula(
				calc,
				b,
				this.dataset.calculatorFor,
				this.dataset.calculatorFormula,
				this.dataset.calculatorDelay,
				this.dataset.calculatorMaxIterations,
				this.dataset.calculatorToggle,
				this.dataset.calculatorUntil
			);

			b.append( this.childNodes );
			return b;
		} );
		// This is meant to allow image map type things.
		$( this.parent ).find( '.gtc-field-buttonraw' ).each( function () {
			if (!this.id || this.id === '__proto__') {
				this.id = 'gtc-button-' + Math.ceil(Math.random()*100000000000);
			}
			// Make sure we do not process twice.
			this.classList.remove( 'gtc-field-buttonraw' );
			connectButtonToFormula(
				calc,
				$(this),
				this.dataset.calculatorFor,
				this.dataset.calculatorFormula,
				this.dataset.calculatorDelay,
				this.dataset.calculatorMaxIterations,
				this.dataset.calculatorToggle,
				this.dataset.calculatorUntil,
				this.classList.contains( 'gtc-field-buttondraggable' )
			);
		} );
	};

	CalculatorWidgets.prototype.changeHandler = function(e) {
		// idleon.wiki: a level box keeps to its limits and to whole levels.
		clampLevel( e.target );
		this.inProgressRefresh = Object.create(null);
		var unsetBusy = this.setBusy();
		doStats();
		e.target.removeAttribute( 'data-calculator-real-value' );
		var itemId = e.target.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' );
		var itemsToRefresh = [ this.backlinks[itemId] ];
		this.inProgressRefresh[itemId] = true;
		this.setValueProperties( e.target, getValueOfElm( e.target, this.mappingInput[e.target.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' )] ) );

		var staritem = itemId.replace( /[0-9]+$/, '*' );
		if ( itemId.match( /[0-9]+$/ ) && this.backlinks[staritem]  ) {
			this.inProgressRefresh[staritem] = true;
			itemsToRefresh.push( this.backlinks[staritem] );
		}

		this.refresh( itemsToRefresh.flat() );
		this.inProgressRefresh = undefined;
		unsetBusy();
		// idleon.wiki: a page field's change reaches every scope that reads it.
		if ( this === pageScope ) {
			refreshReaders( itemId );
		}
	};

	// The subset of formatting that still returns a float-like thing.
	// input type=number generally expects something that looks like a float (However if given "1.200" it will preserve the 0's)
	var formatNumeric = function( n, options ) {
		if ( typeof n !== "number" ) {
			return n;
		}
		if ( !isNaN( parseInt( options.calculatorDecimals ) ) ) {
			return n.toFixed( parseInt( options.calculatorDecimals ) );
		}
		if ( !isNaN( parseInt( options.calculatorPrecision ) ) ) {
			return n.toPrecision( parseInt( options.calculatorPrecision ) );
		}
		if ( !isNaN( parseInt( options.calculatorExponentialPrecision ) ) ) {
			return n.toExponential( parseInt( options.calculatorExponentialPrecision ) );
		}
		return n;
	};
	var format = function ( n, options, mapping ) {
		var res = n.toString();
		if ( typeof n !== "number" ) {
			return res;
		}
		if ( mapping && mapping[n] ) {
			return mapping[n];
		}
		if ( mapping && mapping['default'] !== undefined ) {
			return mapping['default'];
		}
		if ( isNaN( n ) ) {
			return options.calculatorNanText ? options.calculatorNanText : '?';
		}
		if ( !isNaN( parseInt( options.calculatorDecimals ) ) ) {
			res = n.toFixed( parseInt( options.calculatorDecimals ) );
		}
		if ( !isNaN( parseInt( options.calculatorPrecision ) ) ) {
			res = n.toPrecision( parseInt( options.calculatorPrecision ) );
		}
		if ( !isNaN( parseInt( options.calculatorExponentialPrecision ) ) ) {
			res = n.toExponential( parseInt( options.calculatorExponentialPrecision ) );
		}

		res = res.replace( /e([+-])([0-9]+)$/, function (m, sign, exp) {
			var tmp = "×10";
			if ( sign === '-' ) {
				tmp += '⁻';
			}
			tmp += exp.replace( /[0-9]/g, function (m) {
				return [ '⁰', '¹', '²', '³', '⁴', '⁵', '⁶', '⁷', '⁸', '⁹' ][m];
			} );
			return tmp;
		} );
		return res;
	};

	CalculatorWidgets.prototype.setValuePropertiesSpecialPurpose = function( id ) {
		// Maybe in future we should set CSS variables for each special purpose item. Not sure if that would be useful.
		if ( id.match( /^--button-disable-.+/ ) ) {
			var buttonId = id.substring(17);
			if ( this.buttonInfo[buttonId] ) {
				var res = this.evaluate( this.buttonInfo[buttonId].formula );
				this.buttonInfo[buttonId].elm.disabled = !isNaN( res ) && !almostEquals( res, 0 );
			} else {
				console.log( 'Tried to refresh disable status for ' + buttonId + ' but there is no such button.' );
			}
		}
		return;
	};

	// Set a data attribute, classes, etc. For ease of targeting via CSS.
	CalculatorWidgets.prototype.setValueProperties = function ( elm, value ) {
			var itemId = elm.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' );
			elm.dataset.calculatorFieldValue = value.toFixed(5);
			if ( !itemId.match( /^auto\d\d\d\d+unnamed$/ ) ) {
				this.parent.style.setProperty( '--gtc-' + itemId, value );
			}
			if ( !isNaN( value ) && !almostEquals( value, 0 ) ) {
				elm.classList.remove( 'calculator-value-false' );
				elm.classList.add( 'calculator-value-true' );
			} else {
				elm.classList.remove( 'calculator-value-true' );
				elm.classList.add( 'calculator-value-false' );
			}
	};

	CalculatorWidgets.prototype.refresh = function (itemIds) {
		var i;
		// Based on https://en.wikipedia.org/wiki/Topological_sorting#Depth-first_search
		var permMarks = Object.create(null);
		var tempMarks =  Object.create(null);
		var topList = [];
		var that = this;
		if ( !itemIds ) {
			return;
		}
		var visit = function( item ) {
			var i;
			if ( permMarks[item] ) {
				return;
			}
			if ( tempMarks[item] ) {
				if ( !item.match( /^--radio-/ ) ) {
					// Loops are expected for radio buttons.
					console.log( "Loop detected in calculator. '" + item + "' may not be updated properly. (This is expected for radio buttons)" );
				}
				return;
			}
			tempMarks[item] = true;
			for ( i = 0; that.backlinks[item] && i < that.backlinks[item].length; i++ ) {
				visit(that.backlinks[item][i]);
			}
			// Special case for index()
			if ( item.match( /[0-9]+$/ ) ) {
				var staritem = item.replace( /[0-9]+$/, '*' );
				for (  i = 0; that.backlinks[staritem] && i < that.backlinks[staritem].length; i++ ) {
					visit(that.backlinks[staritem][i]);
				}
			}
			permMarks[item] = true;
			topList.push(item); // later we iterate backwards through this list.
		};
		for ( i = 0; i < itemIds.length; i++ ) {
			if ( itemIds[i] !== undefined ) {
				visit( itemIds[i] );
			}
		}

		for ( i = topList.length - 1; i >= 0; i-- ) {
			var itemId = topList[i];
			if ( this.inProgressRefresh[itemId] ) {
				// It is expected radio buttons loop, since they are depend on each other. If you check one, the others uncheck.
				if ( this.elmList[itemId].type !== 'radio' ) {
					console.log( "Loop Detected! Skipping " + itemId );
				}
				continue;
			}
			if ( itemId.match( /^--/ ) ) {
				// A special purpose identifier
				this.setValuePropertiesSpecialPurpose( itemId );
				this.inProgressRefresh[itemId] = true;
				continue;
			} else if ( !this.itemList[itemId] || this.itemList[itemId] instanceof Null ) {
				// This mostly should not happen but might if refresh on page load is set or with radio buttons.
				var elm = this.elmList[itemId];
				this.setValueProperties( elm, getValueOfElm( elm, this.mappingInput[itemId] ) );
				if ( this.elmList[itemId].type !== 'radio' ) {
					console.log( "Tried to refresh field " + itemId + " with no formula" );
				}
				continue;
			}
			this.inProgressRefresh[itemId] = true;
			var elm = this.elmList[itemId];
			// Special handling for radio buttons to prevent loops from indirect clicks.
			// If someone clicked a different radio button, we want to refresh dependencies of the unclicked button that is now deselected
			// but we don't want to re-evaluate its formula which might reselect it.
			if ( elm.type === 'radio' && this.inProgressRefresh['--radio-' + elm.name.replace( /^gtcgadget-\d+-/, '' )] ) {
				this.setValueProperties( elm, getValueOfElm( elm, this.mappingInput[itemId] ) );
				continue;
			}

			var res = this.evaluate( this.itemList[itemId] );
			this.setValue( elm, res );
		}
	};

	CalculatorWidgets.prototype.setValue = function( elm, res ) {
		this.setValueProperties( elm, res );
		var mappingOut = this.mappingOutput[elm.id.replace( /^(?:gtcdisambig-\d+-)?gtc-field-/, '' )]
		if ( elm.tagName === 'INPUT' ) {
			if ( elm.type === 'range' ) {
				elm.value = res;
			} else if ( elm.type === 'number' ) {
				// We support some formatting types but not others
				// as browser still expects this to be a number.
				elm.setAttribute( 'data-calculator-real-value', res );
				elm.value = formatNumeric( res, elm.dataset );
			} else if ( elm.type === 'radio' || elm.type === 'checkbox' ) {
				elm.checked = !isNaN( res ) && !almostEquals( res, 0 );
				if ( !elm.checked && elm.dataset.calculatorValue ) {
					// If we are unchecking this box, set its value back to the default
					// so that if a human rechecks it, the value of the control is the default
					// value and not the last value of the formula.
					elm.value = elm.dataset.calculatorValue;
				}
			} else {
				elm.setAttribute( 'data-calculator-real-value', res );
				elm.value = format( res, elm.dataset, mappingOut );
			}
		} else if ( elm.tagName === 'SELECT' ) {
			elm.value = res;
		} else if ( elm.dataset.calculatorType !== 'passthru' ) {
			// plain type.
			elm.setAttribute( 'data-calculator-real-value', res );
			var holder = elm.dataset.from !== undefined && elm.closest( '[data-gt-level]' );
			var box = holder && holder.querySelector( 'input.calculator-level' );
			if ( box && box.value !== '' && Number( box.value ) < Number( elm.dataset.from ) ) {
				// idleon.wiki: below the least level the fill exists at, it reads its data-below text.
				elm.textContent = elm.dataset.below || '';
				elm.removeAttribute( 'title' );
			} else if ( elm.dataset.calculatorNote !== undefined && isNaN( res ) ) {
				// idleon.wiki: no level typed, so the fill reads as its notation again.
				elm.textContent = elm.dataset.calculatorNote;
				elm.removeAttribute( 'title' );
			} else if ( elm.dataset.calculatorFormat ) {
				// idleon.wiki: a formatted field with no value shows its NaN text, or nothing.
				if ( typeof res === 'number' && !isNaN( res ) ) {
					gameFormat( elm, res );
				} else {
					elm.textContent = elm.dataset.calculatorNanText || '';
				}
			} else {
				elm.textContent = format( res, elm.dataset, mappingOut );
			}
			// idleon.wiki: a cost block shows its row's own text until a level is typed.
			if ( elm.classList.contains( 'gt-calc-cost' ) && elm.closest( '.gt-calc-block' ) ) {
				var block = elm.closest( '.gt-calc-block' ), typed = typeof res === 'number' && !isNaN( res );
				Array.prototype.forEach.call( block.querySelectorAll( '.gt-calc-today' ), function ( part ) {
					part.style.display = typed ? 'none' : '';
				} );
				Array.prototype.forEach.call( block.querySelectorAll( '.gt-calc-lines' ), function ( part ) {
					part.style.display = typed ? 'block' : 'none';
				} );
				if ( !typed ) {
					elm.removeAttribute( 'title' );
				}
			}
			// idleon.wiki: data-calculator-suffix follows a value, and only a value. It is
			// its own element, replaced on every draw: a value drawn with a hover keeps
			// its tooltip span, so a suffix left as loose text would pile up.
			Array.prototype.forEach.call( elm.querySelectorAll( ':scope > .gt-calc-suffix' ), function ( old ) {
				old.remove();
			} );
			if ( elm.dataset.calculatorSuffix && typeof res === 'number' && !isNaN( res ) ) {
				var suffix = document.createElement( 'span' );
				suffix.className = 'gt-calc-suffix';
				suffix.textContent = elm.dataset.calculatorSuffix;
				elm.appendChild( suffix );
			}
		}
	}

	// Set a calculator container to busy, which pauses some screen readers until everything is updated.
	// Returns a callback to unset to busy.
	CalculatorWidgets.prototype.setBusy = function () {
		var curVal = this.parent.getAttribute( 'aria-busy' );
		if ( curVal === 'true' ) {
			return function () {};
		}
		this.parent.setAttribute( 'aria-busy', 'true' );
		var that = this;
		return function () {
			that.parent.setAttribute( 'aria-busy', 'false' );
		};
	}

	CalculatorWidgets.prototype.evaluate = evaluate;

	// idleon.wiki: a link to a place inside a collapsed block opens the block (and every
	// collapsed block around it), so the place is on screen when the page goes there.
	var openPlace = function ( hash ) {
		if ( !hash || hash.length < 2 ) {
			return;
		}
		var place;
		try {
			place = document.getElementById( decodeURIComponent( hash.slice( 1 ) ) );
		} catch ( e ) {
			return;
		}
		if ( !place ) {
			return;
		}
		var $closed = $( place ).parents( '.mw-collapsible.mw-collapsed' ).addBack( '.mw-collapsible.mw-collapsed' );
		if ( !$closed.length ) {
			return;
		}
		mw.loader.using( 'jquery.makeCollapsible' ).then( function () {
			$closed.each( function () {
				var api = $( this ).data( 'mw-collapsible' );
				if ( api ) {
					api.expand();
				}
			} );
			place.scrollIntoView();
		} );
	};
	$( document ).on( 'click', 'a[href^="#"]', function () {
		openPlace( this.getAttribute( 'href' ) );
	} );
	$( window ).on( 'hashchange', function () {
		openPlace( location.hash );
	} );
	mw.hook( 'wikipage.collapsibleContent' ).add( function () {
		openPlace( location.hash );
	} );

	mw.hook( 'wikipage.content' ).add( setup );
} )();