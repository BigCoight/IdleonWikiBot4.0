"""Dungeon items: what subject_check.py builds and drafts."""
BUILDER = "dungeon_items_data"
MODULE = "Module:DungeonItems"
CALLS = [f"items|rarity={r}|raw=1" for r in ("Common", "Uncommon", "Rare", "Epic", "Legendary")]
