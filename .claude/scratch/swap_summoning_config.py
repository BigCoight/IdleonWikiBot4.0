"""Summoning: what subject_check.py builds and drafts."""
BUILDER = "summoning_data"
MODULE = "Module:Summoning"
COLOURS = ("White", "Green", "Yellow", "Blue", "Purple", "Red", "Cyan", "Teal")
CALLS = [f"upgrades|colour={c}" for c in COLOURS] + [f"battles|colour={c}|raw=1" for c in COLOURS]
