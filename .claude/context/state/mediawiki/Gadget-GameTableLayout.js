/**
 * GameTableLayout: a "Table / Cards" switch above every swappable GameTable list (table.gt-swap).
 *
 * Module:GameTable writes every list as one table; cards are that table's other look
 * (Template:GameTable/styles.css, gt-as-cards / gt-as-table). The switch only changes a class,
 * so it is instant and the page holds one copy of the list. The reader's choice is kept in
 * localStorage for every list; without one, a list starts as its page wrote it. Sorting is the
 * table's own (jquery.tablesorter) in both looks: in cards, the heading row is a sort bar.
 * In the table look the picture and name columns stay in view while the rest scrolls sideways
 * (gt-stick, each with its left edge set here from the widths of the pinned columns before it).
 */
( function () {
	'use strict';

	var KEY = 'gameTableLayout';

	function saved() {
		try {
			return window.localStorage.getItem( KEY );
		} catch ( e ) {
			return null;
		}
	}

	function remember( look ) {
		try {
			window.localStorage.setItem( KEY, look );
		} catch ( e ) {}
	}

	/** The positions of the picture and name columns, read from the first row holding cells. */
	function pinnedColumns( table ) {
		var row = Array.prototype.find.call( table.rows, function ( one ) {
			return one.querySelector( 'td.gt-img, td.gt-title' ) && !one.classList.contains( 'gt-group' );
		} );
		if ( !row ) {
			return [];
		}
		return Array.prototype.reduce.call( row.cells, function ( found, cell, index ) {
			if ( cell.classList.contains( 'gt-img' ) || cell.classList.contains( 'gt-title' ) ) {
				found.push( index );
			}
			return found;
		}, [] );
	}

	function pin( table ) {
		var columns = pinnedColumns( table );
		var left = 0;
		columns.forEach( function ( column ) {
			var widest = 0;
			Array.prototype.forEach.call( table.rows, function ( row ) {
				var cell = row.cells.length > column && !row.classList.contains( 'gt-group' ) ? row.cells[ column ] : null;
				if ( cell ) {
					cell.classList.add( 'gt-stick' );
					cell.style.left = left + 'px';
					widest = Math.max( widest, cell.getBoundingClientRect().width );
				}
			} );
			left += widest;
		} );
	}

	function show( table, look, buttons ) {
		table.classList.toggle( 'gt-as-cards', look === 'cards' );
		table.classList.toggle( 'gt-as-table', look === 'table' );
		if ( look === 'table' ) {
			pin( table );
		}
		buttons.forEach( function ( button ) {
			button.setAttribute( 'aria-pressed', String( button.getAttribute( 'data-look' ) === look ) );
		} );
	}

	function startingLook( table ) {
		var chosen = saved();
		if ( chosen === 'cards' || chosen === 'table' ) {
			return chosen;
		}
		if ( table.classList.contains( 'gt-as-table' ) ) {
			return 'table';
		}
		return window.matchMedia( '(max-width: 850px)' ).matches ? 'cards' : 'table';
	}

	function addSwitch( table ) {
		if ( table.getAttribute( 'data-gt-switch' ) ) {
			return;
		}
		table.setAttribute( 'data-gt-switch', '1' );
		var bar = document.createElement( 'div' );
		bar.className = 'gt-swap-switch';
		var buttons = [ [ 'table', 'Table' ], [ 'cards', 'Cards' ] ].map( function ( pair ) {
			var button = document.createElement( 'button' );
			button.type = 'button';
			button.setAttribute( 'data-look', pair[ 0 ] );
			button.textContent = pair[ 1 ];
			bar.appendChild( button );
			return button;
		} );
		buttons.forEach( function ( button ) {
			button.addEventListener( 'click', function () {
				var look = button.getAttribute( 'data-look' );
				remember( look );
				document.querySelectorAll( 'table.gt-swap' ).forEach( function ( other ) {
					show( other, look, other.gtSwapButtons || [] );
				} );
			} );
		} );
		table.gtSwapButtons = buttons;
		// A folded section draws its table at no width: pin again whenever the table's size changes.
		if ( window.ResizeObserver ) {
			new ResizeObserver( function () {
				if ( table.classList.contains( 'gt-as-table' ) ) {
					pin( table );
				}
			} ).observe( table );
		}
		table.parentNode.insertBefore( bar, table );
		show( table, startingLook( table ), buttons );
	}

	mw.hook( 'wikipage.content' ).add( function ( $content ) {
		$content[ 0 ].querySelectorAll( 'table.gt-swap' ).forEach( addSwitch );
	} );

	window.addEventListener( 'resize', function () {
		document.querySelectorAll( 'table.gt-swap.gt-as-table' ).forEach( pin );
	} );
}() );
