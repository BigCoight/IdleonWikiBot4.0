/**
 * GameTableLayout: a "Table / Cards" switch above every swappable GameTable list (table.gt-swap).
 *
 * Module:GameTable writes every list as one table; cards are that table's other look
 * (Template:GameTable/styles.css, gt-as-cards / gt-as-table). The switch only changes a class,
 * so it is instant and the page holds one copy of the list. Each list switches alone, and the
 * reader's choice is kept in localStorage for that list (its page and its place on it); without one,
 * a list starts as its page wrote it (gt-as-cards or gt-as-table), else as cards on a narrow screen. The switch is one
 * text button inside the list's [Collapse] bar, on its right, naming the look it changes to. Sorting is the
 * table's own (jquery.tablesorter) in both looks: in cards, the heading row is a sort bar.
 * In the table look the picture and name columns stay in view while the rest scrolls sideways
 * (gt-stick, each with its left edge set here from the widths of the pinned columns before it).
 * A pinned cell is opaque: it takes the colour behind it from the stylesheet, read again whenever the
 * theme changes (theme-dark / theme-light on the body), so it follows the theme switch without a reload.
 */
( function () {
	'use strict';

	var KEY = 'gameTableLayout';

	/** The key a list's choice is kept under: its page and its place among the page's swappable lists. */
	function keyOf( table ) {
		var lists = Array.prototype.slice.call( document.querySelectorAll( 'table.gt-swap' ) );
		return KEY + ':' + mw.config.get( 'wgPageName' ) + ':' + lists.indexOf( table );
	}

	function saved( table ) {
		try {
			return window.localStorage.getItem( keyOf( table ) );
		} catch ( e ) {
			return null;
		}
	}

	function remember( table, look ) {
		try {
			window.localStorage.setItem( keyOf( table ), look );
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

	/** The heading cells over the picture columns: nothing to sort by in the card look. */
	function markPictureHeads( table ) {
		var heads = table.querySelector( 'tr.gt-headrow' ) || table.rows[ 0 ];
		var row = Array.prototype.find.call( table.rows, function ( one ) {
			return one.querySelector( 'td.gt-img' ) && !one.classList.contains( 'gt-group' );
		} );
		if ( !heads || !row ) {
			return;
		}
		Array.prototype.forEach.call( row.cells, function ( cell, index ) {
			if ( cell.classList.contains( 'gt-img' ) && heads.cells[ index ] ) {
				heads.cells[ index ].classList.add( 'gt-img-head' );
			}
		} );
	}

	/** The cell of ``row`` that starts at ``column``, counting each cell's colspan; null where a wider cell covers it. */
	function cellAt( row, column ) {
		var at = 0;
		for ( var index = 0; index < row.cells.length && at <= column; index++ ) {
			if ( at === column ) {
				return row.cells[ index ];
			}
			at += row.cells[ index ].colSpan || 1;
		}
		return null;
	}

	function pin( table ) {
		var columns = pinnedColumns( table );
		var left = 0;
		columns.forEach( function ( column ) {
			var widest = 0;
			Array.prototype.forEach.call( table.rows, function ( row ) {
				var cell = row.classList.contains( 'gt-group' ) ? null : cellAt( row, column );
				if ( cell ) {
					cell.classList.add( 'gt-stick' );
					cell.style.left = left + 'px';
					if ( !cell.style.backgroundColor ) {
						// Marked as painted here, so a theme change reads it again; a page's own colour stays.
						cell.style.backgroundColor = backgroundOf( cell );
						cell.setAttribute( 'data-gt-painted', '1' );
					}
					// A heading over several columns is not this column's width.
					if ( ( cell.colSpan || 1 ) === 1 ) {
						widest = Math.max( widest, cell.getBoundingClientRect().width );
					}
				}
			} );
			left += widest;
		} );
	}

	/** The first colour behind ``element`` that is not see-through: a pinned cell keeps the look it had. */
	function backgroundOf( element ) {
		for ( var at = element; at && at.nodeType === 1; at = at.parentElement ) {
			var colour = window.getComputedStyle( at ).backgroundColor;
			if ( colour && colour !== 'transparent' && colour !== 'rgba(0, 0, 0, 0)' ) {
				return colour;
			}
		}
		return '';
	}

	function show( table, look ) {
		table.classList.toggle( 'gt-as-cards', look === 'cards' );
		table.classList.toggle( 'gt-as-table', look === 'table' );
		if ( table.gtSwapToggle ) {
			// The switch names the look it changes to.
			table.gtSwapToggle.textContent = look === 'table' ? 'Cards' : 'Table';
		}
		if ( look === 'table' ) {
			pin( table );
		}
	}

	function startingLook( table ) {
		var chosen = saved( table );
		if ( chosen === 'cards' || chosen === 'table' ) {
			return chosen;
		}
		// The look the page opens the list in (layout=cards or layout=table).
		if ( table.classList.contains( 'gt-as-table' ) ) {
			return 'table';
		}
		if ( table.classList.contains( 'gt-as-cards' ) ) {
			return 'cards';
		}
		return window.matchMedia( '(max-width: 850px)' ).matches ? 'cards' : 'table';
	}

	/** One text switch beside the list's [Collapse] toggle, in its caption; above the list without one. */
	function addSwitch( table ) {
		if ( table.getAttribute( 'data-gt-switch' ) ) {
			return;
		}
		table.setAttribute( 'data-gt-switch', '1' );
		var toggle = document.createElement( 'button' );
		toggle.type = 'button';
		toggle.className = 'gt-swap-toggle';
		toggle.addEventListener( 'click', function ( event ) {
			// Inside the section's bar, which is itself the [Collapse] toggle: switch, do not fold.
			event.preventDefault();
			event.stopPropagation();
			// Only this list changes; its choice is kept for it alone.
			var look = table.classList.contains( 'gt-as-cards' ) ? 'table' : 'cards';
			remember( table, look );
			show( table, look );
		} );
		table.gtSwapToggle = toggle;
		var caption = table.querySelector( 'caption' );
		// Only the list's own fold: its section box, or the table itself. A box the page wraps
		// around several lists is not theirs.
		var section = table.closest( '.gt-section' ) || ( table.classList.contains( 'mw-collapsible' ) ? table : null );
		var collapse = ( caption && caption.querySelector( '.mw-collapsible-toggle' ) ) ||
			( section && section.querySelector( '.mw-collapsible-toggle' ) );
		if ( collapse ) {
			collapse.appendChild( toggle );
			collapse.classList.add( 'gt-has-swap' );
		} else if ( caption ) {
			caption.appendChild( toggle );
		} else {
			table.parentNode.insertBefore( toggle, table );
		}
		// A folded section draws its table at no width: pin again whenever the table's size changes.
		if ( window.ResizeObserver ) {
			new ResizeObserver( function () {
				if ( table.classList.contains( 'gt-as-table' ) ) {
					pin( table );
				}
			} ).observe( table );
		}
		markPictureHeads( table );
		show( table, startingLook( table ) );
	}

	mw.hook( 'wikipage.content' ).add( function ( $content ) {
		window.setTimeout( function () {
			$content[ 0 ].querySelectorAll( 'table.gt-swap' ).forEach( addSwitch );
		} );
	} );

	window.addEventListener( 'resize', function () {
		document.querySelectorAll( 'table.gt-swap.gt-as-table' ).forEach( pin );
	} );

	/** The body's theme classes: what the theme switch changes. */
	function themeOf() {
		return ( document.body.className.match( /\btheme-\S+/g ) || [] ).join( ' ' );
	}

	var theme = themeOf();
	new MutationObserver( function () {
		if ( themeOf() === theme ) {
			return;
		}
		theme = themeOf();
		document.querySelectorAll( 'table.gt-swap [data-gt-painted]' ).forEach( function ( cell ) {
			cell.style.backgroundColor = '';
			cell.removeAttribute( 'data-gt-painted' );
		} );
		document.querySelectorAll( 'table.gt-swap.gt-as-table' ).forEach( pin );
	} ).observe( document.body, { attributes: true, attributeFilter: [ 'class' ] } );
}() );
