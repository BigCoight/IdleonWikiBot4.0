"""Wind Walker: what subject_check.py builds and drafts."""
BUILDER = "windwalker_data"
MODULE = "Module:WindWalker"
GROUPS = ("Misc", "Elemental", "Fighter", "Survival", "Nomadic", "Abomination")
CALLS = ["abominations"] + [f"compass|group={group}" for group in GROUPS]
