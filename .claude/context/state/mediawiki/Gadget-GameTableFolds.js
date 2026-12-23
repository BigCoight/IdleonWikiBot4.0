/**
 * GameTableFolds: a heading row of a GameTable (tr.gt-fold, its depth in data-depth) folds the rows
 * under it, down to the next row as deep or less (a row without data-depth is under any heading). Folds nest: opening a heading leaves the rows
 * of the folded headings under it hidden. A heading's rows end where the rows of its MediaWiki fold
 * (a History build, mw-customcollapsible-<id>) end; that fold is MediaWiki's own and left alone.
 * Template:GameTable/styles.css draws the arrows and hides a folded row (gt-hidden).
 *
 * It also draws a History section's "Fold all" (.hs-all): MediaWiki's folds each turn over, so the
 * button turns over only the builds that are not yet as asked.
 */
( function () {
	'use strict';

	function isHead( row ) {
		return row.classList.contains( 'gt-fold' );
	}

	function depth( row ) {
		return row.hasAttribute( 'data-depth' ) ? Number( row.getAttribute( 'data-depth' ) ) : Infinity;
	}

	/** Hide or show the rows under a heading, each folded heading below it keeping its own rows hidden. */
	function apply( head ) {
		var top = depth( head );
		var base = head.classList.contains( 'gt-folded' ) ? top : Infinity;
		var closed = base;
		for ( var row = head.nextElementSibling; row; row = row.nextElementSibling ) {
			var at = depth( row );
			if ( row.id !== head.id || at <= top ) {
				return;
			}
			if ( isHead( row ) && at <= closed ) {
				closed = base;
			}
			var hidden = at > closed;
			row.classList.toggle( 'gt-hidden', hidden );
			if ( isHead( row ) && !hidden && row.classList.contains( 'gt-folded' ) ) {
				closed = at;
			}
		}
	}

	function onClick( event ) {
		if ( event.target.closest( 'a' ) ) {
			return;
		}
		var head = event.target.closest( 'tr.gt-fold' );
		if ( head ) {
			head.classList.toggle( 'gt-folded' );
			apply( head );
		}
	}

	/** Fold every build of a History section, or open every one, those behind "Show more" too, where none is open. */
	function foldAll( section, holder ) {
		var button = document.createElement( 'button' );
		button.type = 'button';

		function open() {
			return section.querySelectorAll( '.hs-build:not(.mw-collapsed) > .mw-collapsible-toggle' );
		}
		function name() {
			button.textContent = open().length ? 'Fold all' : 'Open all';
		}

		button.addEventListener( 'click', function () {
			var asked = open();
			if ( !asked.length ) {
				asked = section.querySelectorAll(
					'.hs-build > .mw-collapsible-toggle, .hs-rest.mw-collapsed > .mw-collapsible-toggle'
				);
			}
			asked.forEach( function ( toggle ) {
				toggle.click();
			} );
		} );
		// A build's own toggle has already turned it over when the click or key gets here.
		section.addEventListener( 'click', name );
		section.addEventListener( 'keypress', name );
		name();
		holder.appendChild( button );
	}

	mw.hook( 'wikipage.content' ).add( function ( $content ) {
		$content[ 0 ].querySelectorAll( '.hs' ).forEach( function ( section ) {
			var holder = section.querySelector( '.hs-all' );
			if ( holder && !holder.firstChild ) {
				foldAll( section, holder );
			}
		} );
		$content[ 0 ].querySelectorAll( 'table.gt-table' ).forEach( function ( table ) {
			if ( !table.classList.contains( 'gt-folds' ) && table.querySelector( 'tr.gt-fold' ) ) {
				table.classList.add( 'gt-folds' );
				table.addEventListener( 'click', onClick );
			}
		} );
	} );
}() );