"""Wind Walker: what subject_check.py builds and drafts."""
BUILDER = "windwalker_data"
MODULE = "Module:WindWalker"
GROUPS = ("Misc", "Elemental", "Fighter", "Survival", "Nomadic", "Abomination")
#: The Enemies Drops page's worlds, as its boxes name them.
WORLDS = ("Blunder Hills", "Yum-Yum Desert", "Frostbite Tundra", "Hyperion Nebula", "Smolderin' Plateau",
          "Spirited Valley")
CALLS = (["abominations"] + [f"compass|group={group}" for group in GROUPS]
         + [f"drops|world={world}" for world in WORLDS] + [f"medallion|world={world}" for world in WORLDS])
