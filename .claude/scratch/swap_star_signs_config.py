"""Star Signs: what subject_check.py builds and drafts."""
BUILDER = "star_signs_data"
MODULE = "Module:StarSigns"
CALLS = [f"signs|chart={c}|raw=1" for c in ("Chronus", "Hydron", "Seraph")]
