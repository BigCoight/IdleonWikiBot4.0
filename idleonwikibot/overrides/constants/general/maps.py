"""Game claims of general/maps: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

LABEL_WIDTH = game_claim(3, check=Check.REPOSITORY, why="layout: the repository records a problem when a build's list or row does not have this width")
#: How much smaller a map draws a sprite's frame than the resource table states it.
FRAME_SCALE = game_claim(0.5, check=Check.REPOSITORY, why="layout: MapStationRepo records a problem for a region whose handler opens a menu and covers no actor at this scale")
#: Pictures a map's code clicks by testing the mouse against where it drew them, by the map's
#: internal name: stations no click fact reads yet.
MOUSE_TESTED = game_claim(
    (("uAquaA7", "Skull"), ("JungleGAME", "SpikeTrap"), ("zDesertaTown", "Skulls"), ("zDesertaTown", "Skull"),
     ("zFishingC", "IslandBoard"), ("zFishingC", "Raft"), ("xSpaceaaTown", "Kitchen"), ("wLavaAhole", "bonfire")),
    check=Check.REPOSITORY, why="fact: a map's mouse-bounds clicks; MapStationRepo records a problem for a picture its map does not place")
