"""Alchemy: what subject_check.py builds and drafts."""
BUILDER = "alchemy_data"
MODULE = "Module:Alchemy"
CALLS = [f"bubbles|cauldron={c}|raw=1" for c in ("Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron")] + [
    "charge|caption=Charge Requirement for each bubble",
    "shop|shop=1|caption=Liquid Shop 1", "shop|shop=2|caption=Liquid Shop 2",
    "shopCosts|item=Distilled Water|count=16|caption=Water Costs",
    "shopCosts|item=Bargain Tag|count=19|group=1|caption=Bargain Tag Costs",
    "shopCosts|item=Mediocre Obols|caption=Mediocre Obol Costs",
    "shopCosts|item=Decent Obols|caption=Decent Obol Costs",
    "shopCosts|item=Grand Obols|caption=Grand Obol Costs",
    "shopOdds|item=Mediocre Obols|caption=Mediocre Obols", "shopOdds|item=Decent Obols|caption=Decent Obols",
    "shopOdds|item=Grand Obols|caption=Grand Obols", "shopOdds|item=Weak UPG Stone|caption=Weak UPG Stones",
    "sigils", "gift|caption=Level up Gift drops", "vials|caption=Vials", "vialLevels|caption=Vials by Level",
] + [f"quickLook|cauldron={c}" for c in ("Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron")]
#: The cauldron pages' comparison alone fills most of the wiki's include size.
#: Each cauldron's own, named after it: {{Bubble}} and the cauldron's colours
#: read the page's name.
SANDBOXES = {" Pages": ["Alchemy", "Alchemy/Vials"],
             **{f"/{c}": [f"Alchemy/{c}"] for c in ("Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron",
                                                    "Kazam Cauldron")}}
