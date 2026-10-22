/**
 * idleon.wiki's GameTabs gadget: the tabs Module:GameTable draws (its `tabs`).
 * Loaded on pages in Category:Pages with GameTable tabs, which the module adds.
 *
 * Every panel is in the page under its own name; without this script they read
 * as sections one under another. With it:
 *  - a strip shows one panel at a time; a closed panel is hidden="until-found",
 *    so the browser's find still reaches its text and opens it (beforematch);
 *  - a link to a panel's id (Protectors_Pride#Totals) opens that tab and
 *    scrolls to it, unfolding a section box around it;
 *  - a link in the old tab form (Pets#tabber-Legacy, Pets#tabber-tabpanel-Legacy-0)
 *    opens the tab of that name, spelling and case aside;
 *  - "Show all" stacks every strip's panels on the page, and the choice is kept
 *    in the reader's browser (localStorage) for the next page.
 */
( function () {
	'use strict';

	var KEY = 'gt-tabs-all';

	function stackedByReader() {
		try {
			return window.localStorage.getItem( KEY ) === '1';
		} catch ( e ) {
			return false;
		}
	}

	function keep( all ) {
		try {
			if ( all ) {
				window.localStorage.setItem( KEY, '1' );
			} else {
				window.localStorage.removeItem( KEY );
			}
		} catch ( e ) {}
	}

	function panelsOf( box ) {
		return Array.prototype.filter.call( box.children, function ( one ) {
			return one.classList.contains( 'gt-tab-panel' );
		} );
	}

	function stripOf( box ) {
		return box.querySelector( ':scope > .gt-tab-strip' );
	}

	function open( box, id ) {
		box.setAttribute( 'data-gt-open', id );
		panelsOf( box ).forEach( function ( panel ) {
			if ( panel.id === id ) {
				panel.removeAttribute( 'hidden' );
			} else {
				panel.setAttribute( 'hidden', 'until-found' );
			}
		} );
		stripOf( box ).querySelectorAll( '.gt-tab' ).forEach( function ( tab ) {
			var on = tab.getAttribute( 'data-gt-tab' ) === id;
			tab.classList.toggle( 'gt-tab-open', on );
			tab.setAttribute( 'aria-selected', on ? 'true' : 'false' );
		} );
	}

	function stack( box, all ) {
		box.classList.toggle( 'gt-tabs-on', !all );
		box.classList.toggle( 'gt-tabs-stacked', all );
		stripOf( box ).querySelector( '.gt-tabs-all' ).textContent = all ? 'Show as tabs' : 'Show all';
		if ( all ) {
			panelsOf( box ).forEach( function ( panel ) {
				panel.removeAttribute( 'hidden' );
			} );
		} else {
			open( box, box.getAttribute( 'data-gt-open' ) );
		}
	}

	function stackEvery( all ) {
		keep( all );
		document.querySelectorAll( '.gt-tabs[data-gt-open]' ).forEach( function ( box ) {
			stack( box, all );
		} );
	}

	function setUp( box ) {
		var panels = panelsOf( box );
		if ( box.hasAttribute( 'data-gt-open' ) || panels.length === 0 ) {
			return;
		}
		box.setAttribute( 'data-gt-open', panels[ 0 ].id );
		box.addEventListener( 'click', function ( event ) {
			var tab = event.target.closest( '.gt-tab' );
			if ( tab && tab.closest( '.gt-tabs' ) !== box ) {
				return;
			}
			if ( tab && box.classList.contains( 'gt-tabs-on' ) ) {
				event.preventDefault();
				open( box, tab.getAttribute( 'data-gt-tab' ) );
				history.replaceState( null, '', '#' + tab.getAttribute( 'data-gt-tab' ) );
			} else if ( event.target.closest( '.gt-tabs-all' ) && event.target.closest( '.gt-tabs' ) === box ) {
				stackEvery( box.classList.contains( 'gt-tabs-on' ) );
			}
		} );
		stripOf( box ).querySelector( '.gt-tabs-all' ).addEventListener( 'keydown', function ( event ) {
			if ( event.key === 'Enter' || event.key === ' ' ) {
				event.preventDefault();
				stackEvery( box.classList.contains( 'gt-tabs-on' ) );
			}
		} );
		panels.forEach( function ( panel ) {
			panel.addEventListener( 'beforematch', function () {
				open( box, panel.id );
			} );
		} );
		stack( box, stackedByReader() );
	}

	// A tab's name as a key: case, spaces, hyphens and underscores do not count.
	function keyOf( text ) {
		return text.toLowerCase().replace( /[^\p{L}\p{N}]/gu, '' );
	}

	// The panel an old link names: #tabber-<Name> or #tabber-tabpanel-<Name>-<N>,
	// <N> being the place of the set on the page, which picks among repeated names.
	function oldPanel( id ) {
		var named = /^tabber-(tabpanel-)?(.*)$/.exec( id ),
			place = null,
			key, found, boxes;
		if ( !named ) {
			return null;
		}
		id = named[ 2 ];
		if ( named[ 1 ] && /-\d+$/.test( id ) ) {
			place = Number( /-(\d+)$/.exec( id )[ 1 ] );
			id = id.replace( /-\d+$/, '' );
		}
		key = keyOf( id );
		found = Array.prototype.filter.call( document.querySelectorAll( '.gt-tab-panel' ), function ( one ) {
			var name = one.querySelector( ':scope > .gt-tab-name' );
			return keyOf( name ? name.textContent : one.id ) === key;
		} );
		boxes = Array.prototype.slice.call( document.querySelectorAll( '.gt-tabs' ) );
		return found.filter( function ( one ) {
			return place !== null && boxes.indexOf( one.parentNode ) === place;
		} )[ 0 ] || found[ 0 ] || null;
	}

	function follow() {
		var id, panel, folded;
		try {
			id = decodeURIComponent( window.location.hash.slice( 1 ) );
		} catch ( e ) {
			return;
		}
		panel = id && ( document.getElementById( id ) || oldPanel( id ) );
		if ( !panel || !panel.classList.contains( 'gt-tab-panel' ) ) {
			return;
		}
		if ( panel.parentNode.classList.contains( 'gt-tabs-on' ) ) {
			open( panel.parentNode, panel.id );
		}
		folded = panel.closest( '.mw-collapsible.mw-collapsed' );
		if ( folded ) {
			folded.querySelector( '.mw-collapsible-toggle' ).click();
		}
		panel.scrollIntoView();
	}

	mw.hook( 'wikipage.content' ).add( function ( $content ) {
		$content[ 0 ].querySelectorAll( '.gt-tabs' ).forEach( setUp );
		follow();
	} );
	window.addEventListener( 'hashchange', follow );
}() );
