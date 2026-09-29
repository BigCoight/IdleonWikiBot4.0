"""The values the game asks its host for, read from the game's own server.

``N.js`` does not hold everything it computes with. 156 of its functions ask the
host app for a value -- ``u.getShopData()`` is
``window.React.createElement("getShopData", [])`` -- and the host's
``distBuild/static/game/lib/firebase.js`` answers each from the game's Firebase
backend (project ``idlemmo``) or from state it keeps itself. No capture of the
bundle holds these values, because they are not in the bundle.

This package reads the **game-wide** ones and nothing else:

- :mod:`server.bridge` names every handler ``firebase.js`` defines, where its
  value comes from, and whether that source is the same for every player.
- :mod:`server.firestore` reads one Firestore document over REST and decodes its
  typed values the way the client SDK hands them to ``firebase.js``.
- :mod:`server.auth` signs the bot's own account in with email and password.
- :mod:`server.snapshot` keeps what was read, verbatim and dated, in
  ``archive-server/``, beside a copy of the ``firebase.js`` that reads it.
- :mod:`server.fetch` is the one run that reaches the network.

**A snapshot is a reading taken at a time, never a fixed table.** The tournament
shop rotates daily and the server variables change without a patch, so every
value carries the moment it was read.

**Read-only, game-wide only.** Nothing here reads a document keyed by a player,
writes anything, or calls a callable function; :data:`server.fetch.DOCUMENTS` is
the whole of what is read.
"""
