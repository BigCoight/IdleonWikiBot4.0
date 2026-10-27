"""The game's item type codes."""

from __future__ import annotations

from enum import StrEnum


class TypeGen(StrEnum):
    """Every ``typeGen`` an item definition can carry.

    Declaring these rather than accepting any string buys two things: a real
    TypeScript enum on the site, and validation here -- an item carrying a type
    the game has just invented fails loudly instead of flowing through as an
    unrecognised string.

    The leading letter groups them: ``a`` equipment and tools, ``b`` raw
    materials, ``c`` consumables, ``d`` everything else.
    """

    NothingERROR = "NothingERROR"
    aError = "aError"

    # Equipment
    aHelmet = "aHelmet"
    aShirt = "aShirt"
    aPants = "aPants"
    aShoes = "aShoes"
    aCape = "aCape"
    aGown = "aGown"
    aPendant = "aPendant"
    aRing = "aRing"
    aTrophy = "aTrophy"
    aWeapon = "aWeapon"
    aKeychain = "aKeychain"

    # Cosmetics
    aHelmetMTX = "aHelmetMTX"
    aChatRingMTX = "aChatRingMTX"
    aNametag = "aNametag"

    # Tools
    aHatchet = "aHatchet"
    aFishingRod = "aFishingRod"
    aBugNet = "aBugNet"
    aPick = "aPick"
    aTrap = "aTrap"
    aSkull = "aSkull"
    aDNAgun = "aDNAgun"

    # Obols
    aObolCircle = "aObolCircle"
    aObolSquare = "aObolSquare"
    aObolSparkle = "aObolSparkle"
    aObolHexagon = "aObolHexagon"

    # Bags, storage, stamps
    aCarryBag = "aCarryBag"
    aInventoryBag = "aInventoryBag"
    aStorageChest = "aStorageChest"
    aStamp = "aStamp"

    # Books and recipes
    aRecipe = "aRecipe"
    aTalentBook = "aTalentBook"

    # Raw materials
    bOre = "bOre"
    bBar = "bBar"
    bLog = "bLog"
    bLeaf = "bLeaf"
    bCraft = "bCraft"

    # Consumables
    cFood = "cFood"
    cOil = "cOil"

    # Everything else
    dCard = "dCard"
    dCardPack = "dCardPack"
    dCritters = "dCritters"
    dCurrency = "dCurrency"
    dExpOrb = "dExpOrb"
    dFish = "dFish"
    dFishToolkit = "dFishToolkit"
    dBugs = "dBugs"
    dQuest = "dQuest"
    dSouls = "dSouls"
    dStatueStone = "dStatueStone"
    dStone = "dStone"
    dTimeCandy = "dTimeCandy"
