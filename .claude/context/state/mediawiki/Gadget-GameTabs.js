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

	function open( box, id ) {
		box.setAttribute( 'data-gt-open', id );
		panelsOf( box ).forEach( function ( panel ) {
			if ( panel.id === id ) {
				panel.removeAttribute( 'hidden' );
			} else {
				panel.setAttribute( 'hidden', 'until-found' );
			}
		} );
		box.querySelectorAll( '.gt-tab' ).forEach( function ( tab ) {
			var on = tab.getAttribute( 'data-gt-tab' ) === id;
			tab.classList.toggle( 'gt-tab-open', on );
			tab.setAttribute( 'aria-selected', on ? 'true' : 'false' );
		} );
	}

	function stack( box, all ) {
		box.classList.toggle( 'gt-tabs-on', !all );
		box.classList.toggle( 'gt-tabs-stacked', all );
		box.querySelector( '.gt-tabs-all' ).textContent = all ? 'Show as tabs' : 'Show all';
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
			if ( tab && box.classList.contains( 'gt-tabs-on' ) ) {
				event.preventDefault();
				open( box, tab.getAttribute( 'data-gt-tab' ) );
				history.replaceState( null, '', '#' + tab.getAttribute( 'data-gt-tab' ) );
			} else if ( event.target.closest( '.gt-tabs-all' ) ) {
				stackEvery( box.classList.contains( 'gt-tabs-on' ) );
			}
		} );
		box.querySelector( '.gt-tabs-all' ).addEventListener( 'keydown', function ( event ) {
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

	function follow() {
		var id, panel, folded;
		try {
			id = decodeURIComponent( window.location.hash.slice( 1 ) );
		} catch ( e ) {
			return;
		}
		panel = id && document.getElementById( id );
		if ( !panel || !panel.classList.contains( 'gt-tab-panel' ) ) {
			return;
		}
		if ( panel.parentNode.classList.contains( 'gt-tabs-on' ) ) {
			open( panel.parentNode, id );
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
