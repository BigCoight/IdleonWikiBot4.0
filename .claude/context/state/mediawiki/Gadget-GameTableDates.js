/**
 * GameTableDates: ticks today's row in a GameTable whose rows are dated, by the reader's clock.
 *
 * A dated row carries the times its day starts and ends, in seconds since 1970 (UTC):
 * data-gt-from and data-gt-to on the row. Its mark, <span class="gt-today" data-gt-shown="N">,
 * sits in the cell the tick goes in; N is how many rows the reader sees, today's first.
 * The row the clock falls in (from <= now < to) is ticked, and the rows before it and
 * after its N are hidden. With no such row every row stays shown and none is ticked,
 * so a page drawn long ago never ticks the wrong day. Without JavaScript nothing is
 * ticked and every row shows. In the card look an unticked mark's cell is gt-empty, so a card shows
 * no empty Today chip.
 * Loaded on Category:Pages with dated GameTable rows (MediaWiki:Gadgets-definition).
 */
( function () {
	'use strict';

	function dated( table ) {
		return Array.prototype.filter.call( table.rows, function ( row ) {
			return row.hasAttribute( 'data-gt-from' ) && row.hasAttribute( 'data-gt-to' );
		} );
	}

	function markOf( row ) {
		return row.querySelector( '.gt-today[data-gt-shown]' );
	}

	function tick( mark, on ) {
		mark.textContent = on ? '\u2714' : '';
		var cell = mark.closest( 'td' );
		if ( cell ) {
			cell.classList.toggle( 'gt-empty', !on );
		}
	}

	function date( table, now ) {
		var rows = dated( table );
		var at = rows.findIndex( function ( row ) {
			return Number( row.getAttribute( 'data-gt-from' ) ) <= now &&
				now < Number( row.getAttribute( 'data-gt-to' ) );
		} );
		rows.forEach( function ( row ) {
			row.classList.remove( 'gt-dated-off' );
			var mark = markOf( row );
			if ( mark ) {
				tick( mark, false );
			}
		} );
		if ( at < 0 ) {
			return;
		}
		var today = markOf( rows[ at ] );
		var shown = today ? Number( today.getAttribute( 'data-gt-shown' ) ) : rows.length;
		rows.forEach( function ( row, index ) {
			if ( index < at || index >= at + shown ) {
				row.classList.add( 'gt-dated-off' );
			}
		} );
		if ( today ) {
			tick( today, true );
		}
	}

	function dateAll( root ) {
		var now = Date.now() / 1000;
		var tables = [];
		root.querySelectorAll( 'tr[data-gt-from]' ).forEach( function ( row ) {
			var table = row.closest( 'table' );
			if ( table && tables.indexOf( table ) < 0 ) {
				tables.push( table );
			}
		} );
		tables.forEach( function ( table ) {
			date( table, now );
		} );
	}

	mw.util.addCSS( 'tr.gt-dated-off { display: none !important; }' );

	mw.hook( 'wikipage.content' ).add( function ( $content ) {
		dateAll( $content[ 0 ] );
	} );

	// The day turns while the page is open: look again each minute.
	window.setInterval( function () {
		dateAll( document );
	}, 60000 );
}() );
