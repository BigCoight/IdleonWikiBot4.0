"""Where a code handler's place is read from: the resource and scene sections, and a scene's name prefix."""

from __future__ import annotations

SCENE_PREFIX = "scripts.SceneEvents_"


#: Stencyl's own numbered tables, packed beside the bundle. Absent where a
#: capture had no asset blob to read them out of, which costs the handler names
#: and nothing else.
RESOURCES_SECTION = "_resources"


SCENES_SECTION = "_scenes"
