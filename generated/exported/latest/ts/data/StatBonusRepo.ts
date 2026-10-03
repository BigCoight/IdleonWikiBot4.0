import { BonusRouteEnum } from '../enum/bonusRouteEnum';
import { StatBonusGrantModel } from '../model/statBonusGrantModel';
import { StatBonusModel } from '../model/statBonusModel';

export class StatBonusBase { constructor(public index: number, public data: StatBonusModel) { } }



export const initStatBonusRepo = () => {
    return [    
        new StatBonusBase(0, <StatBonusModel>{
            "id": "total-damage",
            "name": "Total Damage",
            "group": "Combat",
            "keys": [
                "totdmg",
                "pctdmg"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: DMG OF THE SOUL",
                    "name": "DMG OF THE SOUL",
                    "path": "description",
                    "text": "+{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: MATTY STAFFORD",
                    "name": "MATTY STAFFORD",
                    "path": "description",
                    "text": "+{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: POWER TRITHREE",
                    "name": "POWER TRITHREE",
                    "path": "description",
                    "text": "+{% Total Damage per 250 WIS, but only for mages! No triple dipping into STR and AGI!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BRITTLEY SPEARS",
                    "name": "BRITTLEY SPEARS",
                    "path": "description",
                    "text": "+{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: DMG OF THE SUN",
                    "name": "DMG OF THE SUN",
                    "path": "description",
                    "text": "+{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: POWER TRIONE",
                    "name": "POWER TRIONE",
                    "path": "description",
                    "text": "+{% Total Damage per 250 STR, but only for warriors! No triple dipping into AGI and WIS! Also this, but for beginners with LUK!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BOW JACK",
                    "name": "BOW JACK",
                    "path": "description",
                    "text": "+{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: DMG OF THE MOON",
                    "name": "DMG OF THE MOON",
                    "path": "description",
                    "text": "+{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: POWER TRITWO",
                    "name": "POWER TRITWO",
                    "path": "description",
                    "text": "+{% Total Damage per 250 AGI, but only for archers! No triple dipping into STR and WIS!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: CHAPTER CHUG",
                    "name": "CHAPTER CHUG",
                    "path": "description",
                    "text": "+{% Total Damage MULTIPLIER! Yesss multi yeeeesss I know how it is I'm chill with it",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 46",
                    "name": "Bonus 46",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Anti-Rodent Power Move II",
                    "name": "Anti-Rodent Power Move II",
                    "path": "description",
                    "text": "Boosts the total damage you deal within the Royal Castle by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AtomColliderRepo",
                    "key": "Neon - Damage N' Cheapener",
                    "name": "Neon - Damage N' Cheapener",
                    "path": "desc",
                    "text": "Increases your total damage by +{%. Also, reduces the cost of all atom upgrades by {% too.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingArenaBonusRepo",
                    "key": "15",
                    "name": "15",
                    "path": "description",
                    "text": "1.40X TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingArenaBonusRepo",
                    "key": "2",
                    "name": "2",
                    "path": "description",
                    "text": "1.20X TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "Pet8",
                    "name": "Panda",
                    "path": "shinyBonus.description",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "acorn",
                    "name": "Nutto",
                    "path": "shinyBonus.description",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "frogG",
                    "name": "Frog",
                    "path": "shinyBonus.description",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "pincermin",
                    "name": "Pincermin",
                    "path": "shinyBonus.description",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "w4b3",
                    "name": "Gelatinous Cuboid",
                    "path": "shinyBonus.description",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Muscles on Muscles",
                    "name": "Muscles on Muscles",
                    "path": "desc",
                    "text": "Boosts Total Damage by +2%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Photoshopped Dmg Range",
                    "name": "Photoshopped Dmg Range",
                    "path": "desc",
                    "text": "Boosts Total Damage by +2%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BubbaBonusRepo",
                    "key": "4",
                    "name": "4",
                    "path": "bonus",
                    "text": "+{% Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "42",
                    "name": "42",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "96",
                    "name": "96",
                    "path": "bonus",
                    "text": "+{% Total Damage Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E13",
                    "name": "Bloodbone Card",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E5",
                    "name": "Snowman Card",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H8",
                    "name": "Citringe Card",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "I1",
                    "name": "Sprout Spirit Card",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J2",
                    "name": "Doodlefish Card",
                    "path": "effect",
                    "text": "+{% Total Damage Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z1",
                    "name": "Dr Defecaus Card",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z17",
                    "name": "Blitzkrieg Troll Card",
                    "path": "effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z22",
                    "name": "Chaotic Emperor Card",
                    "path": "effect",
                    "text": "+{% Total Damage Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet5",
                    "name": "Chippy",
                    "path": "desc",
                    "text": "2x Total Damage, and 2x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "caveC",
                    "name": "Ancient Golem",
                    "path": "desc",
                    "text": "10x Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "frogG",
                    "name": "Frog",
                    "path": "desc",
                    "text": "+10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "r0a",
                    "name": "Magician Grub",
                    "path": "desc",
                    "text": "1.25x Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "slimeB",
                    "name": "Glunko The Massive",
                    "path": "desc",
                    "text": "3x Total Damage, 5x Class EXP gain, 1.5x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "slimeR",
                    "name": "Valenslime",
                    "path": "desc",
                    "text": "{15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ConstructionShrineRepo",
                    "key": "Woodular Shrine",
                    "name": "Woodular Shrine",
                    "path": "desc",
                    "text": "Boosts Total Damage of players on this map by +{%. @ AFK Time to next Lv: @ }",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Massive Fig",
                    "name": "Massive Fig",
                    "path": "bonusText",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Octoplop",
                    "name": "Octoplop",
                    "path": "bonusText",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Onion",
                    "name": "Onion",
                    "path": "bonusText",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Plumpcakes",
                    "name": "Plumpcakes",
                    "path": "bonusText",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Turkey of Thank",
                    "name": "Turkey of Thank",
                    "path": "bonusText",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "19",
                    "name": "DeEmGe",
                    "path": "description",
                    "text": "Boost Total Damage for all chars by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Flutterbis",
                    "name": "Flutterbis",
                    "path": "passiveBonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Kattlekruk",
                    "name": "Kattlekruk",
                    "path": "blessingBonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "0:% TOTAL DAMAGE",
                    "name": "0:% TOTAL DAMAGE",
                    "path": "effect",
                    "text": "% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "2:% TOTAL DAMAGE",
                    "name": "2:% TOTAL DAMAGE",
                    "path": "effect",
                    "text": "% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain10",
                    "name": "Cactus Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain20",
                    "name": "Star Blobulyte Galaxy Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Dungeon",
                    "name": "Dungeon",
                    "path": "passives[].effect",
                    "text": "Total Dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "LUSTRE_SET",
                    "name": "LUSTRE_SET",
                    "path": "description",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "32",
                    "name": "32",
                    "path": "bonus",
                    "text": "% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "45",
                    "name": "45",
                    "path": "bonus",
                    "text": "% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ExoticMarketUpgradeRepo",
                    "key": "BRIAR PATCH",
                    "name": "BRIAR PATCH",
                    "path": "bonus",
                    "text": "+{% Total Damage @ (Not Farming Related)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingLandRankUpgradeRepo",
                    "key": "Seed of Damage",
                    "name": "Seed of Damage",
                    "path": "description",
                    "text": "Gives a +{% Total Damage bonus to all characters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "ARCANE CULTIST",
                    "name": "ARCANE CULTIST",
                    "path": "familyBonus",
                    "text": "+{% TOTAL DMG MULTIPLIER",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "BLOOD BERSERKER",
                    "name": "BLOOD BERSERKER",
                    "path": "familyBonus",
                    "text": "+{% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingPaletteRepo",
                    "key": "Maroon Four",
                    "name": "Maroon Four",
                    "path": "bonus",
                    "text": "}x total Damage for all players",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Skull of Major Damage",
                    "name": "Skull of Major Damage",
                    "path": "description",
                    "text": "+{% Total DMG bonus for all characters, always!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Destruction",
                    "name": "Wraith Destruction",
                    "path": "description",
                    "text": "+{% Total Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Destruction II",
                    "name": "Wraith Destruction II",
                    "path": "description",
                    "text": "+{% Total Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Destruction III",
                    "name": "Wraith Destruction III",
                    "path": "description",
                    "text": "+{% Total Damage in Wraith form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Destruction IV",
                    "name": "Wraith Destruction IV",
                    "path": "description",
                    "text": "+{% Total Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Sanctum of DMG",
                    "name": "Sanctum of DMG",
                    "path": "description",
                    "text": "+100% Total Damage for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "Reinforced Science Pencil",
                    "name": "Reinforced Science Pencil",
                    "path": "bonus",
                    "text": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+20% Total Damage' per Crop!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "37",
                    "name": "Broken Ball",
                    "path": "bonus",
                    "text": "}x Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabBonusRepo",
                    "key": "Animal Farm",
                    "name": "Animal Farm",
                    "path": "description",
                    "text": "+1% Total Damage for every different species you have bred within Mob Breeding. You just need to breed the Mob type one time for it to count! @ - @ Total Bonus: {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabBonusRepo",
                    "key": "Unadulterated Banking Fury",
                    "name": "Unadulterated Banking Fury",
                    "path": "description",
                    "text": "+2% Total Damage for each 'green stack' of resources in your bank. A 'green stack' is a stack in your Storage Chest with 10 million or more items, since the number turns Green after 10M! @ - @ Total Bonus: {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Galvanic Software",
                    "name": "Galvanic Software",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabJewelRepo",
                    "key": "Black Diamond Ulthurite",
                    "name": "Black Diamond Ulthurite",
                    "path": "effect",
                    "text": "'Unadulterated Banking Fury' gives an additional +}% Total Damage per greened stack.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MeritocracyBonusRepo",
                    "key": "5",
                    "name": "5",
                    "path": "description",
                    "text": "Multiplies your Total Damage dealt to monsters by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadOpponentRepo",
                    "key": "0",
                    "name": "Bronzehead",
                    "path": "bonus",
                    "text": "}x Total Damage and }x Drop Rate! @ (NOTE:All Bonuses earned from beating Opponents affect the rest of the game)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrionBonusRepo",
                    "key": "2",
                    "name": "2",
                    "path": "bonus",
                    "text": "+{% Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PoppyBonusRepo",
                    "key": "4",
                    "name": "4",
                    "path": "bonus",
                    "text": "+{% Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Deaths Storage Unit",
                    "name": "Deaths Storage Unit",
                    "path": "bonuses[].bonus",
                    "text": "% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Gaming Lootcrate",
                    "name": "Gaming Lootcrate",
                    "path": "bonuses[].bonus",
                    "text": "% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Scurvy C'arr'ate",
                    "name": "Scurvy C'arr'ate",
                    "path": "bonuses[].bonus",
                    "text": "% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "10:2",
                    "name": "10:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "11:2",
                    "name": "11:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "12:2",
                    "name": "12:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "13:2",
                    "name": "13:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "14:2",
                    "name": "14:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "15:2",
                    "name": "15:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "16:2",
                    "name": "16:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "17:2",
                    "name": "17:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "1:2",
                    "name": "1:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "4:2",
                    "name": "4:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "7:2",
                    "name": "7:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "9:2",
                    "name": "9:2",
                    "path": "bonus",
                    "text": "+5% TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RoyalStatueRepo",
                    "key": "0",
                    "name": "0",
                    "path": "description",
                    "text": "}千 TOTAL DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Crystal Steak",
                    "name": "Crystal Steak",
                    "path": "bonus",
                    "text": "+{% total damage per 100 main stat, STR AGI WIS or LUK based on your class. Total Bonus: +}% dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Fun Hippoete",
                    "name": "Fun Hippoete",
                    "path": "bonus",
                    "text": "+{% total dmg per power of 10 Construction Build Rate. @ Total Bonus: +}% dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Opera Mask",
                    "name": "Opera Mask",
                    "path": "bonus",
                    "text": "+{% total damage per power of 10 gold bars owned in sailing. Total Bonus: +}% dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Ruble Cuble",
                    "name": "Ruble Cuble",
                    "path": "bonus",
                    "text": "+{% Total Dmg for every 10 items found after 500, as shown at The Slab. @ Total Bonus: +}% dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "The True Lantern",
                    "name": "The True Lantern",
                    "path": "bonus",
                    "text": "+{% total dmg per power of 10 Particles owned in atom collider. @ Total Bonus: +}% dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SneakingItemRepo",
                    "key": "NjTrP0",
                    "name": "Sparkle Log",
                    "path": "bonus",
                    "text": "}x Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE13",
                    "name": "Bloodbone Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE5",
                    "name": "Snowman Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH8",
                    "name": "Citringe Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsI1",
                    "name": "Sprout Spirit Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ2",
                    "name": "Doodlefish Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ1",
                    "name": "Dr Defecaus Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ17",
                    "name": "Blitzkrieg Troll Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ22",
                    "name": "Chaotic Emperor Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Damage Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows10",
                    "name": "Diabolical Continuit",
                    "path": "misc2",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows11",
                    "name": "Sediment Core Grunkler",
                    "path": "misc1",
                    "text": "12% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows12",
                    "name": "Spine Tingler Sniper",
                    "path": "misc1",
                    "text": "15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows13",
                    "name": "Pristine Longbow",
                    "path": "misc1",
                    "text": "25% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows14",
                    "name": "Doublestring Godshooter",
                    "path": "misc1",
                    "text": "60% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows9",
                    "name": "Shardsure Leif",
                    "path": "misc1",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape11",
                    "name": "Riftwalker Wings",
                    "path": "misc1",
                    "text": "20% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape2",
                    "name": "Easter Egg Backpack",
                    "path": "misc1",
                    "text": "10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape5",
                    "name": "Blighted Chizoar Shard Cape",
                    "path": "misc1",
                    "text": "8% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats68",
                    "name": "Chizoar Helmet",
                    "path": "misc1",
                    "text": "15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats83",
                    "name": "Skulled Helmet of the Divine",
                    "path": "misc1",
                    "text": "30% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain10",
                    "name": "Cactus Chain",
                    "path": "misc1",
                    "text": "+[1.5, 2.5, 3] % Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain20",
                    "name": "Star Blobulyte Galaxy Chain",
                    "path": "misc1",
                    "text": "+[3, 4, 7] % Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag24",
                    "name": "Tome Expert Nametag",
                    "path": "misc1",
                    "text": "10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag31",
                    "name": "Gingerbread Nametag",
                    "path": "misc2",
                    "text": "50% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica24",
                    "name": "Tome Expert Nametag",
                    "path": "misc1",
                    "text": "10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica31",
                    "name": "Gingerbread Nametag",
                    "path": "misc2",
                    "text": "50% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants26",
                    "name": "Magma Core Battleskirt",
                    "path": "misc2",
                    "text": "4% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants27",
                    "name": "Spiked Leggings of the Divine",
                    "path": "misc2",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant17",
                    "name": "Chaotic Amarok Pendant",
                    "path": "misc1",
                    "text": "20% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant24",
                    "name": "Chizoars Blankie",
                    "path": "misc1",
                    "text": "27% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant25",
                    "name": "Chizoars Caustic Scarf",
                    "path": "misc1",
                    "text": "40% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant29",
                    "name": "Strung Tooth of the Divine",
                    "path": "misc1",
                    "text": "20% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant32",
                    "name": "Slimy Necklace",
                    "path": "misc1",
                    "text": "15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching10",
                    "name": "Pentastud Slapper",
                    "path": "misc1",
                    "text": "25% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching11",
                    "name": "Mittens of the Gods",
                    "path": "misc1",
                    "text": "120% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching6",
                    "name": "Knuckle Sabers",
                    "path": "misc1",
                    "text": "8% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching8",
                    "name": "Molten Core Knucklers",
                    "path": "misc1",
                    "text": "10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching9",
                    "name": "Crackled Skull Destroyer",
                    "path": "misc1",
                    "text": "15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings22",
                    "name": "Tenacity Ring",
                    "path": "misc1",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings23",
                    "name": "Neutron Ice Ring",
                    "path": "misc1",
                    "text": "4% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts35",
                    "name": "Magma Core Wavemaille",
                    "path": "misc2",
                    "text": "4% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts36",
                    "name": "Serrated Chest of the Divine",
                    "path": "misc2",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts6",
                    "name": "Chizoar Bodyplate",
                    "path": "misc2",
                    "text": "3% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes35",
                    "name": "Magma Core Lavarunners",
                    "path": "misc2",
                    "text": "4% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes36",
                    "name": "Devious Slippers of the Divine",
                    "path": "misc2",
                    "text": "8% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword4",
                    "name": "Slimsharp Fin",
                    "path": "misc1",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword5",
                    "name": "Diabolical Flesh Ripper",
                    "path": "misc2",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword6",
                    "name": "Magma Maul",
                    "path": "misc1",
                    "text": "12% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword7",
                    "name": "Skull Lance",
                    "path": "misc1",
                    "text": "15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword8",
                    "name": "Elegant Spear",
                    "path": "misc1",
                    "text": "25% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword9",
                    "name": "Massive Godbreaker",
                    "path": "misc1",
                    "text": "60% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands10",
                    "name": "Cattle Core Soothsayer Staff",
                    "path": "misc1",
                    "text": "12% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands11",
                    "name": "Staff of the Undead Plague",
                    "path": "misc1",
                    "text": "15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands12",
                    "name": "Sparky Marble Staff",
                    "path": "misc1",
                    "text": "25% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands13",
                    "name": "Magnifique Godcaster",
                    "path": "misc1",
                    "text": "60% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands8",
                    "name": "Skullslip Hallow",
                    "path": "misc1",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands9",
                    "name": "Diabolical Opticule",
                    "path": "misc2",
                    "text": "6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG2",
                    "name": "Golden Kebabs",
                    "path": "goldenFoodData.effect",
                    "text": "Increases Total Damage to all monsters by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolChizoarA",
                    "name": "Frozen Obol of Chizoar's Rage",
                    "path": "misc1",
                    "text": "4% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolHyper2",
                    "name": "Hyper Obol of Supa Damagio",
                    "path": "misc1",
                    "text": "3% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolHyperB2",
                    "name": "Hyper Obol of Mega Damagio",
                    "path": "misc1",
                    "text": "12% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolKruk",
                    "name": "Molten Obol of Dead Divine",
                    "path": "misc2",
                    "text": "2% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA10",
                    "name": "Battleaxe Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA19",
                    "name": "Polearm Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA26",
                    "name": "Steve Sword",
                    "path": "bonus",
                    "text": "+{% Total Damage. Also grats on 1 million followers!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA30",
                    "name": "Diamond Axe Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA37",
                    "name": "Dementia Sword Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA4",
                    "name": "Tomahawk Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA41",
                    "name": "Void Axe Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA43",
                    "name": "Splosion Stamp",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy12",
                    "name": "Megalodon",
                    "path": "misc2",
                    "text": "10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy15",
                    "name": "Frost Prince",
                    "path": "misc1",
                    "text": "8% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy17",
                    "name": "One of the Divine",
                    "path": "misc2",
                    "text": "35% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica12",
                    "name": "Megalodon",
                    "path": "misc2",
                    "text": "10% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica15",
                    "name": "Frost Prince",
                    "path": "misc1",
                    "text": "8% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica17",
                    "name": "One of the Divine",
                    "path": "misc2",
                    "text": "35% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "WorshipSkull9",
                    "name": "Dreadnaught Skull",
                    "path": "misc1",
                    "text": "3% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpelunkingUpgradeRepo",
                    "key": "Fire Hardhat",
                    "name": "Fire Hardhat",
                    "path": "description",
                    "text": "+{% Total Damage for all characters for like, fighting monsters and stuff and things!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:1",
                    "name": "Combat Stamp:1",
                    "path": "bonus",
                    "text": "PctDmg",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Damarian Major",
                    "name": "Damarian Major",
                    "path": "bonuses[]",
                    "text": "+25% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Fatty Doodoo",
                    "name": "Fatty Doodoo",
                    "path": "bonuses[]",
                    "text": "+2% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Buff Guy",
                    "name": "The Buff Guy",
                    "path": "bonuses[]",
                    "text": "+1% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Bulwark",
                    "name": "The Bulwark",
                    "path": "bonuses[]",
                    "text": "+20% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Fiesty",
                    "name": "The Fiesty",
                    "path": "bonuses[]",
                    "text": "+6% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Overachiever",
                    "name": "The Overachiever",
                    "path": "bonuses[]",
                    "text": "+15% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "0",
                    "name": "0",
                    "path": "description",
                    "text": "<x Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Soylent Nigiri",
                    "name": "Soylent Nigiri",
                    "path": "unlockDescription",
                    "text": "}x Total DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "24",
                    "name": "Curse Of Mr Looty Booty",
                    "path": "description",
                    "text": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "24",
                    "name": "Curse Of Mr Looty Booty",
                    "path": "detail.description",
                    "text": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "JOURNEYMAN",
                    "name": "JOURNEYMAN",
                    "path": "talents[].detail.description",
                    "text": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Cataclysm",
                    "name": "Arcanist Cataclysm",
                    "path": "description",
                    "text": "+{% Total Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Cataclysm II",
                    "name": "Arcanist Cataclysm II",
                    "path": "description",
                    "text": "+{% Total Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Cataclysm III",
                    "name": "Arcanist Cataclysm III",
                    "path": "description",
                    "text": "+{% Total Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Cataclysm IV",
                    "name": "Arcanist Cataclysm IV",
                    "path": "description",
                    "text": "+{% Total Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Cataclysm V",
                    "name": "Arcanist Cataclysm V",
                    "path": "description",
                    "text": "+{% Total Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Bug Power En Masse$",
                    "name": "Bug Power En Masse$",
                    "path": "description",
                    "text": "+{% Total Damage per POW 10 bugs caught.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Knockout!",
                    "name": "Knockout!",
                    "path": "description",
                    "text": "+{% Total Damage per Knockout!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Stick Snapping",
                    "name": "Stick Snapping",
                    "path": "description",
                    "text": "+{% Total Damage per POW 10 Branch Kills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Precision",
                    "name": "Balance of Precision",
                    "path": "curse",
                    "text": "-{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Beefy For Real",
                    "name": "Beefy For Real",
                    "path": "bonus",
                    "text": "+{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Fibers of Absence",
                    "name": "Fibers of Absence",
                    "path": "curse",
                    "text": "-{% Total Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(1, <StatBonusModel>{
            "id": "base-damage",
            "name": "Base Damage",
            "group": "Combat",
            "keys": [
                "basedmg",
                "basedmg",
                "basedmg2"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: NAME I GUESS",
                    "name": "NAME I GUESS",
                    "path": "description",
                    "text": "Increases base damage by +$. This bonus increases based on how much Max MP you have above 150.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BIG MEATY CLAWS",
                    "name": "BIG MEATY CLAWS",
                    "path": "description",
                    "text": "Increases base damage by +$. This bonus increases based on how much Max HP you have above 250.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: QUICK SLAP",
                    "name": "QUICK SLAP",
                    "path": "description",
                    "text": "Increases base damage by +$. This bonus increases based on how much Movement Speed you have above 110%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "PLUNGING SWORD",
                    "name": "PLUNGING SWORD",
                    "path": "desc",
                    "text": "Boosts base damage by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 0",
                    "name": "Bonus 0",
                    "path": "effect",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Anti-Rodent Power Move I",
                    "name": "Anti-Rodent Power Move I",
                    "path": "description",
                    "text": "Boosts the base damage you deal within the Royal Castle by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "4",
                    "name": "4",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A3",
                    "name": "Bored Bean Card",
                    "path": "effect",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Damage",
                    "name": "Tempest Damage",
                    "path": "description",
                    "text": "Boosts your Base Damage in Tempest Form by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Mega Damage",
                    "name": "Tempest Mega Damage",
                    "path": "description",
                    "text": "Boosts your Base Damage in Tempest Form by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Armadillo",
                    "name": "Armadillo",
                    "path": "description",
                    "text": "+{ base damage for every 10 Max HP you have. Also gives 2 Helping Hearts, because he loves u!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Can of Varnish",
                    "name": "Can of Varnish",
                    "path": "description",
                    "text": "Rusty Blades gives +{% more base DMG. Also comes with 1 Rusty Blade, what a deal!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Rusty Blade",
                    "name": "Rusty Blade",
                    "path": "description",
                    "text": "Increases your base damage by +{",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain3",
                    "name": "Wartooth Chain",
                    "path": "bonuses[].bonus",
                    "text": "Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Dungeon",
                    "name": "Dungeon",
                    "path": "passives[].effect",
                    "text": "Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonTraitRepo",
                    "key": "Beginner Traits",
                    "name": "Beginner Traits",
                    "path": "traits[]",
                    "text": "+3 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonTraitRepo",
                    "key": "Strategery Traits",
                    "name": "Strategery Traits",
                    "path": "traits[]",
                    "text": "Each green RNG items also gives +1 base dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "16",
                    "name": "16",
                    "path": "bonus",
                    "text": "BASE DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "BEGINNER",
                    "name": "BEGINNER",
                    "path": "accountBonus",
                    "text": "Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Damage",
                    "name": "Wraith Damage",
                    "path": "description",
                    "text": "+{ Base Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Damage II",
                    "name": "Wraith Damage II",
                    "path": "description",
                    "text": "+{ Base Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Damage III",
                    "name": "Wraith Damage III",
                    "path": "description",
                    "text": "+{ Base Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Damage IV",
                    "name": "Wraith Damage IV",
                    "path": "description",
                    "text": "+{ Base Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Damage V",
                    "name": "Wraith Damage V",
                    "path": "description",
                    "text": "+{ Base Damage in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadUpgradeRepo",
                    "key": "Base Damage I",
                    "name": "Base Damage I",
                    "path": "description",
                    "text": "Boosts your base damage in the classic game of Depth Charge by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadUpgradeRepo",
                    "key": "Base Damage II",
                    "name": "Base Damage II",
                    "path": "description",
                    "text": "Boosts your base damage in the classic game of Depth Charge by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadUpgradeRepo",
                    "key": "Base Damage III",
                    "name": "Base Damage III",
                    "path": "description",
                    "text": "Boosts your base damage in the classic game of Depth Charge by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrionBonusRepo",
                    "key": "1",
                    "name": "1",
                    "path": "bonus",
                    "text": "+{ Base DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Civil War Memory Box",
                    "name": "Civil War Memory Box",
                    "path": "bonuses[].bonus",
                    "text": "Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA3",
                    "name": "Bored Bean Card",
                    "path": "cardData.effect",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats30",
                    "name": "Cowbo Galloneer",
                    "path": "misc1",
                    "text": "25 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain3",
                    "name": "Wartooth Chain",
                    "path": "misc1",
                    "text": "+[5, 10, 20] Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues1",
                    "name": "Power Statue",
                    "path": "bonus",
                    "text": "Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG4",
                    "name": "Golden Nomwich",
                    "path": "goldenFoodData.effect",
                    "text": "Increases Base Damage Dealt to all monsters by [.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolBronzeDamage",
                    "name": "Bronze Obol of Puny Damage",
                    "path": "misc1",
                    "text": "5 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolGoldDamage",
                    "name": "Golden Obol of Big Boy Damage",
                    "path": "misc1",
                    "text": "20 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPinkDamage",
                    "name": "Dementia Obol of Infinite Damage",
                    "path": "misc1",
                    "text": "100 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPlatinumDamage",
                    "name": "Platinum Obol of Lethal Damage",
                    "path": "misc1",
                    "text": "50 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolSilverDamage",
                    "name": "Silver Obol of Little Damage",
                    "path": "misc1",
                    "text": "10 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA1",
                    "name": "Sword Stamp",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA16",
                    "name": "Scimitar Stamp",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA25",
                    "name": "Avast Yar Stamp",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA29",
                    "name": "Gilded Axe Stamp",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA40",
                    "name": "Void Sword Stamp",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA7",
                    "name": "Longsword Stamp",
                    "path": "bonus",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "WorshipSkull8",
                    "name": "Slush Skull",
                    "path": "misc1",
                    "text": "250 Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:0",
                    "name": "Combat Stamp:0",
                    "path": "bonus",
                    "text": "BaseDmg",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{ Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "0",
                    "name": "Power",
                    "path": "effect",
                    "text": "@Base Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Damage",
                    "name": "Arcanist Damage",
                    "path": "description",
                    "text": "+{ Base Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Damage II",
                    "name": "Arcanist Damage II",
                    "path": "description",
                    "text": "+{ Base Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Damage III",
                    "name": "Arcanist Damage III",
                    "path": "description",
                    "text": "+{ Base Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Damage IV",
                    "name": "Arcanist Damage IV",
                    "path": "description",
                    "text": "+{ Base Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Damage V",
                    "name": "Arcanist Damage V",
                    "path": "description",
                    "text": "+{ Base Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Slice N Dice",
                    "name": "Slice N Dice",
                    "path": "description",
                    "text": "+{ Base Damage per POW 10 Carrot Kills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(2, <StatBonusModel>{
            "id": "weapon-power",
            "name": "Weapon Power",
            "group": "Combat",
            "keys": [],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: WAND PAWUR",
                    "name": "WAND PAWUR",
                    "path": "description",
                    "text": "+{% more Weapon Power from your weapon, but only if its a Wand! Or a fisticuff I guess...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: SPEAR POWAH",
                    "name": "SPEAR POWAH",
                    "path": "description",
                    "text": "+{% more Weapon Power from your weapon, but only if its a Spear!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BOW POWER",
                    "name": "BOW POWER",
                    "path": "description",
                    "text": "+{% more Weapon Power from your weapon, but only if its a Bow!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: KRAKENADE",
                    "name": "KRAKENADE",
                    "path": "description",
                    "text": "+{ Weapon Power. Unleash the kraken...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: TAIL TIME",
                    "name": "TAIL TIME",
                    "path": "description",
                    "text": "+{ Weapon Power. This is gonna be OP in later worlds I can already tell.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "DUSTER STUDS",
                    "name": "DUSTER STUDS",
                    "path": "desc",
                    "text": "Boosts weapon power by +{",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 17",
                    "name": "Bonus 17",
                    "path": "effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "18",
                    "name": "18",
                    "path": "bonus",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "91",
                    "name": "91",
                    "path": "bonus",
                    "text": "+{ Weapon Power (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "B6",
                    "name": "Pincermin Card",
                    "path": "effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E14",
                    "name": "Dedotated Ram Card",
                    "path": "effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G8",
                    "name": "Choccie Card",
                    "path": "effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H7",
                    "name": "Purgatory Stalker Card",
                    "path": "effect",
                    "text": "+{ Weapon Power (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z14",
                    "name": "Radiant Amarok Card",
                    "path": "effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z26",
                    "name": "Glunko The Massive Card",
                    "path": "effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Damage IV",
                    "name": "Tempest Damage IV",
                    "path": "description",
                    "text": "+{% damage in Tempest Form @ Also, Weapon Power from your Tempest Equipment is giving you $ DMG!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Weapon Improvement",
                    "name": "Weapon Improvement",
                    "path": "description",
                    "text": "Tempest Weapons dropped by mobs now have higher weapon power the more HP the mob has! @ Also, +{% Tempest DMG!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CosmoUpgradeRepo",
                    "key": "2:4",
                    "name": "Weapon Relevancy",
                    "path": "description",
                    "text": "The effect Weapon Power has on DMG is {% higher.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "BARBARIAN",
                    "name": "BARBARIAN",
                    "path": "familyBonus",
                    "text": "+{ WEAPON POWER",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Power of Pow",
                    "name": "Power of Pow",
                    "path": "bonus",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Poker Chip",
                    "name": "Poker Chip",
                    "path": "bonus",
                    "text": "Your weapon gives 1.{x more Weapon Power. *Can Only Equip 1 per player*",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Deaths Storage Unit",
                    "name": "Deaths Storage Unit",
                    "path": "bonuses[].bonus",
                    "text": "Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsB6",
                    "name": "Pincermin Card",
                    "path": "cardData.effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE14",
                    "name": "Dedotated Ram Card",
                    "path": "cardData.effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG8",
                    "name": "Choccie Card",
                    "path": "cardData.effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH7",
                    "name": "Purgatory Stalker Card",
                    "path": "cardData.effect",
                    "text": "+{ Weapon Power (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ14",
                    "name": "Radiant Amarok Card",
                    "path": "cardData.effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ26",
                    "name": "Glunko The Massive Card",
                    "path": "cardData.effect",
                    "text": "+{ Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Ned Kelly",
                    "name": "Ned Kelly",
                    "path": "bonuses[]",
                    "text": "+2 Weapon Power",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "140",
                    "name": "Tough Steaks",
                    "path": "description",
                    "text": "+{ Weapon Power for every 10 Cooking Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "170",
                    "name": "Gamer Strength",
                    "path": "description",
                    "text": "+{ Weapon Power for every 10 Gaming Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "277",
                    "name": "High Polymer Limbs",
                    "path": "description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "320",
                    "name": "Crew Rowing Strength",
                    "path": "description",
                    "text": "+{ Weapon Power for every 10 Sailing Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "365",
                    "name": "Animalistic Ferocity",
                    "path": "description",
                    "text": "+{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "457",
                    "name": "Power Overwhelming",
                    "path": "description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "5",
                    "name": "Sharpened Axe",
                    "path": "description",
                    "text": "Increases Base Weapon Power by {. This increases damage!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "500",
                    "name": "Believer Strength",
                    "path": "description",
                    "text": "+{ Weapon Power for every 10 Divinity Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "530",
                    "name": "Wired In Power",
                    "path": "description",
                    "text": "+{ Weapon Power for every 10 Lab Lvs of this character",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "616",
                    "name": "Beginner Best Class",
                    "path": "description",
                    "text": "+1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "97",
                    "name": "Carry A Big Stick",
                    "path": "description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "140",
                    "name": "Tough Steaks",
                    "path": "detail.description",
                    "text": "+{ Weapon Power for every 10 Cooking Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "170",
                    "name": "Gamer Strength",
                    "path": "detail.description",
                    "text": "+{ Weapon Power for every 10 Gaming Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "277",
                    "name": "High Polymer Limbs",
                    "path": "detail.description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "320",
                    "name": "Crew Rowing Strength",
                    "path": "detail.description",
                    "text": "+{ Weapon Power for every 10 Sailing Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "365",
                    "name": "Animalistic Ferocity",
                    "path": "detail.description",
                    "text": "+{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "457",
                    "name": "Power Overwhelming",
                    "path": "detail.description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "5",
                    "name": "Sharpened Axe",
                    "path": "detail.description",
                    "text": "Increases Base Weapon Power by {. This increases damage!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "500",
                    "name": "Believer Strength",
                    "path": "detail.description",
                    "text": "+{ Weapon Power for every 10 Divinity Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "530",
                    "name": "Wired In Power",
                    "path": "detail.description",
                    "text": "+{ Weapon Power for every 10 Lab Lvs of this character",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "616",
                    "name": "Beginner Best Class",
                    "path": "detail.description",
                    "text": "+1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "97",
                    "name": "Carry A Big Stick",
                    "path": "detail.description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ARCHER",
                    "name": "ARCHER",
                    "path": "talents[].detail.description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEAST MASTER",
                    "name": "BEAST MASTER",
                    "path": "talents[].detail.description",
                    "text": "+{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEGINNER",
                    "name": "BEGINNER",
                    "path": "talents[].detail.description",
                    "text": "Increases Base Weapon Power by {. This increases damage!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BLOOD BERSERKER",
                    "name": "BLOOD BERSERKER",
                    "path": "talents[].detail.description",
                    "text": "+{ Weapon Power for every 10 Cooking Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BUBONIC CONJUROR",
                    "name": "BUBONIC CONJUROR",
                    "path": "talents[].detail.description",
                    "text": "+{ Weapon Power for every 10 Lab Lvs of this character",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "CALM BASICS",
                    "name": "CALM BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Base Weapon Power by {. This increases damage!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DIVINE KNIGHT",
                    "name": "DIVINE KNIGHT",
                    "path": "talents[].detail.description",
                    "text": "+{ Weapon Power for every 10 Gaming Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ELEMENTAL SORCERER",
                    "name": "ELEMENTAL SORCERER",
                    "path": "talents[].detail.description",
                    "text": "+{ Weapon Power for every 10 Divinity Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAGE",
                    "name": "MAGE",
                    "path": "talents[].detail.description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "RAGE BASICS",
                    "name": "RAGE BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Base Weapon Power by {. This increases damage!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SAVVY BASICS",
                    "name": "SAVVY BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Base Weapon Power by {. This increases damage!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SIEGE BREAKER",
                    "name": "SIEGE BREAKER",
                    "path": "talents[].detail.description",
                    "text": "+{ Weapon Power for every 10 Sailing Lvs of this character.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 1",
                    "name": "Special Talent 1",
                    "path": "talents[].detail.description",
                    "text": "+1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WARRIOR",
                    "name": "WARRIOR",
                    "path": "talents[].detail.description",
                    "text": "The effect Weapon Power has on Damage Dealt is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(3, <StatBonusModel>{
            "id": "accuracy",
            "name": "Accuracy",
            "group": "Combat",
            "keys": [
                "baseacc",
                "accpct",
                "totacc"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SHAQURACY",
                    "name": "SHAQURACY",
                    "path": "description",
                    "text": "Your secondary stat (WIS for warrior, STR for archer, AGI for mage) gives +{% more Accuracy than normal.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: FLY IN MY DRINK",
                    "name": "FLY IN MY DRINK",
                    "path": "description",
                    "text": "Eww go get me another one, I can't drink this! ...what, why are you looking at me like that? OH right, uh, this gives +{ base Accuracy.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 2",
                    "name": "Bonus 2",
                    "path": "effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "description",
                    "text": "Increases Defence and Accuracy by +{% for all characters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Glitched Acc Formula",
                    "name": "Glitched Acc Formula",
                    "path": "desc",
                    "text": "Boosts Total Accuracy by +2%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "17",
                    "name": "17",
                    "path": "bonus",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "23",
                    "name": "23",
                    "path": "bonus",
                    "text": "+{ Base accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A16",
                    "name": "Wood Mushroom Card",
                    "path": "effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "B5",
                    "name": "Sand Castle Card",
                    "path": "effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "C1",
                    "name": "Copper Ore Card",
                    "path": "effect",
                    "text": "+{ Base accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D6",
                    "name": "Veiny Logs Card",
                    "path": "effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E11",
                    "name": "Neyeptune Card",
                    "path": "effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "4",
                    "name": "4",
                    "path": "bonus",
                    "text": "{% DEF and ACC",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Frostbite Tundra",
                    "name": "Frostbite Tundra",
                    "path": "bonus",
                    "text": "{% DEF and ACC",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "mushG",
                    "name": "Green Mushroom",
                    "path": "desc",
                    "text": "+15% Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer II",
                    "name": "Abomination Slayer II",
                    "path": "description",
                    "text": "You have slain the bored bean abomination! @ +{ Base Tempest Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer XX",
                    "name": "Abomination Slayer XX",
                    "path": "description",
                    "text": "You have slain the purple mushroom abomination! @ +{% Tempest Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer XXV",
                    "name": "Abomination Slayer XXV",
                    "path": "description",
                    "text": "You have slain the squid abomination! @ +{% Tempest Accuracy per POW 10 HP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer XXXI",
                    "name": "Abomination Slayer XXXI",
                    "path": "description",
                    "text": "You have slain the sprout abomination! @ +{% Tempest Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Medallion Magnate",
                    "name": "Medallion Magnate",
                    "path": "description",
                    "text": "Medallions now show up visually next to the monster's name in its Card Info. @ Also, +{% Tempest Damage AND Accuracy per Medallion collected.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Stardust Hoarding",
                    "name": "Stardust Hoarding",
                    "path": "description",
                    "text": "+{% Tempest Accuracy per POW 10 Stardust owned @ Total Bonus: $%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy",
                    "name": "Tempest Accuracy",
                    "path": "description",
                    "text": "+{ Base Accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy I",
                    "name": "Tempest Accuracy I",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy II",
                    "name": "Tempest Accuracy II",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy III",
                    "name": "Tempest Accuracy III",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form @ +{% Multishot chance in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy IV",
                    "name": "Tempest Accuracy IV",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy V",
                    "name": "Tempest Accuracy V",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy VI",
                    "name": "Tempest Accuracy VI",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy VII",
                    "name": "Tempest Accuracy VII",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy VIII",
                    "name": "Tempest Accuracy VIII",
                    "path": "description",
                    "text": "+{% accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Accuracy..?",
                    "name": "Tempest Accuracy..?",
                    "path": "description",
                    "text": "+{% accur.. wait, accuracy? What are you doing in this section?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Bullseye",
                    "name": "Tempest Bullseye",
                    "path": "description",
                    "text": "+{ Base Accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest One Huuuundred and Eighty",
                    "name": "Tempest One Huuuundred and Eighty",
                    "path": "description",
                    "text": "+{ Base Accuracy in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Cheesy Bread",
                    "name": "Cheesy Bread",
                    "path": "bonusText",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DenAmplifierRepo",
                    "key": "1",
                    "name": "ELUSIVE INSTINCT",
                    "path": "description",
                    "text": "Hounds now require { Accuracy for 100% hit chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Snehebatu",
                    "name": "Snehebatu",
                    "path": "passiveBonus",
                    "text": "+{% accuracy and +{% defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain1",
                    "name": "Leafy Chain",
                    "path": "bonuses[].bonus",
                    "text": "Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "AMAROK_SET",
                    "name": "AMAROK_SET",
                    "path": "description",
                    "text": "+{% Accuracy and Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "28",
                    "name": "28",
                    "path": "bonus",
                    "text": "ACCURACY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "94",
                    "name": "94",
                    "path": "bonus",
                    "text": "% ARCANIST ACC",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Cranium Hoarding",
                    "name": "Cranium Hoarding",
                    "path": "description",
                    "text": "+{% Wraith Accuracy per POW 10 Craniums owned",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Accuracy",
                    "name": "Wraith Accuracy",
                    "path": "description",
                    "text": "+{ Base Accuracy in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Accuracy II",
                    "name": "Wraith Accuracy II",
                    "path": "description",
                    "text": "+{ Base Accuracy in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Accuracy III",
                    "name": "Wraith Accuracy III",
                    "path": "description",
                    "text": "+{ Base Accuracy in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Accuracy IV",
                    "name": "Wraith Accuracy IV",
                    "path": "description",
                    "text": "+{ Base Accuracy in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Accuracy V",
                    "name": "Wraith Accuracy V",
                    "path": "description",
                    "text": "+{ Base Accuracy in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith of all Trades",
                    "name": "Wraith of all Trades",
                    "path": "description",
                    "text": "+{% Accuracy, Defence, and HP in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith of all Trades II",
                    "name": "Wraith of all Trades II",
                    "path": "description",
                    "text": "+{% Accuracy, Defence, and HP in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Grounded Software",
                    "name": "Grounded Software",
                    "path": "bonus",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PoppyBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "bonus",
                    "text": "+{% Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Box of Unwanted Stats",
                    "name": "Box of Unwanted Stats",
                    "path": "bonuses[].bonus",
                    "text": "Base Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ButterBar",
                    "name": "Butter Bar",
                    "path": "goldenFoodData.effect",
                    "text": "Increases your Base Accuracy by [. And tastes great!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA16",
                    "name": "Wood Mushroom Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsB5",
                    "name": "Sand Castle Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsC1",
                    "name": "Copper Ore Card",
                    "path": "cardData.effect",
                    "text": "+{ Base accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD6",
                    "name": "Veiny Logs Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE11",
                    "name": "Neyeptune Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain1",
                    "name": "Leafy Chain",
                    "path": "misc1",
                    "text": "+[2, 3, 5] Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant19",
                    "name": "Cedar Pendant",
                    "path": "misc1",
                    "text": "13 Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings12",
                    "name": "Frisbee Ring",
                    "path": "misc1",
                    "text": "35 Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRingsArc0",
                    "name": "Cultist Ring",
                    "path": "misc1",
                    "text": "5% Arcanist Acc",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues15",
                    "name": "Bullseye Statue",
                    "path": "bonus",
                    "text": "%Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA17",
                    "name": "Bullseye Stamp",
                    "path": "bonus",
                    "text": "+{ Base Accuracy.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA31",
                    "name": "Tripleshot Stamp",
                    "path": "bonus",
                    "text": "+{ Base Accuracy",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA5",
                    "name": "Target Stamp",
                    "path": "bonus",
                    "text": "+{ Base Accuracy",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:4",
                    "name": "Combat Stamp:4",
                    "path": "bonus",
                    "text": "BaseAcc",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{ Base Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Centaurii",
                    "name": "Centaurii",
                    "path": "bonuses[]",
                    "text": "+10% Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Robinhood",
                    "name": "Robinhood",
                    "path": "bonuses[]",
                    "text": "+4% Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "14",
                    "name": "Bullseye",
                    "path": "effect",
                    "text": "%@Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "124",
                    "name": "Balanced Spirit",
                    "path": "description",
                    "text": "Boosts Accuracy and DEF by +{%, but lowers damage by -}%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "125",
                    "name": "Precision Power",
                    "path": "description",
                    "text": "+{% Dmg per Refinery Rank if accuracy is 1.5x higher than needed for 100% hit chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "200",
                    "name": "Marauder Style",
                    "path": "description",
                    "text": "+{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "288",
                    "name": "Extendo Rangeo",
                    "path": "description",
                    "text": "Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "425",
                    "name": "Windborne",
                    "path": "description",
                    "text": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "591",
                    "name": "Ghoulish Power",
                    "path": "description",
                    "text": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "641",
                    "name": "Tiptoe Quickness",
                    "path": "description",
                    "text": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "645",
                    "name": "Overaccurate Crit",
                    "path": "description",
                    "text": "+{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "80",
                    "name": "Bullseye",
                    "path": "description",
                    "text": "Increases base Accuracy when attacking all monsters by {",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "124",
                    "name": "Balanced Spirit",
                    "path": "detail.description",
                    "text": "Boosts Accuracy and DEF by +{%, but lowers damage by -}%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "125",
                    "name": "Precision Power",
                    "path": "detail.description",
                    "text": "+{% Dmg per Refinery Rank if accuracy is 1.5x higher than needed for 100% hit chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "200",
                    "name": "Marauder Style",
                    "path": "detail.description",
                    "text": "+{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "288",
                    "name": "Extendo Rangeo",
                    "path": "detail.description",
                    "text": "Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "425",
                    "name": "Windborne",
                    "path": "detail.description",
                    "text": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "591",
                    "name": "Ghoulish Power",
                    "path": "detail.description",
                    "text": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "641",
                    "name": "Tiptoe Quickness",
                    "path": "detail.description",
                    "text": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "645",
                    "name": "Overaccurate Crit",
                    "path": "detail.description",
                    "text": "+{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "80",
                    "name": "Bullseye",
                    "path": "detail.description",
                    "text": "Increases base Accuracy when attacking all monsters by {",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ARCANE CULTIST",
                    "name": "ARCANE CULTIST",
                    "path": "talents[].detail.description",
                    "text": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BOWMAN",
                    "name": "BOWMAN",
                    "path": "talents[].detail.description",
                    "text": "Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DEATH BRINGER",
                    "name": "DEATH BRINGER",
                    "path": "talents[].detail.description",
                    "text": "+{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SQUIRE",
                    "name": "SQUIRE",
                    "path": "talents[].detail.description",
                    "text": "Boosts Accuracy and DEF by +{%, but lowers damage by -}%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 3",
                    "name": "Special Talent 3",
                    "path": "talents[].detail.description",
                    "text": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Accuracy",
                    "name": "Arcanist Accuracy",
                    "path": "description",
                    "text": "+{ Base Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Accuracy II",
                    "name": "Arcanist Accuracy II",
                    "path": "description",
                    "text": "+{ Base Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Accuracy III",
                    "name": "Arcanist Accuracy III",
                    "path": "description",
                    "text": "+{ Base Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Accuracy IV",
                    "name": "Arcanist Accuracy IV",
                    "path": "description",
                    "text": "+{ Base Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Accuracy V",
                    "name": "Arcanist Accuracy V",
                    "path": "description",
                    "text": "+{ Base Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist of All Trades",
                    "name": "Arcanist of All Trades",
                    "path": "description",
                    "text": "+{% Defence and Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist of All Trades II",
                    "name": "Arcanist of All Trades II",
                    "path": "description",
                    "text": "+{% Defence and Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist of All Trades III",
                    "name": "Arcanist of All Trades III",
                    "path": "description",
                    "text": "+{% Defence and Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Doubulon Hoarding",
                    "name": "Doubulon Hoarding",
                    "path": "description",
                    "text": "+{% Arcanist Accuracy per POW 10 Brown Tachyons owned",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Bullseye",
                    "name": "Bullseye",
                    "path": "description",
                    "text": "+{ Accuracy. Useful when you start missing!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Pain",
                    "name": "Balance of Pain",
                    "path": "curse",
                    "text": "-{% Total Defence and Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Precision",
                    "name": "Balance of Precision",
                    "path": "bonus",
                    "text": "+{% Total Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Beefy For Real",
                    "name": "Beefy For Real",
                    "path": "curse",
                    "text": "-{% Total Defence and Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(4, <StatBonusModel>{
            "id": "defence",
            "name": "Defence",
            "group": "Combat",
            "keys": [
                "basedef",
                "def",
                "alldef"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: FMJ",
                    "name": "FMJ",
                    "path": "description",
                    "text": "+{% more defence from Equipment. Also, +1 base Def per Class LV, up to +{.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: CRAB JUICE",
                    "name": "CRAB JUICE",
                    "path": "description",
                    "text": "+{ Starting points in Worship Tower Defence. Of course, a true balloon monkey wouldn't accept handouts like this.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "METAL EXTERIOR",
                    "name": "METAL EXTERIOR",
                    "path": "desc",
                    "text": "Boosts defence by nothing. Also gives +{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 1",
                    "name": "Bonus 1",
                    "path": "effect",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "description",
                    "text": "Increases Defence and Accuracy by +{% for all characters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Firewalled Defence",
                    "name": "Firewalled Defence",
                    "path": "desc",
                    "text": "Boosts Total Defence by +2%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "15",
                    "name": "15",
                    "path": "bonus",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "26",
                    "name": "26",
                    "path": "bonus",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "C4",
                    "name": "Oak Logs Card",
                    "path": "effect",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D17",
                    "name": "Forest Soul Card",
                    "path": "effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E0",
                    "name": "Sheepie Card",
                    "path": "effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G3",
                    "name": "Donut Card",
                    "path": "effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H2",
                    "name": "Maccie Card",
                    "path": "effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y13",
                    "name": "Plasti Doug Card",
                    "path": "effect",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y14",
                    "name": "Golden Giftmas Box Card",
                    "path": "effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y3",
                    "name": "Valenslime Card",
                    "path": "effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "frogP",
                    "name": "Poisonic Frog",
                    "path": "desc",
                    "text": "+15% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer IV",
                    "name": "Abomination Slayer IV",
                    "path": "description",
                    "text": "You have slain the gigafrog abomination! @ +{ Base Tempest Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer XXIV",
                    "name": "Abomination Slayer XXIV",
                    "path": "description",
                    "text": "You have slain the worm abomination! @ +{% Tempest Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer XXXII",
                    "name": "Abomination Slayer XXXII",
                    "path": "description",
                    "text": "You have slain the woodlin abomination! @ +{% Tempest Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Moondust Hoarding",
                    "name": "Moondust Hoarding",
                    "path": "description",
                    "text": "+{% Tempest Defence per POW 10 Moondust owned @ Total Bonus: $%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence",
                    "name": "Tempest Defence",
                    "path": "description",
                    "text": "+{ Base Defence in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence I",
                    "name": "Tempest Defence I",
                    "path": "description",
                    "text": "+{% defence in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence II",
                    "name": "Tempest Defence II",
                    "path": "description",
                    "text": "+{% defence in Tempest Form @ +{% Movement Speed in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence III",
                    "name": "Tempest Defence III",
                    "path": "description",
                    "text": "+{% defence in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence IV",
                    "name": "Tempest Defence IV",
                    "path": "description",
                    "text": "+{% defence in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence V",
                    "name": "Tempest Defence V",
                    "path": "description",
                    "text": "+{% defence in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence VI",
                    "name": "Tempest Defence VI",
                    "path": "description",
                    "text": "+{% defence in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Apple",
                    "name": "Apple",
                    "path": "bonusText",
                    "text": "+{ Base DEF",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Cannoli",
                    "name": "Cannoli",
                    "path": "bonusText",
                    "text": "+{% PTS in Tower Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Snehebatu",
                    "name": "Snehebatu",
                    "path": "passiveBonus",
                    "text": "+{% accuracy and +{% defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain0",
                    "name": "Simple Key Chain",
                    "path": "bonuses[].bonus",
                    "text": "Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain17",
                    "name": "Gilded Key Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain8",
                    "name": "Rustic Key Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "AMAROK_SET",
                    "name": "AMAROK_SET",
                    "path": "description",
                    "text": "+{% Accuracy and Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "50",
                    "name": "50",
                    "path": "bonus",
                    "text": "BASE DEFENCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "7",
                    "name": "7",
                    "path": "bonus",
                    "text": "% DEFENCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "87",
                    "name": "87",
                    "path": "bonus",
                    "text": "% TEMPEST DEFENCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "+10 Max HP for Worship Totem during Tower Defence summon battle",
                    "name": "Worship Totem HPr",
                    "path": "description",
                    "text": "+10 Max HP for Worship Totem during Tower Defence summon battle",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "+5 Max HP for Worship Totem during Tower Defence summon battle",
                    "name": "Worship Totem HP",
                    "path": "description",
                    "text": "+5 Max HP for Worship Totem during Tower Defence summon battle",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Defence",
                    "name": "Wraith Defence",
                    "path": "description",
                    "text": "+{ Base Defence in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Defence II",
                    "name": "Wraith Defence II",
                    "path": "description",
                    "text": "+{ Base Defence in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Defence III",
                    "name": "Wraith Defence III",
                    "path": "description",
                    "text": "+{ Base Defence in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Defence IV",
                    "name": "Wraith Defence IV",
                    "path": "description",
                    "text": "+{ Base Defence in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Defence V",
                    "name": "Wraith Defence V",
                    "path": "description",
                    "text": "+{ Base Defence in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith of all Trades",
                    "name": "Wraith of all Trades",
                    "path": "description",
                    "text": "+{% Accuracy, Defence, and HP in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith of all Trades II",
                    "name": "Wraith of all Trades II",
                    "path": "description",
                    "text": "+{% Accuracy, Defence, and HP in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Grounded Nanochip",
                    "name": "Grounded Nanochip",
                    "path": "bonus",
                    "text": "+{% Total Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MeritocracyBonusRepo",
                    "key": "16",
                    "name": "16",
                    "path": "description",
                    "text": "Get }x more Worship PTS while playing Tower Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PoppyBonusRepo",
                    "key": "1",
                    "name": "1",
                    "path": "bonus",
                    "text": "+{ Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Box of Unwanted Stats",
                    "name": "Box of Unwanted Stats",
                    "path": "bonuses[].bonus",
                    "text": "Base Defence",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsC4",
                    "name": "Oak Logs Card",
                    "path": "cardData.effect",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD17",
                    "name": "Forest Soul Card",
                    "path": "cardData.effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE0",
                    "name": "Sheepie Card",
                    "path": "cardData.effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG3",
                    "name": "Donut Card",
                    "path": "cardData.effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH2",
                    "name": "Maccie Card",
                    "path": "cardData.effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY13",
                    "name": "Plasti Doug Card",
                    "path": "cardData.effect",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY14",
                    "name": "Golden Giftmas Box Card",
                    "path": "cardData.effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY3",
                    "name": "Valenslime Card",
                    "path": "cardData.effect",
                    "text": "+{% Defence from Equipment",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape3",
                    "name": "Radiant Amarok Backstabber",
                    "path": "misc1",
                    "text": "10% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats19",
                    "name": "Platinum Helmet",
                    "path": "misc1",
                    "text": "5% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats28",
                    "name": "Gold Helmet",
                    "path": "misc1",
                    "text": "3% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats53",
                    "name": "Dementia Helmet",
                    "path": "misc1",
                    "text": "6% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats54",
                    "name": "Void Imperium Helmet",
                    "path": "misc1",
                    "text": "8% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats58",
                    "name": "Murmillo Helm",
                    "path": "misc1",
                    "text": "12% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats70",
                    "name": "Lustre Veil",
                    "path": "misc1",
                    "text": "12% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats71",
                    "name": "Diabolical Headcase",
                    "path": "misc1",
                    "text": "16% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain0",
                    "name": "Simple Key Chain",
                    "path": "misc1",
                    "text": "+[1, 2, 5] Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain17",
                    "name": "Gilded Key Chain",
                    "path": "misc1",
                    "text": "+[3, 5, 8] % Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain8",
                    "name": "Rustic Key Chain",
                    "path": "misc1",
                    "text": "+[1, 2, 4] % Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants19",
                    "name": "Trimmed Rune Platelegs",
                    "path": "misc1",
                    "text": "10% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants20",
                    "name": "Efaunt Hipilium",
                    "path": "misc1",
                    "text": "5% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants21",
                    "name": "Void Imperium Shardshins",
                    "path": "misc1",
                    "text": "7% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants24",
                    "name": "Lustre Scales",
                    "path": "misc1",
                    "text": "9% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants25",
                    "name": "Diabolical Trimed Leg Guards",
                    "path": "misc1",
                    "text": "13% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants6",
                    "name": "Dementia Shins",
                    "path": "misc1",
                    "text": "3% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings11",
                    "name": "Defenders Dignity",
                    "path": "misc1",
                    "text": "4% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings27",
                    "name": "Protectors Pride",
                    "path": "misc1",
                    "text": "6% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRingsTempest5",
                    "name": "Tempest Ring of Defense",
                    "path": "misc1",
                    "text": "25% Tempest Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts32",
                    "name": "Lustre Chestplate",
                    "path": "misc1",
                    "text": "6% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts33",
                    "name": "Diabolical Abdomen",
                    "path": "misc1",
                    "text": "11% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes20",
                    "name": "Amarok Paws",
                    "path": "misc1",
                    "text": "3% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes22",
                    "name": "Void Imperium Kicks",
                    "path": "misc1",
                    "text": "8% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes24",
                    "name": "Lustre Shieldshoe",
                    "path": "misc1",
                    "text": "10% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes25",
                    "name": "Diabolical Toe Tips",
                    "path": "misc1",
                    "text": "13% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes4",
                    "name": "Platinum Boots",
                    "path": "misc1",
                    "text": "5% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes5",
                    "name": "Dementia Boots",
                    "path": "misc1",
                    "text": "7% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues8",
                    "name": "Thicc Skin Statue",
                    "path": "bonus",
                    "text": "Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG3",
                    "name": "Golden Meat Pie",
                    "path": "goldenFoodData.effect",
                    "text": "Increases your Total Defence by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolAmarokA",
                    "name": "Granite Obol of Amarok's Stare",
                    "path": "misc1",
                    "text": "4% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA21",
                    "name": "Buckler Stamp",
                    "path": "bonus",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA6",
                    "name": "Shield Stamp",
                    "path": "bonus",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:5",
                    "name": "Combat Stamp:5",
                    "path": "bonus",
                    "text": "BaseDef",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{ Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Fatty Doodoo",
                    "name": "Fatty Doodoo",
                    "path": "bonuses[]",
                    "text": "+5% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Murmollio",
                    "name": "Murmollio",
                    "path": "bonuses[]",
                    "text": "+10% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Ned Kelly",
                    "name": "Ned Kelly",
                    "path": "bonuses[]",
                    "text": "+6% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Forsaken",
                    "name": "The Forsaken",
                    "path": "bonuses[]",
                    "text": "-50% Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "7",
                    "name": "Thicc Skin",
                    "path": "effect",
                    "text": "@Base Defence",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "122",
                    "name": "Bricky Skin",
                    "path": "description",
                    "text": "Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "127",
                    "name": "Shieldiest Statues",
                    "path": "description",
                    "text": "'Power', 'Mining', and 'Defence' statues give {% higher bonuses",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "201",
                    "name": "Bulwark Style",
                    "path": "description",
                    "text": "+{% Wraith Defence and HP per 100 Grimoire Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "425",
                    "name": "Windborne",
                    "path": "description",
                    "text": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "591",
                    "name": "Ghoulish Power",
                    "path": "description",
                    "text": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "122",
                    "name": "Bricky Skin",
                    "path": "detail.description",
                    "text": "Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "127",
                    "name": "Shieldiest Statues",
                    "path": "detail.description",
                    "text": "'Power', 'Mining', and 'Defence' statues give {% higher bonuses",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "201",
                    "name": "Bulwark Style",
                    "path": "detail.description",
                    "text": "+{% Wraith Defence and HP per 100 Grimoire Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "425",
                    "name": "Windborne",
                    "path": "detail.description",
                    "text": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "591",
                    "name": "Ghoulish Power",
                    "path": "detail.description",
                    "text": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ARCANE CULTIST",
                    "name": "ARCANE CULTIST",
                    "path": "talents[].detail.description",
                    "text": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DEATH BRINGER",
                    "name": "DEATH BRINGER",
                    "path": "talents[].detail.description",
                    "text": "+{% Wraith Defence and HP per 100 Grimoire Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SQUIRE",
                    "name": "SQUIRE",
                    "path": "talents[].detail.description",
                    "text": "Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Defence",
                    "name": "Arcanist Defence",
                    "path": "description",
                    "text": "+{ Base Defence in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Defence II",
                    "name": "Arcanist Defence II",
                    "path": "description",
                    "text": "+{ Base Defence in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Defence III",
                    "name": "Arcanist Defence III",
                    "path": "description",
                    "text": "+{ Base Defence in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Defence IV",
                    "name": "Arcanist Defence IV",
                    "path": "description",
                    "text": "+{ Base Defence in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist of All Trades",
                    "name": "Arcanist of All Trades",
                    "path": "description",
                    "text": "+{% Defence and Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist of All Trades II",
                    "name": "Arcanist of All Trades II",
                    "path": "description",
                    "text": "+{% Defence and Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist of All Trades III",
                    "name": "Arcanist of All Trades III",
                    "path": "description",
                    "text": "+{% Defence and Accuracy in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Steel Guard",
                    "name": "Steel Guard",
                    "path": "description",
                    "text": "+{ Defence. Useful when monsters start hurting!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Pain",
                    "name": "Balance of Pain",
                    "path": "curse",
                    "text": "-{% Total Defence and Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Beefy For Real",
                    "name": "Beefy For Real",
                    "path": "curse",
                    "text": "-{% Total Defence and Accuracy",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(5, <StatBonusModel>{
            "id": "crit-chance",
            "name": "Crit Chance",
            "group": "Combat",
            "keys": [
                "crit",
                "critchance",
                "critchance"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: CHEAP SHOT",
                    "name": "CHEAP SHOT",
                    "path": "description",
                    "text": "+{% critical Chance, as it increases the chance for your attack to hit the monster's privates, and for the monster to be male.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Amplifier",
                    "name": "Amplifier",
                    "path": "combatDescription",
                    "text": "When in combat, all Mobs have +10% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Fastidious",
                    "name": "Fastidious",
                    "path": "description",
                    "text": "Permanently gives all Mobs +1% Crit Chance, +5% Crit DMG, and +2% ability regen speed. After 20 stacks, additional stacks give less bonus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Fastihoop",
                    "name": "Fastihoop",
                    "path": "combatDescription",
                    "text": "When in combat, all Mobs have a +20% crit chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Miasma",
                    "name": "Miasma",
                    "path": "description",
                    "text": "Fully heal all Mobs. Also, for 60 sec all enemies have -100% crit chance and all Mobs have +20% block chance. Always starts 100% filled",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Opticular",
                    "name": "Opticular",
                    "path": "description",
                    "text": "Permanently boosts the Crit Chance of all Mobs. Only recharges when an attack Critical Hits",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Sniper",
                    "name": "Sniper",
                    "path": "description",
                    "text": "Fires a bullet at farthest enemy. 200% Damage, +30% Crit chance, 4x Crit DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "13",
                    "name": "13",
                    "path": "bonus",
                    "text": "+{% Critical Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "81",
                    "name": "81",
                    "path": "bonus",
                    "text": "+{% Critical Chance (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A11",
                    "name": "Rat Card",
                    "path": "effect",
                    "text": "+{% Critical Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E12",
                    "name": "Xylobone Card",
                    "path": "effect",
                    "text": "+{% Critical Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G12",
                    "name": "Flombeige Card",
                    "path": "effect",
                    "text": "+{% Critical Chance (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "9",
                    "name": "9",
                    "path": "bonus",
                    "text": "{% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Hyperion Nebula",
                    "name": "Hyperion Nebula",
                    "path": "bonus",
                    "text": "{% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer VII",
                    "name": "Abomination Slayer VII",
                    "path": "description",
                    "text": "You have slain the sandypot abomination! @ +{% Tempest Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Crits",
                    "name": "Tempest Crits",
                    "path": "description",
                    "text": "+{% Critical Hit chance in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Mutton",
                    "name": "Mutton",
                    "path": "bonusText",
                    "text": "+{% Crit Chance",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "0:% CRIT CHANCE",
                    "name": "0:% CRIT CHANCE",
                    "path": "effect",
                    "text": "% CRIT CHANCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Dead Book",
                    "name": "Dead Book",
                    "path": "description",
                    "text": "+{% Dmg and Crit chance for each monster type you defeat, even before getting this.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Horn of the Foal",
                    "name": "Horn of the Foal",
                    "path": "description",
                    "text": "+15% Crit Chance, +{% Crit Dmg, and -60% max HP. Oh, and Non Crits deal no damage.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Sharp Eye",
                    "name": "Sharp Eye",
                    "path": "description",
                    "text": "Increases critical hit chance by +{%. Critical hits are epic!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Sneaky Cap",
                    "name": "Sneaky Cap",
                    "path": "description",
                    "text": "For every minute you go undamaged, +{% crit chance, up to +30%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain13",
                    "name": "Frozen Tart Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Dungeon",
                    "name": "Dungeon",
                    "path": "passives[].effect",
                    "text": "Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "23",
                    "name": "23",
                    "path": "bonus",
                    "text": "% CRIT CHANCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "31",
                    "name": "31",
                    "path": "bonus",
                    "text": "% CRIT CHANCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Crits",
                    "name": "Wraith Crits",
                    "path": "description",
                    "text": "+{% Crit Chance in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Civil War Memory Box",
                    "name": "Civil War Memory Box",
                    "path": "bonuses[].bonus",
                    "text": "% Critical Chance",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA11",
                    "name": "Rat Card",
                    "path": "cardData.effect",
                    "text": "+{% Critical Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE12",
                    "name": "Xylobone Card",
                    "path": "cardData.effect",
                    "text": "+{% Critical Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG12",
                    "name": "Flombeige Card",
                    "path": "cardData.effect",
                    "text": "+{% Critical Chance (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain13",
                    "name": "Frozen Tart Chain",
                    "path": "misc1",
                    "text": "+[1.5, 2.5, 3] % Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching5",
                    "name": "Eclectic Ordeal",
                    "path": "misc1",
                    "text": "5% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings16",
                    "name": "Efaunt Trunculus",
                    "path": "misc1",
                    "text": "2% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues14",
                    "name": "Beholder Statue",
                    "path": "bonus",
                    "text": "%Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy12",
                    "name": "Megalodon",
                    "path": "misc1",
                    "text": "15% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica12",
                    "name": "Megalodon",
                    "path": "misc1",
                    "text": "15% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Fallen Titan",
                    "name": "The Fallen Titan",
                    "path": "bonuses[]",
                    "text": "+4% Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "13",
                    "name": "Beholder",
                    "path": "effect",
                    "text": "%@Crit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "202",
                    "name": "Famine O' Fish",
                    "path": "description",
                    "text": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "267",
                    "name": "I See You",
                    "path": "description",
                    "text": "Increases Critical Hit Chance by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "427",
                    "name": "Pumpin' Power",
                    "path": "description",
                    "text": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "447",
                    "name": "Farsight",
                    "path": "description",
                    "text": "Increases Crit Chance by {% and Crit Dmg by }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "592",
                    "name": "Labotomizer",
                    "path": "description",
                    "text": "+{% Arcanist Critical Hit chance per 10 Laboratory LV",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "640",
                    "name": "Mega Crit",
                    "path": "description",
                    "text": "+{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "645",
                    "name": "Overaccurate Crit",
                    "path": "description",
                    "text": "+{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "202",
                    "name": "Famine O' Fish",
                    "path": "detail.description",
                    "text": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "267",
                    "name": "I See You",
                    "path": "detail.description",
                    "text": "Increases Critical Hit Chance by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "427",
                    "name": "Pumpin' Power",
                    "path": "detail.description",
                    "text": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "447",
                    "name": "Farsight",
                    "path": "detail.description",
                    "text": "Increases Crit Chance by {% and Crit Dmg by }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "592",
                    "name": "Labotomizer",
                    "path": "detail.description",
                    "text": "+{% Arcanist Critical Hit chance per 10 Laboratory LV",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "640",
                    "name": "Mega Crit",
                    "path": "detail.description",
                    "text": "+{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "645",
                    "name": "Overaccurate Crit",
                    "path": "detail.description",
                    "text": "+{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ARCANE CULTIST",
                    "name": "ARCANE CULTIST",
                    "path": "talents[].detail.description",
                    "text": "+{% Arcanist Critical Hit chance per 10 Laboratory LV",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "CALM BASICS",
                    "name": "CALM BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Critical Hit Chance by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DEATH BRINGER",
                    "name": "DEATH BRINGER",
                    "path": "talents[].detail.description",
                    "text": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SAVVY BASICS",
                    "name": "SAVVY BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Crit Chance by {% and Crit Dmg by }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 2",
                    "name": "Special Talent 2",
                    "path": "talents[].detail.description",
                    "text": "+{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 3",
                    "name": "Special Talent 3",
                    "path": "talents[].detail.description",
                    "text": "+{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Crits",
                    "name": "Arcanist Crits",
                    "path": "description",
                    "text": "+{% Critical Hit chance in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Circular Criticals",
                    "name": "Circular Criticals",
                    "path": "bonus",
                    "text": "+{% Critical Hit Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipTowerTraitRepo",
                    "key": "+{% dmg to monsters below 60% HP",
                    "name": "+{% dmg to monsters below 60% HP",
                    "path": "upgradedBonus",
                    "text": "All towers in range gain +{% crit chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(6, <StatBonusModel>{
            "id": "crit-damage",
            "name": "Crit Damage",
            "group": "Combat",
            "keys": [
                "critdmg"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BAPPITY BOOPITY",
                    "name": "BAPPITY BOOPITY",
                    "path": "description",
                    "text": "+{% critical Damage. Badabing, badaboom! Or in Italian, Babadabinga, babadaboomahh!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Fastidious",
                    "name": "Fastidious",
                    "path": "description",
                    "text": "Permanently gives all Mobs +1% Crit Chance, +5% Crit DMG, and +2% ability regen speed. After 20 stacks, additional stacks give less bonus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Sniper",
                    "name": "Sniper",
                    "path": "description",
                    "text": "Fires a bullet at farthest enemy. 200% Damage, +30% Crit chance, 4x Crit DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "19",
                    "name": "19",
                    "path": "bonus",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "B7",
                    "name": "Mashed Potato Card",
                    "path": "effect",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E7",
                    "name": "Thermister Card",
                    "path": "effect",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y9",
                    "name": "Egg Capsule Card",
                    "path": "effect",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer XVI",
                    "name": "Abomination Slayer XVI",
                    "path": "description",
                    "text": "You have slain the snowman abomination! @ +{% Tempest Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Maxhit",
                    "name": "Tempest Maxhit",
                    "path": "description",
                    "text": "+{% Crit DMG in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "0:% CRIT DMG",
                    "name": "0:% CRIT DMG",
                    "path": "effect",
                    "text": "% CRIT DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Horn of the Foal",
                    "name": "Horn of the Foal",
                    "path": "description",
                    "text": "+15% Crit Chance, +{% Crit Dmg, and -60% max HP. Oh, and Non Crits deal no damage.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Sucker Punch",
                    "name": "Sucker Punch",
                    "path": "description",
                    "text": "Increases Critical Damage by +{%",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "22",
                    "name": "22",
                    "path": "bonus",
                    "text": "% CRIT DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "35",
                    "name": "35",
                    "path": "bonus",
                    "text": "% CRIT DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "88",
                    "name": "88",
                    "path": "bonus",
                    "text": "% TEMPEST CRIT DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Wraith Strikeforce",
                    "name": "Wraith Strikeforce",
                    "path": "description",
                    "text": "+{% Crit DMG in Wraith Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsB7",
                    "name": "Mashed Potato Card",
                    "path": "cardData.effect",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE7",
                    "name": "Thermister Card",
                    "path": "cardData.effect",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY9",
                    "name": "Egg Capsule Card",
                    "path": "cardData.effect",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows7",
                    "name": "Blizzard Bow",
                    "path": "misc1",
                    "text": "5% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows8",
                    "name": "Blackhole Bow",
                    "path": "misc1",
                    "text": "5% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats60",
                    "name": "Adornment of the High Priest",
                    "path": "misc1",
                    "text": "30% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRingsTempest7",
                    "name": "Tempest Ring of Death",
                    "path": "misc1",
                    "text": "30% Tempest Crit Dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues6",
                    "name": "Kachow Statue",
                    "path": "bonus",
                    "text": "%Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword2",
                    "name": "The Ice Breaker",
                    "path": "misc1",
                    "text": "5% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword3",
                    "name": "Deuscythe",
                    "path": "misc1",
                    "text": "5% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands3",
                    "name": "Spriggly Storm",
                    "path": "misc1",
                    "text": "5% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands7",
                    "name": "Grey Gatsby",
                    "path": "misc1",
                    "text": "5% Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA8",
                    "name": "Kapow Stamp",
                    "path": "bonus",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:7",
                    "name": "Combat Stamp:7",
                    "path": "bonus",
                    "text": "CritDmg",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "5",
                    "name": "Kachow",
                    "path": "effect",
                    "text": "%@Crit Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "167",
                    "name": "Divine Intervention",
                    "path": "description",
                    "text": "While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "202",
                    "name": "Famine O' Fish",
                    "path": "description",
                    "text": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "447",
                    "name": "Farsight",
                    "path": "description",
                    "text": "Increases Crit Chance by {% and Crit Dmg by }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "7",
                    "name": "Kapow!",
                    "path": "description",
                    "text": "Increases Crit Damage by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "167",
                    "name": "Divine Intervention",
                    "path": "detail.description",
                    "text": "While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "202",
                    "name": "Famine O' Fish",
                    "path": "detail.description",
                    "text": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "447",
                    "name": "Farsight",
                    "path": "detail.description",
                    "text": "Increases Crit Chance by {% and Crit Dmg by }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "7",
                    "name": "Kapow!",
                    "path": "detail.description",
                    "text": "Increases Crit Damage by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DEATH BRINGER",
                    "name": "DEATH BRINGER",
                    "path": "talents[].detail.description",
                    "text": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DIVINE KNIGHT",
                    "name": "DIVINE KNIGHT",
                    "path": "talents[].detail.description",
                    "text": "While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SAVVY BASICS",
                    "name": "SAVVY BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Crit Chance by {% and Crit Dmg by }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Arcanist Supercharge",
                    "name": "Arcanist Supercharge",
                    "path": "description",
                    "text": "+{% Critical Damage in Arcanist Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Circular Criticals",
                    "name": "Circular Criticals",
                    "path": "curse",
                    "text": "-{% Critical Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(7, <StatBonusModel>{
            "id": "boss-damage",
            "name": "Boss Damage",
            "group": "Combat",
            "keys": [
                "bossdmg"
            ],
            "grants": [
                {
                    "repository": "CardBonusRepo",
                    "key": "71",
                    "name": "71",
                    "path": "bonus",
                    "text": "+{% Dungeon Boss Dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "X8",
                    "name": "Cactopunk Card",
                    "path": "effect",
                    "text": "+{% Dungeon Boss Dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "0:% BOSS DAMAGE",
                    "name": "0:% BOSS DAMAGE",
                    "path": "effect",
                    "text": "% BOSS DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "1:% BOSS DAMAGE",
                    "name": "1:% BOSS DAMAGE",
                    "path": "effect",
                    "text": "% BOSS DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Boss Skull",
                    "name": "Boss Skull",
                    "path": "description",
                    "text": "Increases boss damage by +{%",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "33",
                    "name": "33",
                    "path": "bonus",
                    "text": "% BOSS DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "5",
                    "name": "5",
                    "path": "bonus",
                    "text": "% BOSS DAMAGE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsX8",
                    "name": "Cactopunk Card",
                    "path": "cardData.effect",
                    "text": "+{% Dungeon Boss Dmg",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings6",
                    "name": "Death Wish",
                    "path": "misc1",
                    "text": "5% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings7",
                    "name": "Pugilist Demise",
                    "path": "misc1",
                    "text": "20% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings8",
                    "name": "The Used Bandaid",
                    "path": "misc1",
                    "text": "0% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings9",
                    "name": "Chat Ring",
                    "path": "misc1",
                    "text": "0% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolEfauntA",
                    "name": "Skeletal Obol of Efaunt's Gaze",
                    "path": "misc1",
                    "text": "5% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA23",
                    "name": "Sukka Foo",
                    "path": "stampData.upgradeText",
                    "text": "{}% Boss Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy11",
                    "name": "YumYum Sheriff",
                    "path": "misc1",
                    "text": "12% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica11",
                    "name": "YumYum Sheriff",
                    "path": "misc1",
                    "text": "12% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:18",
                    "name": "Combat Stamp:18",
                    "path": "bonus",
                    "text": "BossDmg",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Gor Bowzor",
                    "name": "Gor Bowzor",
                    "path": "bonuses[]",
                    "text": "+12% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Fallen Titan",
                    "name": "The Fallen Titan",
                    "path": "bonuses[]",
                    "text": "+3% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Boss Decimation",
                    "name": "Boss Decimation",
                    "path": "description",
                    "text": "+{% Boss Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(8, <StatBonusModel>{
            "id": "movement-speed",
            "name": "Movement Speed",
            "group": "Combat",
            "keys": [
                "movespeed",
                "movspd"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: QUICK SLAP",
                    "name": "QUICK SLAP",
                    "path": "description",
                    "text": "Increases base damage by +$. This bonus increases based on how much Movement Speed you have above 110%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "TUFT OF HAIR",
                    "name": "TUFT OF HAIR",
                    "path": "desc",
                    "text": "Boosts movement speed by +{% if under 175%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "6",
                    "name": "6",
                    "path": "bonus",
                    "text": "+{ Move Spd",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "86",
                    "name": "86",
                    "path": "bonus",
                    "text": "+{% Dungeon Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A5",
                    "name": "Baby Boa Card",
                    "path": "effect",
                    "text": "+{ Move Spd",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "X21",
                    "name": "Vengeful Grandfrogger Card",
                    "path": "effect",
                    "text": "+{% Dungeon Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "5 Minute Mile",
                    "name": "5 Minute Mile",
                    "path": "description",
                    "text": "+{% Movement Speed in Tempest Mode. @ Have you ever run a 5 minute mile? I haven't, but I'll edit this if I ever do!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer III",
                    "name": "Abomination Slayer III",
                    "path": "description",
                    "text": "You have slain the carrot abomination! @ +{% Tempest Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Tempest Defence II",
                    "name": "Tempest Defence II",
                    "path": "description",
                    "text": "+{% defence in Tempest Form @ +{% Movement Speed in Tempest Form",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "1:% MOVE SPEED",
                    "name": "1:% MOVE SPEED",
                    "path": "effect",
                    "text": "% MOVE SPEED",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Sandulls",
                    "name": "Sandulls",
                    "path": "description",
                    "text": "Increases your Move Speed by +{%",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain2",
                    "name": "Red Sneaker Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Dungeon",
                    "name": "Dungeon",
                    "path": "passives[].effect",
                    "text": "Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "1",
                    "name": "1",
                    "path": "bonus",
                    "text": "% MOVEMENT SPEED",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "36",
                    "name": "36",
                    "path": "bonus",
                    "text": "% MOVE SPEED",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Grounded Motherboard",
                    "name": "Grounded Motherboard",
                    "path": "bonus",
                    "text": "+{% Move Speed if total is less than 170%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MinigameUpgradeRepo",
                    "key": "Darts:3",
                    "name": "Darts:3",
                    "path": "text",
                    "text": "+{% Movement Speed, so you can run faster!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA5",
                    "name": "Baby Boa Card",
                    "path": "cardData.effect",
                    "text": "+{ Move Spd",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsX21",
                    "name": "Vengeful Grandfrogger Card",
                    "path": "cardData.effect",
                    "text": "+{% Dungeon Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats59",
                    "name": "Conquistador Plume",
                    "path": "misc1",
                    "text": "8% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain2",
                    "name": "Red Sneaker Chain",
                    "path": "misc1",
                    "text": "+[1, 1.5, 2] % Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings15",
                    "name": "Sanic Ring",
                    "path": "misc1",
                    "text": "1% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes10",
                    "name": "Flap Flops",
                    "path": "misc1",
                    "text": "3% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes11",
                    "name": "Floop Flops",
                    "path": "misc1",
                    "text": "4% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes12",
                    "name": "Flux Flops",
                    "path": "misc1",
                    "text": "5% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes21",
                    "name": "Efaunts Broken Ankles",
                    "path": "misc1",
                    "text": "2% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes9",
                    "name": "Flip Flops",
                    "path": "misc1",
                    "text": "2% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues2",
                    "name": "Speed Statue",
                    "path": "bonus",
                    "text": "%Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands4",
                    "name": "Microphone",
                    "path": "misc1",
                    "text": "5% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands6",
                    "name": "Crows Nest",
                    "path": "misc1",
                    "text": "5% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPlatinumSpeed",
                    "name": "Platinum Obol of Blinding Speed",
                    "path": "misc1",
                    "text": "2% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA18",
                    "name": "Feather Stamp",
                    "path": "bonus",
                    "text": "+{% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Blue Hedgehog",
                    "name": "Blue Hedgehog",
                    "path": "bonuses[]",
                    "text": "+4% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Fatty Doodoo",
                    "name": "Fatty Doodoo",
                    "path": "bonuses[]",
                    "text": "-3% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Flexo Bendo",
                    "name": "Flexo Bendo",
                    "path": "bonuses[]",
                    "text": "+2% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Robinhood",
                    "name": "Robinhood",
                    "path": "bonuses[]",
                    "text": "+2% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Bulwark",
                    "name": "The Bulwark",
                    "path": "bonuses[]",
                    "text": "-12% Movement Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "1",
                    "name": "Speed",
                    "path": "effect",
                    "text": "%@Move Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "266",
                    "name": "Featherweight",
                    "path": "description",
                    "text": "Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "273",
                    "name": "Strafe",
                    "path": "description",
                    "text": "Temporarily boosts Movement Speed by {% for } minutes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "641",
                    "name": "Tiptoe Quickness",
                    "path": "description",
                    "text": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "77",
                    "name": "Feather Flight",
                    "path": "description",
                    "text": "Increases Movement Speed by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "266",
                    "name": "Featherweight",
                    "path": "detail.description",
                    "text": "Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "273",
                    "name": "Strafe",
                    "path": "detail.description",
                    "text": "Temporarily boosts Movement Speed by {% for } minutes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "641",
                    "name": "Tiptoe Quickness",
                    "path": "detail.description",
                    "text": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "77",
                    "name": "Feather Flight",
                    "path": "detail.description",
                    "text": "Increases Movement Speed by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ARCHER",
                    "name": "ARCHER",
                    "path": "talents[].detail.description",
                    "text": "Temporarily boosts Movement Speed by {% for } minutes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEGINNER",
                    "name": "BEGINNER",
                    "path": "talents[].detail.description",
                    "text": "Increases Movement Speed by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "CALM BASICS",
                    "name": "CALM BASICS",
                    "path": "talents[].detail.description",
                    "text": "Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 3",
                    "name": "Special Talent 3",
                    "path": "talents[].detail.description",
                    "text": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(9, <StatBonusModel>{
            "id": "multikill",
            "name": "Multikill",
            "group": "Combat",
            "keys": [
                "overkill"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: MR MASSACRE",
                    "name": "MR MASSACRE",
                    "path": "description",
                    "text": "+{% Multikill per damage tier. Remember, damage tier is shown by the Purple Bar in AFK info, and multikill is bigtime for resources",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: SLOWERGY DRINK",
                    "name": "SLOWERGY DRINK",
                    "path": "description",
                    "text": "+{% Base Multikill per Multikill Tier for all worlds. Stack them skulls!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 8",
                    "name": "Bonus 8",
                    "path": "effect",
                    "text": "+{% Multikill per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "bloque",
                    "name": "Bloque",
                    "path": "shinyBonus.description",
                    "text": "+{% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "ram",
                    "name": "Dedotated Ram",
                    "path": "shinyBonus.description",
                    "text": "+{% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "ratB",
                    "name": "Rat",
                    "path": "shinyBonus.description",
                    "text": "+{% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "snakeG",
                    "name": "Baby Boa",
                    "path": "shinyBonus.description",
                    "text": "+{% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "80",
                    "name": "80",
                    "path": "bonus",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G10",
                    "name": "Clammie Card",
                    "path": "effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H1",
                    "name": "Suggma Card",
                    "path": "effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "I5",
                    "name": "Woodlin Spirit Card",
                    "path": "effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z23",
                    "name": "Sovereign Emperor Card",
                    "path": "effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "11",
                    "name": "11",
                    "path": "bonus",
                    "text": "{% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Spirited Valley",
                    "name": "Spirited Valley",
                    "path": "bonus",
                    "text": "{% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ClamworksUpgradeRepo",
                    "key": "3",
                    "name": "MULTI-SCALPING",
                    "path": "description",
                    "text": "Boosts pearl value based on your Multikill! Currently gives }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ConstructionBuildingRepo",
                    "key": "Death Note",
                    "name": "Death Note",
                    "path": "bonus",
                    "text": "+{% Multikill Bonus",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "15",
                    "name": "Multikill",
                    "path": "description",
                    "text": "Boost base Multikill here by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "6",
                    "name": "Big Hit Multkill",
                    "path": "description",
                    "text": "Boost your Multikill Per Dmg Tier here to {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain16",
                    "name": "Pincer Hand Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "29",
                    "name": "29",
                    "path": "bonus",
                    "text": "% MULTIKILL",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "71",
                    "name": "71",
                    "path": "bonus",
                    "text": "% MULTIKILL PER TIER",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleMeasurementRepo",
                    "key": "9",
                    "name": "9",
                    "path": "description",
                    "text": "+{% MULTIKILL PER TIER",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Wood Chip",
                    "name": "Wood Chip",
                    "path": "bonus",
                    "text": "+{% Multikill per Damage Tier for all worlds",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Utilitarian Capsule",
                    "name": "Utilitarian Capsule",
                    "path": "bonuses[].bonus",
                    "text": "% Multikill per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Trilobite Rock",
                    "name": "Trilobite Rock",
                    "path": "bonus",
                    "text": "+{% multikill per damage tier.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SaltLickRepo",
                    "key": "Refinery5",
                    "name": "Purple Salt",
                    "path": "desc",
                    "text": "+{% Multikill Rate for all worlds. All of them!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG10",
                    "name": "Clammie Card",
                    "path": "cardData.effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH1",
                    "name": "Suggma Card",
                    "path": "cardData.effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsI5",
                    "name": "Woodlin Spirit Card",
                    "path": "cardData.effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ23",
                    "name": "Sovereign Emperor Card",
                    "path": "cardData.effect",
                    "text": "+{% Multikill per tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats106",
                    "name": "Crown of the Gods",
                    "path": "misc2",
                    "text": "22% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats119",
                    "name": "Emperor Kabuto",
                    "path": "misc2",
                    "text": "30% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats64",
                    "name": "Nuget Cake Fedora",
                    "path": "misc1",
                    "text": "15% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain16",
                    "name": "Pincer Hand Chain",
                    "path": "misc1",
                    "text": "+[5, 7, 12] % Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag25",
                    "name": "Tome Elite Nametag",
                    "path": "misc2",
                    "text": "12% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag4",
                    "name": "Vman Nametag",
                    "path": "misc1",
                    "text": "10% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica25",
                    "name": "Tome Elite Nametag",
                    "path": "misc2",
                    "text": "12% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica4",
                    "name": "Vman Nametag",
                    "path": "misc1",
                    "text": "10% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants30",
                    "name": "Tatters of the Gods",
                    "path": "misc2",
                    "text": "14% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants31",
                    "name": "Emperor Zubon",
                    "path": "misc2",
                    "text": "20% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant22",
                    "name": "Hallowed Tail Pendant",
                    "path": "misc1",
                    "text": "30% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts38",
                    "name": "Robe of the Gods",
                    "path": "misc2",
                    "text": "16% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts39",
                    "name": "Emperor Sokutai Ho",
                    "path": "misc2",
                    "text": "25% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes38",
                    "name": "Drip of the Gods",
                    "path": "misc2",
                    "text": "12% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes40",
                    "name": "Emperor Geta",
                    "path": "misc2",
                    "text": "20% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolBronzeKill",
                    "name": "Bronze Obol of Multikill",
                    "path": "misc1",
                    "text": "1% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolGoldKill",
                    "name": "Golden Obol of Ultrakill",
                    "path": "misc1",
                    "text": "3% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolHyper3",
                    "name": "Hyper Obol of Destruction",
                    "path": "misc1",
                    "text": "2% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolHyperB3",
                    "name": "Hyper Obol of Decimation",
                    "path": "misc1",
                    "text": "6% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPinkKill",
                    "name": "Dementia Obol of Killionaire",
                    "path": "misc1",
                    "text": "10% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPlatinumKill",
                    "name": "Platinum Obol of Killimanjaro",
                    "path": "misc1",
                    "text": "5% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolSilverKill",
                    "name": "Silver Obol of Megakill",
                    "path": "misc1",
                    "text": "2% Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC19",
                    "name": "Multikill Stamp",
                    "path": "bonus",
                    "text": "+{% Base Multikill Rate, for all worlds.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Misc Stamp:13",
                    "name": "Misc Stamp:13",
                    "path": "bonus",
                    "text": "Overkill",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Misc Stamp",
                    "name": "Misc Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Base Multikill Rate, for all worlds.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Cullingo",
                    "name": "Cullingo",
                    "path": "bonuses[]",
                    "text": "+15% Total Multikill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Killian Maximus",
                    "name": "Killian Maximus",
                    "path": "bonuses[]",
                    "text": "+3% Multikill Per Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "46",
                    "name": "Void Radius",
                    "path": "description",
                    "text": "Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "469",
                    "name": "Mana Is Life",
                    "path": "description",
                    "text": "{% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "58",
                    "name": "Master Of The System",
                    "path": "description",
                    "text": "+{% Multikill per tier per 5 maps of Speedrun highscore. Applies to all characters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "643",
                    "name": "Coins For Charon",
                    "path": "description",
                    "text": "+{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "654",
                    "name": "Monolithialism",
                    "path": "description",
                    "text": "+{% MultiKill per unique Onyx Statue you have",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "46",
                    "name": "Void Radius",
                    "path": "detail.description",
                    "text": "Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "469",
                    "name": "Mana Is Life",
                    "path": "detail.description",
                    "text": "{% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "58",
                    "name": "Master Of The System",
                    "path": "detail.description",
                    "text": "+{% Multikill per tier per 5 maps of Speedrun highscore. Applies to all characters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "643",
                    "name": "Coins For Charon",
                    "path": "detail.description",
                    "text": "+{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "654",
                    "name": "Monolithialism",
                    "path": "detail.description",
                    "text": "+{% MultiKill per unique Onyx Statue you have",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 3",
                    "name": "Special Talent 3",
                    "path": "talents[].detail.description",
                    "text": "+{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 4",
                    "name": "Special Talent 4",
                    "path": "talents[].detail.description",
                    "text": "+{% MultiKill per unique Onyx Statue you have",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "VOIDWALKER",
                    "name": "VOIDWALKER",
                    "path": "talents[].detail.description",
                    "text": "Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIZARD",
                    "name": "WIZARD",
                    "path": "talents[].detail.description",
                    "text": "{% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Pain",
                    "name": "Balance of Pain",
                    "path": "bonus",
                    "text": "+{% Multikill per Damage Tier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(10, <StatBonusModel>{
            "id": "class-exp",
            "name": "Class EXP",
            "group": "Progression",
            "keys": [
                "monsterexp",
                "monsterexp"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: GRIND TIME",
                    "name": "GRIND TIME",
                    "path": "description",
                    "text": "+{% Class EXP. The go-to active bubble for anyone who wants to reach max level faster and finally start playing the game!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: CRABOMAYSE",
                    "name": "CRABOMAYSE",
                    "path": "description",
                    "text": "+{% Class EXP gain MULTIPLIER! What? No, don't thank Lava, thank ME!!! I'm the one giving you my bonus!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: MIMICRAUGHT",
                    "name": "MIMICRAUGHT",
                    "path": "description",
                    "text": "+{% EXP from monsters. Sorry, I know this is a lame bonus. Send me an email if you want me change it to +{% NPC dialogue talking speed.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: THUMB POW",
                    "name": "THUMB POW",
                    "path": "description",
                    "text": "When converting Skill EXP into Class EXP using the 'EXP CONVERTER' star talent, you'll get {% more Class EXP than you usually do.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "METAL EXTERIOR",
                    "name": "METAL EXTERIOR",
                    "path": "desc",
                    "text": "Boosts defence by nothing. Also gives +{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 12",
                    "name": "Bonus 12",
                    "path": "effect",
                    "text": "+{% Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 60",
                    "name": "Bonus 60",
                    "path": "effect",
                    "text": "+{% Class XP multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "15",
                    "name": "15",
                    "path": "description",
                    "text": "All your characters gain +{% more Class EXP from monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "jarSand",
                    "name": "Sandy Pot",
                    "path": "shinyBonus.description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "snowball",
                    "name": "Snowman",
                    "path": "shinyBonus.description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "w4b5",
                    "name": "Biggole Wurm",
                    "path": "shinyBonus.description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "100",
                    "name": "100",
                    "path": "bonus",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "94",
                    "name": "94",
                    "path": "bonus",
                    "text": "+{% Class EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J18",
                    "name": "Kelpfish Card",
                    "path": "effect",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J3",
                    "name": "Eamsy Earl Card",
                    "path": "effect",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J8",
                    "name": "Pufferblob Card",
                    "path": "effect",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y16",
                    "name": "Bubbulyte Card",
                    "path": "effect",
                    "text": "+{% Class EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "12",
                    "name": "12",
                    "path": "bonus",
                    "text": "{% Class Exp (Multi)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Shimmerfin Deep",
                    "name": "Shimmerfin Deep",
                    "path": "bonus",
                    "text": "{% Class Exp (Multi)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ClamworksPromotionRepo",
                    "key": "8",
                    "name": "8",
                    "path": "bonus",
                    "text": "}x Class EXP multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Crystal3",
                    "name": "Crystal Custard",
                    "path": "desc",
                    "text": "{100% Drop Rate and Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet4",
                    "name": "Whale",
                    "path": "desc",
                    "text": "2x Class EXP gain and 2x All Skill EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet5",
                    "name": "Chippy",
                    "path": "desc",
                    "text": "2x Total Damage, and 2x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet6",
                    "name": "Bunny",
                    "path": "desc",
                    "text": "3x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "caveD",
                    "name": "Crystal Glunko",
                    "path": "desc",
                    "text": "1.50x Damage, 1.40x Class EXP, 1.30x Drop Rate, and 1.20x extra Kills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "slimeB",
                    "name": "Glunko The Massive",
                    "path": "desc",
                    "text": "3x Total Damage, 5x Class EXP gain, 1.5x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "snakeG",
                    "name": "Baby Boa",
                    "path": "desc",
                    "text": "+10% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "snakeR",
                    "name": "Santa Snake",
                    "path": "desc",
                    "text": "{25% Class EXP, {25% Drop Rate, 1.01x Class EXP, and 1.01x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w4c1",
                    "name": "Clammie",
                    "path": "desc",
                    "text": "{100% Class EXP and Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w6a4",
                    "name": "Baby Troll",
                    "path": "desc",
                    "text": "{100% Class EXP and 1.50x Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7b4",
                    "name": "Eggroll",
                    "path": "desc",
                    "text": "3x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7e1",
                    "name": "Whallamus",
                    "path": "desc",
                    "text": "10x Class EXP and {10 Legend Talent PTS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Moon of Experience",
                    "name": "Moon of Experience",
                    "path": "description",
                    "text": "+{% Class EXP for all characters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoralKidUpgradeRepo",
                    "key": "2",
                    "name": "2",
                    "path": "description",
                    "text": "God Rank now also gives }x Class EXP to all players! @ Total Bonus:$x Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DancingCoralUpgradeRepo",
                    "key": "3",
                    "name": "3",
                    "path": "bonus",
                    "text": "}x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Goharut",
                    "name": "Goharut",
                    "path": "passiveBonus",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquinoxChallengeRepo",
                    "key": "70",
                    "name": "70",
                    "path": "reward",
                    "text": "1.05x Class EXP multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "IRON_SET",
                    "name": "IRON_SET",
                    "path": "description",
                    "text": "+{% Class EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "78",
                    "name": "78",
                    "path": "bonus",
                    "text": "% CLASS EXP MULTI",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "84",
                    "name": "84",
                    "path": "bonus",
                    "text": "% BONUS CLASS EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ExoticMarketUpgradeRepo",
                    "key": "INTELLEAF",
                    "name": "INTELLEAF",
                    "path": "bonus",
                    "text": "+{% Class EXP @ (Not Farming Related)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingStickerRepo",
                    "key": "Mega Mongo Sticker",
                    "name": "Mega Mongo Sticker",
                    "path": "description",
                    "text": "Multiplies Class EXP gain for all of your players by a staggering }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FountainUpgradeRepo",
                    "key": "0:16",
                    "name": "Class EXP Boost",
                    "path": "description",
                    "text": "Boosts Class EXP gain by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "1.01x Class EXP per Spelunk Discovery.           Total Bonus: {x EXP",
                    "name": "Classy Discoveries",
                    "path": "description",
                    "text": "1.01x Class EXP per Spelunk Discovery.           Total Bonus: {x EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "1.10x Class EXP for all players",
                    "name": "Experienced Gamer",
                    "path": "description",
                    "text": "1.10x Class EXP for all players",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "MSA now gives +1% bonus Class EXP per 10 total Waves",
                    "name": "MSA Class EXP",
                    "path": "description",
                    "text": "MSA now gives +1% bonus Class EXP per 10 total Waves",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "Your lowest Leveled character gets 1.5x Class EXP",
                    "name": "Noobie Gains",
                    "path": "description",
                    "text": "Your lowest Leveled character gets 1.5x Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Skull of Major Experience",
                    "name": "Skull of Major Experience",
                    "path": "description",
                    "text": "+{% Class EXP bonus for all characters, always!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Gloomie Expie",
                    "name": "Gloomie Expie",
                    "path": "description",
                    "text": "+25% Class EXP gain for each Colony of Gloomie Mushrooms defeated! @ Total Bonus: +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Sanctum of EXP",
                    "name": "Sanctum of EXP",
                    "path": "description",
                    "text": "+40% Class EXP for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "30",
                    "name": "Surrage",
                    "path": "bonus",
                    "text": "}x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "62",
                    "name": "Tribunal Helmet",
                    "path": "bonus",
                    "text": "}x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MeritocracyBonusRepo",
                    "key": "27",
                    "name": "27",
                    "path": "description",
                    "text": "Multiplies Class EXP gain by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MinigameUpgradeRepo",
                    "key": "Hoops:2",
                    "name": "Hoops:2",
                    "path": "text",
                    "text": "+{% Class EXP when killing monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRepo",
                    "key": "1",
                    "name": "Justice",
                    "path": "rewards[].description",
                    "text": "+{% Class EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRewardRepo",
                    "key": "1:6",
                    "name": "1:6",
                    "path": "description",
                    "text": "+{% Class EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrionBonusRepo",
                    "key": "0",
                    "name": "0",
                    "path": "bonus",
                    "text": "+{% Class XP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Box of Unwanted Stats",
                    "name": "Box of Unwanted Stats",
                    "path": "bonuses[].bonus",
                    "text": "Base Accuracy",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "125",
                    "name": "Better Button",
                    "path": "bonus",
                    "text": "All button bonuses are +{% bigger, which is ballin' since all button upgrades sans Class EXP are multiplicative!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "130",
                    "name": "Legendary Yellow Fever",
                    "path": "bonus",
                    "text": "Raises the Max LV of certain Yellow Legend Talents by + . Also, }x Class EXP gain!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "131",
                    "name": "Legendary Red Fever",
                    "path": "bonus",
                    "text": "Raises the Max LV of certain Red Legend Talents by + . @ Also, }x Class EXP gain!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "132",
                    "name": "Legendary Brown Fever",
                    "path": "bonus",
                    "text": "Raises the Max LV of certain Brown Legend Talents by + . Also, }x Class EXP gain!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "152",
                    "name": "Legendary Green Fever",
                    "path": "bonus",
                    "text": "Raises the Max LV of certain Green Legend Talents by + . Also, }x Class EXP gain!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RoyalStatueRepo",
                    "key": "3",
                    "name": "3",
                    "path": "description",
                    "text": "}千 CLASS EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ18",
                    "name": "Kelpfish Card",
                    "path": "cardData.effect",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ3",
                    "name": "Eamsy Earl Card",
                    "path": "cardData.effect",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ8",
                    "name": "Pufferblob Card",
                    "path": "cardData.effect",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY16",
                    "name": "Bubbulyte Card",
                    "path": "cardData.effect",
                    "text": "+{% Class EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows15",
                    "name": "Raptor Shardslinger",
                    "path": "misc2",
                    "text": "25% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape17",
                    "name": "Gilded Emperor Wings",
                    "path": "misc1",
                    "text": "25% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape18",
                    "name": "Chains of the Gilded Vaultguard",
                    "path": "misc1",
                    "text": "100% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape21",
                    "name": "Crystal Crescent",
                    "path": "misc1",
                    "text": "200% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentGown3",
                    "name": "Evergreen Robe",
                    "path": "misc1",
                    "text": "100% Bonus Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats104",
                    "name": "Charcoal Hat",
                    "path": "misc1",
                    "text": "2% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats109",
                    "name": "Husky Hat",
                    "path": "misc1",
                    "text": "2% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats114",
                    "name": "True Crown",
                    "path": "misc1",
                    "text": "150% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats123",
                    "name": "Prehistoric Battlehair",
                    "path": "misc2",
                    "text": "30% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats125",
                    "name": "Rudolph Antlers",
                    "path": "misc1",
                    "text": "1% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats132",
                    "name": "Time Traveler Top Hat",
                    "path": "misc1",
                    "text": "30% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats135",
                    "name": "Blonde Hairpiece",
                    "path": "misc1",
                    "text": "1% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats139",
                    "name": "Sun Hat",
                    "path": "misc1",
                    "text": "1% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats24",
                    "name": "Farmer Brimest",
                    "path": "misc1",
                    "text": "5% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats35",
                    "name": "Diamond Horns",
                    "path": "misc1",
                    "text": "8% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats80",
                    "name": "Corgi Topper",
                    "path": "misc1",
                    "text": "2% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats89",
                    "name": "Borzoi Topper",
                    "path": "misc1",
                    "text": "1% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats93",
                    "name": "Reinforced Headband",
                    "path": "misc1",
                    "text": "2% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag17",
                    "name": "Spectacular 4th Year Nametag",
                    "path": "misc1",
                    "text": "144% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag26",
                    "name": "Tome Pro Nametag",
                    "path": "misc1",
                    "text": "15% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag30",
                    "name": "Cropfall Nametag",
                    "path": "misc1",
                    "text": "25% Bonus Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag36",
                    "name": "Wonderful 5th Year Nametag",
                    "path": "misc2",
                    "text": "55% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag41",
                    "name": "All That Glitters Nametag",
                    "path": "misc2",
                    "text": "50% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica17",
                    "name": "Spectacular 4th Year Nametag",
                    "path": "misc1",
                    "text": "144% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica26",
                    "name": "Tome Pro Nametag",
                    "path": "misc1",
                    "text": "15% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica30",
                    "name": "Cropfall Nametag",
                    "path": "misc1",
                    "text": "25% Bonus Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica36",
                    "name": "Wonderful 5th Year Nametag",
                    "path": "misc2",
                    "text": "55% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica41",
                    "name": "All That Glitters Nametag",
                    "path": "misc2",
                    "text": "50% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants32",
                    "name": "Prehistoric Pantaloons",
                    "path": "misc2",
                    "text": "20% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching12",
                    "name": "Talon of the Hawk",
                    "path": "misc2",
                    "text": "30% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings38",
                    "name": "Starstrut Ring",
                    "path": "misc1",
                    "text": "7% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts41",
                    "name": "Prehistoric Parka",
                    "path": "misc2",
                    "text": "25% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes41",
                    "name": "Prehistoric Bracers",
                    "path": "misc2",
                    "text": "15% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues11",
                    "name": "Exp Book Statue",
                    "path": "bonus",
                    "text": "%Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword10",
                    "name": "Sabertoothed Gorehacker",
                    "path": "misc2",
                    "text": "25% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands14",
                    "name": "Beastly Orblauncher",
                    "path": "misc2",
                    "text": "25% Class Exp Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG11",
                    "name": "Golden Nigiri",
                    "path": "goldenFoodData.effect",
                    "text": "Increases Class EXP gain by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA44",
                    "name": "Gud EXP Stamp",
                    "path": "bonus",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Class EXP Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Activelius",
                    "name": "Activelius",
                    "path": "bonuses[]",
                    "text": "+15% Class EXP when",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Big Brain Major",
                    "name": "Big Brain Major",
                    "path": "bonuses[]",
                    "text": "+6% Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Big Brain",
                    "name": "The Big Brain",
                    "path": "bonuses[]",
                    "text": "+3% Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Book Worm",
                    "name": "The Book Worm",
                    "path": "bonuses[]",
                    "text": "+1% Class EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "10",
                    "name": "Exp",
                    "path": "effect",
                    "text": "%@Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "23",
                    "name": "23",
                    "path": "description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Tobiko Temaki",
                    "name": "Tobiko Temaki",
                    "path": "unlockDescription",
                    "text": "}x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "35",
                    "name": "Lucky Charms",
                    "path": "description",
                    "text": "LUK's effect on Class EXP Gain is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "429",
                    "name": "Shiny Medallions",
                    "path": "description",
                    "text": "Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "434",
                    "name": "Slayer Abominator",
                    "path": "description",
                    "text": "For every abomination you kill, all characters get a {x Class EXP bonus... this will get MASSIVE...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "55",
                    "name": "Exp Cultivation",
                    "path": "description",
                    "text": "+{% Class EXP for all characters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "626",
                    "name": "Exp Converter",
                    "path": "description",
                    "text": "{% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "630",
                    "name": "Convert Better, Darnit!",
                    "path": "description",
                    "text": "EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "632",
                    "name": "Just Exp",
                    "path": "description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentEnhancementRepo",
                    "key": "35",
                    "name": "35",
                    "path": "description",
                    "text": "Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "35",
                    "name": "Lucky Charms",
                    "path": "detail.description",
                    "text": "LUK's effect on Class EXP Gain is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "429",
                    "name": "Shiny Medallions",
                    "path": "detail.description",
                    "text": "Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "434",
                    "name": "Slayer Abominator",
                    "path": "detail.description",
                    "text": "For every abomination you kill, all characters get a {x Class EXP bonus... this will get MASSIVE...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "55",
                    "name": "Exp Cultivation",
                    "path": "detail.description",
                    "text": "+{% Class EXP for all characters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "626",
                    "name": "Exp Converter",
                    "path": "detail.description",
                    "text": "{% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "630",
                    "name": "Convert Better, Darnit!",
                    "path": "detail.description",
                    "text": "EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "632",
                    "name": "Just Exp",
                    "path": "detail.description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "talents[].detail.description",
                    "text": "LUK's effect on Class EXP Gain is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 1",
                    "name": "Special Talent 1",
                    "path": "talents[].detail.description",
                    "text": "{% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 2",
                    "name": "Special Talent 2",
                    "path": "talents[].detail.description",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "VOIDWALKER",
                    "name": "VOIDWALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Class EXP for all characters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "talents[].detail.description",
                    "text": "Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Active Learning",
                    "name": "Active Learning",
                    "path": "description",
                    "text": "}x more Class EXP gained from defeating monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Baby on Board",
                    "name": "Baby on Board",
                    "path": "description",
                    "text": "+{% Class EXP Gain for your Lowest LV Player",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Schoolin' the Fish$",
                    "name": "Schoolin' the Fish$",
                    "path": "description",
                    "text": "+{% Class EXP per POW 10 fish caught.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Wicked Smart",
                    "name": "Wicked Smart",
                    "path": "description",
                    "text": "+{% Class EXP Gain.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WeeklyBossActionRepo",
                    "key": "3",
                    "name": "3",
                    "path": "description",
                    "text": "Tired and slightly agitated, you take a tea drinking break, giving +{% Class EXP for all characters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Big Brain Time",
                    "name": "Big Brain Time",
                    "path": "bonus",
                    "text": "+{% Class EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ZenithMarketUpgradeRepo",
                    "key": "CLASSY GOGO",
                    "name": "CLASSY GOGO",
                    "path": "description",
                    "text": "}x Class EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(11, <StatBonusModel>{
            "id": "skill-exp",
            "name": "Skill EXP",
            "group": "Progression",
            "keys": [
                "skillexp"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: THUMB POW",
                    "name": "THUMB POW",
                    "path": "description",
                    "text": "When converting Skill EXP into Class EXP using the 'EXP CONVERTER' star talent, you'll get {% more Class EXP than you usually do.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 18",
                    "name": "Bonus 18",
                    "path": "effect",
                    "text": "+{% Skill EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "crabcake",
                    "name": "Crabcake",
                    "path": "shinyBonus.description",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "thermostat",
                    "name": "Thermister",
                    "path": "shinyBonus.description",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "w4c1",
                    "name": "Clammie",
                    "path": "shinyBonus.description",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "50",
                    "name": "50",
                    "path": "bonus",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "88",
                    "name": "88",
                    "path": "bonus",
                    "text": "+{% Skill EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "95",
                    "name": "95",
                    "path": "bonus",
                    "text": "+{% All Skill EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H4",
                    "name": "Cheese Nub Card",
                    "path": "effect",
                    "text": "+{% Skill EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y17",
                    "name": "Spring Splendor Card",
                    "path": "effect",
                    "text": "+{% All Skill EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z7",
                    "name": "Chaotic Efaunt Card",
                    "path": "effect",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "bonus",
                    "text": "{% Skill EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Medium Resources",
                    "name": "Medium Resources",
                    "path": "bonus",
                    "text": "{% Skill EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet4",
                    "name": "Whale",
                    "path": "desc",
                    "text": "2x Class EXP gain and 2x All Skill EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "bloque",
                    "name": "Bloque",
                    "path": "desc",
                    "text": "+20% All Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Arctis",
                    "name": "Arctis",
                    "path": "majorBonus",
                    "text": "Whenever you level up a skill thats over Lv 50, a Divinity Pearl will drop which gives +40% exp to any skill under Lv 50!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Skilling Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "CHIZOAR_SET",
                    "name": "CHIZOAR_SET",
                    "path": "description",
                    "text": "+{% All Skill EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "27",
                    "name": "27",
                    "path": "bonus",
                    "text": "% SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingLandRankUpgradeRepo",
                    "key": "Farmtastic Boost",
                    "name": "Farmtastic Boost",
                    "path": "description",
                    "text": "Increases Farming Skill EXP gained by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingLandRankUpgradeRepo",
                    "key": "Farmtastic Megaboost",
                    "name": "Farmtastic Megaboost",
                    "path": "description",
                    "text": "Increases Farming Skill EXP gained by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingLandRankUpgradeRepo",
                    "key": "Farmtastic Superboost",
                    "name": "Farmtastic Superboost",
                    "path": "description",
                    "text": "Increases Farming Skill EXP gained by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "MSA now gives +1% bonus Skill Exp per 10 total Waves",
                    "name": "MSA Skill EXP",
                    "path": "description",
                    "text": "MSA now gives +1% bonus Skill Exp per 10 total Waves",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Skilley Skillet",
                    "name": "Skilley Skillet",
                    "path": "bonus",
                    "text": "+{% Skill EXP for all skills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Evertree Trickledown",
                    "name": "Evertree Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Evertree Trunk you've whittled!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Fractalfly Trickledown",
                    "name": "Fractalfly Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Undying Hive Layer you've destroyed!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Motherlode Trickledown",
                    "name": "Motherlode Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Motherlode Layer you've destroyed!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Trench Trickledown",
                    "name": "Trench Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Bottomless Trench Depth you've cast down to!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "The Spirit Matrix",
                    "name": "The Spirit Matrix",
                    "path": "bonus",
                    "text": "Even further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to W6 Skill exp gain!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MeritocracyBonusRepo",
                    "key": "10",
                    "name": "10",
                    "path": "description",
                    "text": "Multiplies Skill EXP gain by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrionBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "bonus",
                    "text": "+{% Skill XP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "0:3",
                    "name": "0:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "0:6",
                    "name": "0:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "10:3",
                    "name": "10:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "10:6",
                    "name": "10:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "11:3",
                    "name": "11:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "11:6",
                    "name": "11:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "12:3",
                    "name": "12:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "12:6",
                    "name": "12:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "13:3",
                    "name": "13:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "13:6",
                    "name": "13:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "14:3",
                    "name": "14:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "14:6",
                    "name": "14:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "15:3",
                    "name": "15:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "15:6",
                    "name": "15:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "16:3",
                    "name": "16:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "16:6",
                    "name": "16:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "17:3",
                    "name": "17:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "17:6",
                    "name": "17:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "1:3",
                    "name": "1:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "1:6",
                    "name": "1:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "2:3",
                    "name": "2:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "2:6",
                    "name": "2:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "3:3",
                    "name": "3:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "3:6",
                    "name": "3:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "4:3",
                    "name": "4:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "4:6",
                    "name": "4:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "5:3",
                    "name": "5:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "5:6",
                    "name": "5:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "6:3",
                    "name": "6:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "6:6",
                    "name": "6:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "7:3",
                    "name": "7:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "7:6",
                    "name": "7:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "8:3",
                    "name": "8:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "8:6",
                    "name": "8:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "9:3",
                    "name": "9:3",
                    "path": "bonus",
                    "text": "+10% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "9:6",
                    "name": "9:6",
                    "path": "bonus",
                    "text": "+25% ALL SKILL EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH4",
                    "name": "Cheese Nub Card",
                    "path": "cardData.effect",
                    "text": "+{% Skill EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY17",
                    "name": "Spring Splendor Card",
                    "path": "cardData.effect",
                    "text": "+{% All Skill EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ7",
                    "name": "Chaotic Efaunt Card",
                    "path": "cardData.effect",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape12",
                    "name": "Blooming Vine",
                    "path": "misc2",
                    "text": "50% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape13",
                    "name": "Eternal Flames of The Divine",
                    "path": "misc1",
                    "text": "40% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats121",
                    "name": "Bloo Creamer",
                    "path": "misc1",
                    "text": "15% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats133",
                    "name": "Native Headdress",
                    "path": "misc1",
                    "text": "1% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats67",
                    "name": "Acorn Topper",
                    "path": "misc1",
                    "text": "15% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag5",
                    "name": "Spring Flowers Nametag",
                    "path": "misc1",
                    "text": "15% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica5",
                    "name": "Spring Flowers Nametag",
                    "path": "misc1",
                    "text": "15% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues18",
                    "name": "EhExPee Statue",
                    "path": "bonus",
                    "text": "%Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG5",
                    "name": "Golden Ham",
                    "path": "goldenFoodData.effect",
                    "text": "Increases Skill EXP earned from all skills by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy13",
                    "name": "Club Maestro",
                    "path": "misc1",
                    "text": "35% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy18",
                    "name": "Master of Nothing",
                    "path": "misc2",
                    "text": "70% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy19",
                    "name": "Nebula Royal",
                    "path": "misc1",
                    "text": "50% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica13",
                    "name": "Club Maestro",
                    "path": "misc1",
                    "text": "35% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica18",
                    "name": "Master of Nothing",
                    "path": "misc2",
                    "text": "70% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica19",
                    "name": "Nebula Royal",
                    "path": "misc1",
                    "text": "50% Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Sir Savvy",
                    "name": "Sir Savvy",
                    "path": "bonuses[]",
                    "text": "+3% Skill EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Sir Savvy Major",
                    "name": "Sir Savvy Major",
                    "path": "bonuses[]",
                    "text": "+6% Skill EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "17",
                    "name": "Ehexpee",
                    "path": "effect",
                    "text": "%@Skill Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "12",
                    "name": "12",
                    "path": "description",
                    "text": "+{% Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "40",
                    "name": "Maestro Transfusion",
                    "path": "description",
                    "text": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "42",
                    "name": "Left Hand of Learning",
                    "path": "description",
                    "text": "+{% Skill EXP Gain for your other characters, if their Skill LV is lower than Maestro's.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentEnhancementRepo",
                    "key": "35",
                    "name": "35",
                    "path": "description",
                    "text": "Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentEnhancementRepo",
                    "key": "536",
                    "name": "536",
                    "path": "description",
                    "text": "Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "35",
                    "name": "Lucky Charms",
                    "path": "enhancement",
                    "text": "Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "40",
                    "name": "Maestro Transfusion",
                    "path": "detail.description",
                    "text": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "42",
                    "name": "Left Hand of Learning",
                    "path": "detail.description",
                    "text": "+{% Skill EXP Gain for your other characters, if their Skill LV is lower than Maestro's.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "536",
                    "name": "Green Tube",
                    "path": "enhancement",
                    "text": "Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BUBONIC CONJUROR",
                    "name": "BUBONIC CONJUROR",
                    "path": "talents[].enhancement",
                    "text": "Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "talents[].detail.description",
                    "text": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Proficiency",
                    "name": "Balance of Proficiency",
                    "path": "bonus",
                    "text": "+{% Skill EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Skilled Dimwit",
                    "name": "Skilled Dimwit",
                    "path": "curse",
                    "text": "-{% Skill EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Unending Energy",
                    "name": "Unending Energy",
                    "path": "bonus",
                    "text": "+{% Class and Skill EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(12, <StatBonusModel>{
            "id": "skill-efficiency",
            "name": "Skill Efficiency",
            "group": "Progression",
            "keys": [
                "seff"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: DABAR SPECIAL",
                    "name": "DABAR SPECIAL",
                    "path": "description",
                    "text": "+{% Total Skill efficiency, but not multiplicative so that it drowns in the sea of bonuses you already have.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "84",
                    "name": "84",
                    "path": "bonus",
                    "text": "+{% All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "93",
                    "name": "93",
                    "path": "bonus",
                    "text": "+{% Skill Efficncy (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H14",
                    "name": "Crystal Capybara Card",
                    "path": "effect",
                    "text": "+{% Skill Efficncy (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z11",
                    "name": "Chaotic Troll Card",
                    "path": "effect",
                    "text": "+{% All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "2",
                    "name": "2",
                    "path": "bonus",
                    "text": "{% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Easy Resources",
                    "name": "Easy Resources",
                    "path": "bonus",
                    "text": "{% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w5b1",
                    "name": "Molti",
                    "path": "desc",
                    "text": "{5% All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Corn",
                    "name": "Corn",
                    "path": "bonusText",
                    "text": "+{% Skill Efficiency",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Riceball",
                    "name": "Riceball",
                    "path": "bonusText",
                    "text": "+{% Skill Efficiency",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Whipped Cocoa",
                    "name": "Whipped Cocoa",
                    "path": "bonusText",
                    "text": "+{% Skill Efficiency",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Nobisect",
                    "name": "Nobisect",
                    "path": "blessingBonus",
                    "text": "+{ All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "48",
                    "name": "48",
                    "path": "bonus",
                    "text": "% SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingPaletteRepo",
                    "key": "Pair Green",
                    "name": "Pair Green",
                    "path": "bonus",
                    "text": "+{% All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Multi Tool",
                    "name": "Multi Tool",
                    "path": "bonus",
                    "text": "+{% Total Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Evertree Trickledown",
                    "name": "Evertree Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Evertree Trunk you've whittled!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Fractalfly Trickledown",
                    "name": "Fractalfly Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Undying Hive Layer you've destroyed!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Motherlode Trickledown",
                    "name": "Motherlode Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Motherlode Layer you've destroyed!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Trench Trickledown",
                    "name": "Trench Trickledown",
                    "path": "description",
                    "text": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Bottomless Trench Depth you've cast down to!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "0:4",
                    "name": "0:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "10:4",
                    "name": "10:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "11:4",
                    "name": "11:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "12:4",
                    "name": "12:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "13:4",
                    "name": "13:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "14:4",
                    "name": "14:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "15:4",
                    "name": "15:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "16:4",
                    "name": "16:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "17:4",
                    "name": "17:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "1:4",
                    "name": "1:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "2:4",
                    "name": "2:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "3:4",
                    "name": "3:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "4:4",
                    "name": "4:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "5:4",
                    "name": "5:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "6:4",
                    "name": "6:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "7:4",
                    "name": "7:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "8:4",
                    "name": "8:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "9:4",
                    "name": "9:4",
                    "path": "bonus",
                    "text": "+5% ALL SKILL EFFICIENCY",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH14",
                    "name": "Crystal Capybara Card",
                    "path": "cardData.effect",
                    "text": "+{% Skill Efficncy (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ11",
                    "name": "Chaotic Troll Card",
                    "path": "cardData.effect",
                    "text": "+{% All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape4",
                    "name": "Gilded Efaunt Dislodged Tusks",
                    "path": "misc1",
                    "text": "10% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats31",
                    "name": "Smitty's Bubble Blowing Hat",
                    "path": "misc1",
                    "text": "3% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats37",
                    "name": "Hotdog Hero",
                    "path": "misc1",
                    "text": "5% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats48",
                    "name": "Dairy Dunk",
                    "path": "misc1",
                    "text": "5% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats76",
                    "name": "Funny Hat",
                    "path": "misc1",
                    "text": "6% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats91",
                    "name": "Wig Bandana",
                    "path": "misc1",
                    "text": "5% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant35",
                    "name": "Bramble of the Emperor",
                    "path": "misc2",
                    "text": "25% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings20",
                    "name": "Rex Ring",
                    "path": "misc1",
                    "text": "5% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings26",
                    "name": "Serrated Rex Ring",
                    "path": "misc1",
                    "text": "8% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings29",
                    "name": "Dawn Stopwatch",
                    "path": "misc2",
                    "text": "1% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings35",
                    "name": "Zero Point Stopwatch",
                    "path": "misc2",
                    "text": "5% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolEmp",
                    "name": "Gilded Obol of the Emperor",
                    "path": "misc2",
                    "text": "10% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolSlush",
                    "name": "Slushy Obol of Much Dilapidation",
                    "path": "misc1",
                    "text": "3% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB46",
                    "name": "Multitool Stamp",
                    "path": "bonus",
                    "text": "+{ All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy16",
                    "name": "Idle Skiller",
                    "path": "misc1",
                    "text": "15% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica16",
                    "name": "Idle Skiller",
                    "path": "misc1",
                    "text": "15% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{ All Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "14",
                    "name": "14",
                    "path": "description",
                    "text": "<x Skill Effncy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "142",
                    "name": "Skill Strengthen",
                    "path": "description",
                    "text": "STR has a {% larger impact on Skill Efficiency. Also, +} STR.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "367",
                    "name": "Skill Ambidexterity",
                    "path": "description",
                    "text": "AGI has a {% larger impact on Skill Efficiency. Also, +} AGI.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "40",
                    "name": "Maestro Transfusion",
                    "path": "description",
                    "text": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "43",
                    "name": "Right Hand of Action",
                    "path": "description",
                    "text": "+{% Skill Efficiency for your other characters, if their Skill LV is lower than Maestro's.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "532",
                    "name": "Skill Wiz",
                    "path": "description",
                    "text": "WIS has a {% larger impact on Skill Efficiency. Also, +} WIS.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "617",
                    "name": "Studious Quester",
                    "path": "description",
                    "text": "Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "625",
                    "name": "Toilet Paper Postage",
                    "path": "description",
                    "text": "Stamps giving Skill Efficiency will give {x higher bonuses.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "142",
                    "name": "Skill Strengthen",
                    "path": "detail.description",
                    "text": "STR has a {% larger impact on Skill Efficiency. Also, +} STR.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "367",
                    "name": "Skill Ambidexterity",
                    "path": "detail.description",
                    "text": "AGI has a {% larger impact on Skill Efficiency. Also, +} AGI.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "40",
                    "name": "Maestro Transfusion",
                    "path": "detail.description",
                    "text": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "43",
                    "name": "Right Hand of Action",
                    "path": "detail.description",
                    "text": "+{% Skill Efficiency for your other characters, if their Skill LV is lower than Maestro's.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "532",
                    "name": "Skill Wiz",
                    "path": "detail.description",
                    "text": "WIS has a {% larger impact on Skill Efficiency. Also, +} WIS.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "617",
                    "name": "Studious Quester",
                    "path": "detail.description",
                    "text": "Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "625",
                    "name": "Toilet Paper Postage",
                    "path": "detail.description",
                    "text": "Stamps giving Skill Efficiency will give {x higher bonuses.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEAST MASTER",
                    "name": "BEAST MASTER",
                    "path": "talents[].detail.description",
                    "text": "AGI has a {% larger impact on Skill Efficiency. Also, +} AGI.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BLOOD BERSERKER",
                    "name": "BLOOD BERSERKER",
                    "path": "talents[].detail.description",
                    "text": "STR has a {% larger impact on Skill Efficiency. Also, +} STR.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BUBONIC CONJUROR",
                    "name": "BUBONIC CONJUROR",
                    "path": "talents[].detail.description",
                    "text": "WIS has a {% larger impact on Skill Efficiency. Also, +} WIS.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DIVINE KNIGHT",
                    "name": "DIVINE KNIGHT",
                    "path": "talents[].detail.description",
                    "text": "STR has a {% larger impact on Skill Efficiency. Also, +} STR.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ELEMENTAL SORCERER",
                    "name": "ELEMENTAL SORCERER",
                    "path": "talents[].detail.description",
                    "text": "WIS has a {% larger impact on Skill Efficiency. Also, +} WIS.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "talents[].detail.description",
                    "text": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SIEGE BREAKER",
                    "name": "SIEGE BREAKER",
                    "path": "talents[].detail.description",
                    "text": "AGI has a {% larger impact on Skill Efficiency. Also, +} AGI.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 1",
                    "name": "Special Talent 1",
                    "path": "talents[].detail.description",
                    "text": "Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 3",
                    "name": "Special Talent 3",
                    "path": "talents[].detail.description",
                    "text": "Stamps giving Skill Efficiency will give {x higher bonuses.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TomeBonusRepo",
                    "key": "1",
                    "name": "1",
                    "path": "bonus",
                    "text": "+{% Skill Eff",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Proficiency",
                    "name": "Balance of Proficiency",
                    "path": "curse",
                    "text": "-{% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Skilled Dimwit",
                    "name": "Skilled Dimwit",
                    "path": "bonus",
                    "text": "+{% Skill Efficiency",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(13, <StatBonusModel>{
            "id": "afk-gains",
            "name": "AFK Gains",
            "group": "Progression",
            "keys": [
                "fightafk",
                "afkgains"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: TREE SLEEPER",
                    "name": "TREE SLEEPER",
                    "path": "description",
                    "text": "+{% Choppin' AFK Gains Rate. Ain't nothin' like sittin' down at the ol' tree and havin' a snooze n' a sleep!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: DREAM OF IRONFISH",
                    "name": "DREAM OF IRONFISH",
                    "path": "description",
                    "text": "+{% Mining and Fishing AFK GAINS rate. Wow, how bias can you get... giving the warrior's bubble TWO afk gain bonuses.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: GAMER AT HEART",
                    "name": "GAMER AT HEART",
                    "path": "description",
                    "text": "When claiming AFK Gains, +{% chance to gain an equal amount of time for Gaming progress!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: AFK EXPEXP",
                    "name": "AFK EXPEXP",
                    "path": "description",
                    "text": "+{% chance for Double EXP when claiming AFK gains. You'll know this happens because it literally tells you it happened!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: FLY IN MIND",
                    "name": "FLY IN MIND",
                    "path": "description",
                    "text": "+{% Catching AFK Gains Rate. Now you too can dream about bugs in your sleep, just like I do all the time!!!!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SAILOR AT HEART",
                    "name": "SAILOR AT HEART",
                    "path": "description",
                    "text": "When claiming AFK Gains, +{% chance to gain an equal amount of time for Sailing progress!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: OCTOSODA",
                    "name": "OCTOSODA",
                    "path": "description",
                    "text": "+{% AFK Gains rate for Spelunking",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "DREAM CATCHER",
                    "name": "DREAM CATCHER",
                    "path": "desc",
                    "text": "Boosts all Skill AFK gain rates by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 6",
                    "name": "Bonus 6",
                    "path": "effect",
                    "text": "+{% AFK Gains Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "6",
                    "name": "6",
                    "path": "description",
                    "text": "+{% AFK gain for both fighting and skills for all characters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "AFKeylogging",
                    "name": "AFKeylogging",
                    "path": "desc",
                    "text": "Boosts Skill AFK Gains Rate by +2%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Sleeping on the Job",
                    "name": "Sleeping on the Job",
                    "path": "desc",
                    "text": "Boosts fighting AFK Gains Rate by +5%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "33",
                    "name": "33",
                    "path": "bonus",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "36",
                    "name": "36",
                    "path": "bonus",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "39",
                    "name": "39",
                    "path": "bonus",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "41",
                    "name": "41",
                    "path": "bonus",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "43",
                    "name": "43",
                    "path": "bonus",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "46",
                    "name": "46",
                    "path": "bonus",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "99",
                    "name": "99",
                    "path": "bonus",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A15",
                    "name": "Boop Card",
                    "path": "effect",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D11",
                    "name": "Bloach Card",
                    "path": "effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D2",
                    "name": "Platinum Ore Card",
                    "path": "effect",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D7",
                    "name": "Tropilogs Card",
                    "path": "effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D8",
                    "name": "Tundra Logs Card",
                    "path": "effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D9",
                    "name": "Fruitfly Card",
                    "path": "effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F23",
                    "name": "Kraken Card",
                    "path": "effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F24",
                    "name": "Maple Logs Card",
                    "path": "effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F27",
                    "name": "Dust Mote Card",
                    "path": "effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F29",
                    "name": "Dreadlo Ore Card",
                    "path": "effect",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F32",
                    "name": "Jumbo Shrimp Card",
                    "path": "effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F35",
                    "name": "Effervescent Logs Card",
                    "path": "effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F40",
                    "name": "Seaweed Logs Card",
                    "path": "effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F43",
                    "name": "Buried Church Card",
                    "path": "effect",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F44",
                    "name": "Prehistrium Ore Card",
                    "path": "effect",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F49",
                    "name": "Plunder Cranny Card",
                    "path": "effect",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F7",
                    "name": "Bunny Card",
                    "path": "effect",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F9",
                    "name": "Flycicle Card",
                    "path": "effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "I14",
                    "name": "Samurai Guardian Card",
                    "path": "effect",
                    "text": "+{% All AFK Gains(Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "I8",
                    "name": "Mama Troll Card",
                    "path": "effect",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J23",
                    "name": "Pirate Deckhand Card",
                    "path": "effect",
                    "text": "+{% Research AFK gain (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J4",
                    "name": "Shellslug Card",
                    "path": "effect",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y11",
                    "name": "Coastiolyte Card",
                    "path": "effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y21",
                    "name": "Big Ol Giftmas Box Card",
                    "path": "effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z2",
                    "name": "Amarok Card",
                    "path": "effect",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z25",
                    "name": "Demented Spiritlord Card",
                    "path": "effect",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z4",
                    "name": "Chaotic Amarok Card",
                    "path": "effect",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "10",
                    "name": "10",
                    "path": "bonus",
                    "text": "{% Fight AFK Gain Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "7",
                    "name": "7",
                    "path": "bonus",
                    "text": "{% Skill AFK Gain Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Hard Resources",
                    "name": "Hard Resources",
                    "path": "bonus",
                    "text": "{% Skill AFK Gain Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Smolderin' Plateau",
                    "name": "Smolderin' Plateau",
                    "path": "bonus",
                    "text": "{% Fight AFK Gain Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet12",
                    "name": "Axolotl",
                    "path": "desc",
                    "text": "{50% AFK Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "beanG",
                    "name": "Bored Bean",
                    "path": "desc",
                    "text": "{5% AFK Gains Rate for Fighting and Skills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "rift5",
                    "name": "Rift Stalker",
                    "path": "desc",
                    "text": "{10 Research PTS, {20% Research AFK Gains, 2x Research EXP Gain, and {1 Magnifier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7d1",
                    "name": "RIP Tide",
                    "path": "desc",
                    "text": "{30% AFK gains for World 7 skills, and {1 Worldclass Showcase Slot in Gallery",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Moon of Sleep",
                    "name": "Moon of Sleep",
                    "path": "description",
                    "text": "+{% AFK Gains for all characters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ConstructionShrineRepo",
                    "key": "Primordial Shrine",
                    "name": "Primordial Shrine",
                    "path": "desc",
                    "text": "Boosts AFK Gain Rate on this map by +{%. @ AFK Time to next Lv: @ }",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "13",
                    "name": "Sleepy Drops+",
                    "path": "description",
                    "text": "Boost AFK Gains rate here by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "8",
                    "name": "Sleepy Drops",
                    "path": "description",
                    "text": "Boost AFK Gains rate here by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Goharut",
                    "name": "Goharut",
                    "path": "majorBonus",
                    "text": "When claiming non-candy AFK gains, also progress one of the following by the AFK time! (Refinery, 3D Printer, Cooking, Mob Breeding, Sailing, or Gaming)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Omniphau",
                    "name": "Omniphau",
                    "path": "passiveBonus",
                    "text": "+{% AFK Gains for ALL characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Snehebatu",
                    "name": "Snehebatu",
                    "path": "majorBonus",
                    "text": "+30% AFK Gains for all activities!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain19",
                    "name": "Time Candy Chain",
                    "path": "bonuses[].bonus",
                    "text": "% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "AFK Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "VOID_SET",
                    "name": "VOID_SET",
                    "path": "description",
                    "text": "+{% AFK Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "20",
                    "name": "20",
                    "path": "bonus",
                    "text": "% FIGHT AFK GAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "24",
                    "name": "24",
                    "path": "bonus",
                    "text": "% SKILL AFK GAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "59",
                    "name": "59",
                    "path": "bonus",
                    "text": "% ALL AFK GAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "64",
                    "name": "64",
                    "path": "bonus",
                    "text": "% FISH AFK GAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "92",
                    "name": "92",
                    "path": "bonus",
                    "text": "% AFK GAINS MULTI",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "97",
                    "name": "97",
                    "path": "bonus",
                    "text": "% CATCH AFK GAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EventShopUpgradeRepo",
                    "key": "Sleepy Joe Armstrong",
                    "name": "Sleepy Joe Armstrong",
                    "path": "description",
                    "text": "+20% AFK Gains for all things IdleOn related",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GambitBonusRepo",
                    "key": "15",
                    "name": "15",
                    "path": "description",
                    "text": "+{% Research AFK Gains rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "BEAST MASTER",
                    "name": "BEAST MASTER",
                    "path": "familyBonus",
                    "text": "+{% ALL SKILL AFK GAINS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "VOIDWALKER",
                    "name": "VOIDWALKER",
                    "path": "familyBonus",
                    "text": "+{% FIGHTING AFK GAINS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "+15% chance for Double Exp whenever claiming AFK gains",
                    "name": "Double Exp",
                    "path": "description",
                    "text": "+15% chance for Double Exp whenever claiming AFK gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "REM Fighting",
                    "name": "REM Fighting",
                    "path": "bonus",
                    "text": "+{% Fight AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Sleepy Skiller",
                    "name": "Sleepy Skiller",
                    "path": "bonus",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Rock Smart",
                    "name": "Rock Smart",
                    "path": "description",
                    "text": "After much thought, this schematic has decided to give +20% Monument AFK gain, and +2 Starting Attempts for the Wisdom Story per POW 10 Wisdom Monument Hours.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JarCollectibleRepo",
                    "key": "19",
                    "name": "MINCERAFT GEM",
                    "path": "description",
                    "text": "+{% Monument AFK Gain rate.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Conductive Processor",
                    "name": "Conductive Processor",
                    "path": "bonus",
                    "text": "+{% Skilling AFK Gain Rate *Can Only Equip 1 per player*",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Conductive Software",
                    "name": "Conductive Software",
                    "path": "bonus",
                    "text": "+{% Fighting AFK Gain Rate *Can Only Equip 1 per player*",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LegendTalentRepo",
                    "key": "Shrine World Order Bill",
                    "name": "Shrine World Order Bill",
                    "path": "description",
                    "text": "Introduces a bill to congress that will make Shrines gain EXP from AFK gains no matter what world you're in!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MeritocracyBonusRepo",
                    "key": "19",
                    "name": "19",
                    "path": "description",
                    "text": "When you claim 48hrs or less of AFK gains on a Masterclass, you get }x more AFK items",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadOpponentRepo",
                    "key": "1",
                    "name": "Gemhead",
                    "path": "bonus",
                    "text": "+{% AFK gains for Research! This affects offline Research, you get 100% gains if you're online! Current Research AFK rate: $%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadOpponentRepo",
                    "key": "10",
                    "name": "Clownhead",
                    "path": "bonus",
                    "text": "+{% extra AFK gains for research",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRepo",
                    "key": "0",
                    "name": "Bravery",
                    "path": "rewards[].description",
                    "text": "+{% All Monument AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRepo",
                    "key": "1",
                    "name": "Justice",
                    "path": "rewards[].description",
                    "text": "+{% All Monument AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRepo",
                    "key": "2",
                    "name": "Wisdom",
                    "path": "rewards[].description",
                    "text": "+{% All Monument AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRewardRepo",
                    "key": "0:8",
                    "name": "0:8",
                    "path": "description",
                    "text": "+{% All Monument AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRewardRepo",
                    "key": "1:8",
                    "name": "1:8",
                    "path": "description",
                    "text": "+{% All Monument AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRewardRepo",
                    "key": "2:8",
                    "name": "2:8",
                    "path": "description",
                    "text": "+{% All Monument AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PoppyBonusRepo",
                    "key": "5",
                    "name": "5",
                    "path": "bonus",
                    "text": "+{% AFK Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Bug Hunting Supplies",
                    "name": "Bug Hunting Supplies",
                    "path": "bonuses[].bonus",
                    "text": "% Catchin AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Civil War Memory Box",
                    "name": "Civil War Memory Box",
                    "path": "bonuses[].bonus",
                    "text": "% Fight AFK Gains",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Dwarven Supplies",
                    "name": "Dwarven Supplies",
                    "path": "bonuses[].bonus",
                    "text": "% Mining AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Sealed Fishheads",
                    "name": "Sealed Fishheads",
                    "path": "bonuses[].bonus",
                    "text": "% Fishin AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Taped Up Timber",
                    "name": "Taped Up Timber",
                    "path": "bonuses[].bonus",
                    "text": "% Choppin AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "111",
                    "name": "Research AFK Gains",
                    "path": "bonus",
                    "text": "+{% Research AFK Gains. This affects OFFLINE gains for Research, Minehead, Insight... everything Research related!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "71",
                    "name": "Powered Down Research",
                    "path": "bonus",
                    "text": "Further increases your Research AFK Gains rate by +{%, in your unending quest for 100%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Ender Pearl",
                    "name": "Ender Pearl",
                    "path": "bonus",
                    "text": "+1% Research AFK gains rate!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA15",
                    "name": "Boop Card",
                    "path": "cardData.effect",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD11",
                    "name": "Bloach Card",
                    "path": "cardData.effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD2",
                    "name": "Platinum Ore Card",
                    "path": "cardData.effect",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD7",
                    "name": "Tropilogs Card",
                    "path": "cardData.effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD8",
                    "name": "Tundra Logs Card",
                    "path": "cardData.effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD9",
                    "name": "Fruitfly Card",
                    "path": "cardData.effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF23",
                    "name": "Kraken Card",
                    "path": "cardData.effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF24",
                    "name": "Maple Logs Card",
                    "path": "cardData.effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF27",
                    "name": "Dust Mote Card",
                    "path": "cardData.effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF29",
                    "name": "Dreadlo Ore Card",
                    "path": "cardData.effect",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF32",
                    "name": "Jumbo Shrimp Card",
                    "path": "cardData.effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF35",
                    "name": "Effervescent Logs Card",
                    "path": "cardData.effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF40",
                    "name": "Seaweed Logs Card",
                    "path": "cardData.effect",
                    "text": "+{% Choppin Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF43",
                    "name": "Buried Church Card",
                    "path": "cardData.effect",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF44",
                    "name": "Prehistrium Ore Card",
                    "path": "cardData.effect",
                    "text": "+{% Mining Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF49",
                    "name": "Plunder Cranny Card",
                    "path": "cardData.effect",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF7",
                    "name": "Bunny Card",
                    "path": "cardData.effect",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF9",
                    "name": "Flycicle Card",
                    "path": "cardData.effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsI14",
                    "name": "Samurai Guardian Card",
                    "path": "cardData.effect",
                    "text": "+{% All AFK Gains(Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsI8",
                    "name": "Mama Troll Card",
                    "path": "cardData.effect",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ23",
                    "name": "Pirate Deckhand Card",
                    "path": "cardData.effect",
                    "text": "+{% Research AFK gain (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ4",
                    "name": "Shellslug Card",
                    "path": "cardData.effect",
                    "text": "+{% Spelunking AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY11",
                    "name": "Coastiolyte Card",
                    "path": "cardData.effect",
                    "text": "+{% Fishing Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY21",
                    "name": "Big Ol Giftmas Box Card",
                    "path": "cardData.effect",
                    "text": "+{% Catching Away Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ2",
                    "name": "Amarok Card",
                    "path": "cardData.effect",
                    "text": "+{% Skill AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ25",
                    "name": "Demented Spiritlord Card",
                    "path": "cardData.effect",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ4",
                    "name": "Chaotic Amarok Card",
                    "path": "cardData.effect",
                    "text": "+{% Fighting AFK gain rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape0",
                    "name": "Angel Wings",
                    "path": "misc1",
                    "text": "11% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape10",
                    "name": "Giant Starflower",
                    "path": "misc1",
                    "text": "13% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape11",
                    "name": "Riftwalker Wings",
                    "path": "misc2",
                    "text": "4% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape13",
                    "name": "Eternal Flames of The Divine",
                    "path": "misc2",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape16",
                    "name": "Timeless Watch",
                    "path": "misc1",
                    "text": "40% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape20",
                    "name": "Beeg Egg",
                    "path": "misc2",
                    "text": "10% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape8",
                    "name": "Giant Rose",
                    "path": "misc1",
                    "text": "7% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentGown2",
                    "name": "Abyssal Robe",
                    "path": "misc1",
                    "text": "60% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentGown4",
                    "name": "Silkshard Robe",
                    "path": "misc2",
                    "text": "25% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats123",
                    "name": "Prehistoric Battlehair",
                    "path": "misc1",
                    "text": "25% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats49",
                    "name": "The Classic",
                    "path": "misc1",
                    "text": "2% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats69",
                    "name": "Giftmas Snoozy Cap",
                    "path": "misc1",
                    "text": "10% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats92",
                    "name": "Funky Hat",
                    "path": "misc1",
                    "text": "1% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats99",
                    "name": "Spirited Mane",
                    "path": "misc1",
                    "text": "1% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain19",
                    "name": "Time Candy Chain",
                    "path": "misc1",
                    "text": "+[2, 3, 5] % All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag10",
                    "name": "3rd Anniversary IdleOn Nametag",
                    "path": "misc1",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag11",
                    "name": "Nightshade Nametag",
                    "path": "misc1",
                    "text": "4% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag14",
                    "name": "Snowflake Nametag",
                    "path": "misc1",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag15",
                    "name": "Frostyman Nametag",
                    "path": "misc1",
                    "text": "25% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag17",
                    "name": "Spectacular 4th Year Nametag",
                    "path": "misc2",
                    "text": "44% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag18",
                    "name": "4th Anniversary IdleOn Nametag",
                    "path": "misc1",
                    "text": "14% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag19",
                    "name": "Aethermoon Nametag",
                    "path": "misc1",
                    "text": "80% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag23",
                    "name": "Tome Journeyman Nametag",
                    "path": "misc1",
                    "text": "7% Fight Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag28",
                    "name": "Tome Legend Nametag",
                    "path": "misc2",
                    "text": "20% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag29",
                    "name": "Reliquarium Nametag",
                    "path": "misc2",
                    "text": "20% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag37",
                    "name": "Grand Egg Nametag",
                    "path": "misc1",
                    "text": "25% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag7",
                    "name": "Island Adventurer Nametag",
                    "path": "misc1",
                    "text": "10% Fight Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag9",
                    "name": "Falloween Nametag",
                    "path": "misc2",
                    "text": "3% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica10",
                    "name": "3rd Anniversary IdleOn Nametag",
                    "path": "misc1",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica11",
                    "name": "Nightshade Nametag",
                    "path": "misc1",
                    "text": "4% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica14",
                    "name": "Snowflake Nametag",
                    "path": "misc1",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica15",
                    "name": "Frostyman Nametag",
                    "path": "misc1",
                    "text": "25% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica17",
                    "name": "Spectacular 4th Year Nametag",
                    "path": "misc2",
                    "text": "44% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica18",
                    "name": "4th Anniversary IdleOn Nametag",
                    "path": "misc1",
                    "text": "14% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica19",
                    "name": "Aethermoon Nametag",
                    "path": "misc1",
                    "text": "80% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica23",
                    "name": "Tome Journeyman Nametag",
                    "path": "misc1",
                    "text": "7% Fight Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica28",
                    "name": "Tome Legend Nametag",
                    "path": "misc2",
                    "text": "20% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica29",
                    "name": "Reliquarium Nametag",
                    "path": "misc2",
                    "text": "20% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica37",
                    "name": "Grand Egg Nametag",
                    "path": "misc1",
                    "text": "25% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica7",
                    "name": "Island Adventurer Nametag",
                    "path": "misc1",
                    "text": "10% Fight Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica9",
                    "name": "Falloween Nametag",
                    "path": "misc2",
                    "text": "3% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants32",
                    "name": "Prehistoric Pantaloons",
                    "path": "misc1",
                    "text": "15% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant23",
                    "name": "Persephones Bouquet",
                    "path": "misc1",
                    "text": "15% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant27",
                    "name": "Skullfish Pendant",
                    "path": "misc1",
                    "text": "5% Fish Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant30",
                    "name": "The Divine Scarf",
                    "path": "misc1",
                    "text": "25% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant35",
                    "name": "Bramble of the Emperor",
                    "path": "misc1",
                    "text": "50% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant36",
                    "name": "Butterfly Pendant",
                    "path": "misc1",
                    "text": "5% Catch Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant6",
                    "name": "Blubbery Icecream",
                    "path": "misc1",
                    "text": "8% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings13",
                    "name": "Silver Stopwatch",
                    "path": "misc1",
                    "text": "2% Fight Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings28",
                    "name": "Midnight Stopwatch",
                    "path": "misc1",
                    "text": "2% Fight Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings29",
                    "name": "Dawn Stopwatch",
                    "path": "misc1",
                    "text": "2% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings35",
                    "name": "Zero Point Stopwatch",
                    "path": "misc1",
                    "text": "4% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts41",
                    "name": "Prehistoric Parka",
                    "path": "misc1",
                    "text": "20% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes41",
                    "name": "Prehistoric Bracers",
                    "path": "misc1",
                    "text": "10% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG12",
                    "name": "Golden Dumpling",
                    "path": "goldenFoodData.effect",
                    "text": "Increases all AFK Gains rate by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG8",
                    "name": "Golden Cheese",
                    "path": "goldenFoodData.effect",
                    "text": "Claiming AFK gains levels up shrines [% faster.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolKruk",
                    "name": "Molten Obol of Dead Divine",
                    "path": "misc1",
                    "text": "5% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrapBoxSet10",
                    "name": "Containment of the Zrgyios",
                    "path": "misc1",
                    "text": "4% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrapBoxSet11",
                    "name": "Prehistoric Traps",
                    "path": "misc1",
                    "text": "6% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy18",
                    "name": "Master of Nothing",
                    "path": "misc1",
                    "text": "10% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy21",
                    "name": "Baller",
                    "path": "misc2",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy23",
                    "name": "Heroic Spirit",
                    "path": "misc1",
                    "text": "10% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy24",
                    "name": "Nine Dart Finish",
                    "path": "misc2",
                    "text": "9% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy6",
                    "name": "Blunder Hero",
                    "path": "misc1",
                    "text": "3% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica18",
                    "name": "Master of Nothing",
                    "path": "misc1",
                    "text": "10% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica21",
                    "name": "Baller",
                    "path": "misc2",
                    "text": "3% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica23",
                    "name": "Heroic Spirit",
                    "path": "misc1",
                    "text": "10% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica24",
                    "name": "Nine Dart Finish",
                    "path": "misc2",
                    "text": "9% Afk Gains Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica6",
                    "name": "Blunder Hero",
                    "path": "misc1",
                    "text": "3% Skill Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "WorshipSkull11",
                    "name": "Crystal Skull of Esquire Vnoze",
                    "path": "misc1",
                    "text": "4% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "WorshipSkull12",
                    "name": "Prehistoric Skull",
                    "path": "misc1",
                    "text": "6% All Afk Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Comatose Major",
                    "name": "Comatose Major",
                    "path": "bonuses[]",
                    "text": "+4% Skill AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Gum Drop",
                    "name": "Gum Drop",
                    "path": "bonuses[]",
                    "text": "8+ Hour AFK gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Gum Drop Major",
                    "name": "Gum Drop Major",
                    "path": "bonuses[]",
                    "text": "40+ Hour AFK gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Mr No Sleep",
                    "name": "Mr No Sleep",
                    "path": "bonuses[]",
                    "text": "-6% AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "S. Snoozer Major",
                    "name": "S. Snoozer Major",
                    "path": "bonuses[]",
                    "text": "+4% Fight AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Silly Snoozer",
                    "name": "Silly Snoozer",
                    "path": "bonuses[]",
                    "text": "+2% Fight AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Big Comatose",
                    "name": "The Big Comatose",
                    "path": "bonuses[]",
                    "text": "+2% Skill AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Forsaken",
                    "name": "The Forsaken",
                    "path": "bonuses[]",
                    "text": "+6% Fight AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The OG Skiller",
                    "name": "The OG Skiller",
                    "path": "bonuses[]",
                    "text": "+1% Skill AFK gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Overachiever",
                    "name": "The Overachiever",
                    "path": "bonuses[]",
                    "text": "-7% Fight AFK Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "11",
                    "name": "11",
                    "path": "description",
                    "text": "+{% AFK Gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Tako Sashimi",
                    "name": "Tako Sashimi",
                    "path": "unlockDescription",
                    "text": "+{% Research AFK gains",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Tuna Maki",
                    "name": "Tuna Maki",
                    "path": "unlockDescription",
                    "text": "+{% Research AFK gains... if you're at 100%, I have good news and bad news...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "118",
                    "name": "Catching Some Zzz's",
                    "path": "description",
                    "text": "+{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "147",
                    "name": "Waiting To Cool",
                    "path": "description",
                    "text": "+{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "175",
                    "name": "Undying Passion",
                    "path": "description",
                    "text": "+{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "268",
                    "name": "Idle Shooting",
                    "path": "description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "448",
                    "name": "Idle Casting",
                    "path": "description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "449",
                    "name": "Active Afk'Er",
                    "path": "description",
                    "text": "AFK Gains Rate for all Specialized Skills is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "621",
                    "name": "Tick Tock",
                    "path": "description",
                    "text": "+{% AFK Gains Rate for both Fighting and Skills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "624",
                    "name": "Attacks On Simmer",
                    "path": "description",
                    "text": "Attack moves boost your AFK gains +{% more than they normally do",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "650",
                    "name": "Rando Event Looty",
                    "path": "description",
                    "text": "+{% AFK Gains Rate per Random Event Rare Item found",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "651",
                    "name": "Spice Spillage",
                    "path": "description",
                    "text": "+{% chance to claim all Mob spices when claiming 1hr+ AFK gains.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "79",
                    "name": "Sleepin' On The Job",
                    "path": "description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "88",
                    "name": "Idle Brawling",
                    "path": "description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "89",
                    "name": "Idle Skilling",
                    "path": "description",
                    "text": "AFK Gains Rate for all Specialized Skills is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentEnhancementRepo",
                    "key": "79",
                    "name": "79",
                    "path": "description",
                    "text": "Sleepin on the Job also counts for Skilling AFK Gains rate, as opposed to just Fighting AFK Gains.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "118",
                    "name": "Catching Some Zzz's",
                    "path": "detail.description",
                    "text": "+{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "147",
                    "name": "Waiting To Cool",
                    "path": "detail.description",
                    "text": "+{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "175",
                    "name": "Undying Passion",
                    "path": "detail.description",
                    "text": "+{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "268",
                    "name": "Idle Shooting",
                    "path": "detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "448",
                    "name": "Idle Casting",
                    "path": "detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "449",
                    "name": "Active Afk'Er",
                    "path": "detail.description",
                    "text": "AFK Gains Rate for all Specialized Skills is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "621",
                    "name": "Tick Tock",
                    "path": "detail.description",
                    "text": "+{% AFK Gains Rate for both Fighting and Skills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "624",
                    "name": "Attacks On Simmer",
                    "path": "detail.description",
                    "text": "Attack moves boost your AFK gains +{% more than they normally do",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "650",
                    "name": "Rando Event Looty",
                    "path": "detail.description",
                    "text": "+{% AFK Gains Rate per Random Event Rare Item found",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "651",
                    "name": "Spice Spillage",
                    "path": "detail.description",
                    "text": "+{% chance to claim all Mob spices when claiming 1hr+ AFK gains.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "79",
                    "name": "Sleepin' On The Job",
                    "path": "detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "88",
                    "name": "Idle Brawling",
                    "path": "detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "89",
                    "name": "Idle Skilling",
                    "path": "detail.description",
                    "text": "AFK Gains Rate for all Specialized Skills is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BARBARIAN",
                    "name": "BARBARIAN",
                    "path": "talents[].detail.description",
                    "text": "+{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEGINNER",
                    "name": "BEGINNER",
                    "path": "talents[].detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BLOOD BERSERKER",
                    "name": "BLOOD BERSERKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "CALM BASICS",
                    "name": "CALM BASICS",
                    "path": "talents[].detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DIVINE KNIGHT",
                    "name": "DIVINE KNIGHT",
                    "path": "talents[].detail.description",
                    "text": "+{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "RAGE BASICS",
                    "name": "RAGE BASICS",
                    "path": "talents[].detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SAVVY BASICS",
                    "name": "SAVVY BASICS",
                    "path": "talents[].detail.description",
                    "text": "AFK Gains Rate for Fighting is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 1",
                    "name": "Special Talent 1",
                    "path": "talents[].detail.description",
                    "text": "+{% AFK Gains Rate for both Fighting and Skills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 3",
                    "name": "Special Talent 3",
                    "path": "talents[].detail.description",
                    "text": "+{% AFK Gains Rate per Random Event Rare Item found",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TaskShopUpgradeRepo",
                    "key": "1:2",
                    "name": "1:2",
                    "path": "description1",
                    "text": "+2% AFK Gains for your first {",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Sleepy Time",
                    "name": "Sleepy Time",
                    "path": "description",
                    "text": "+{% AFK Gains for Fighting and Skilling",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Ruck Sack",
                    "name": "Ruck Sack",
                    "path": "curse",
                    "text": "-{% AFK Gain Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Zerg Rushogen",
                    "name": "Zerg Rushogen",
                    "path": "bonus",
                    "text": "+{% AFK Gain Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(14, <StatBonusModel>{
            "id": "talent-points",
            "name": "Talent Points",
            "group": "Progression",
            "keys": [
                "talentpts"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: SMART BOI TALENT",
                    "name": "SMART BOI TALENT",
                    "path": "description",
                    "text": "Sorry, mages don't get anything... Ok fine, you can have +{ Talent Points for each tab. NOTE: Doesn't affect Master Class",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Liquid Shop: TALENT POINT",
                    "name": "TALENT POINT",
                    "path": "description",
                    "text": "Gives a redeemable talent point for the 2nd Talent Tab. Applies to all characters. Also, this item's cost will never reset, never ever ever!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BUFF BOI TALENT",
                    "name": "BUFF BOI TALENT",
                    "path": "description",
                    "text": "+{ Talent Points for EACH tab! But it's just for warriors, don't tell the other classes!! NOTE: Doesn't affect Master Class",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: FAST BOI TALENT",
                    "name": "FAST BOI TALENT",
                    "path": "description",
                    "text": "+{ Talent Points for EACH tab, but just for Archers! Oh, and also for the SECRET class... NOTE: Doesn't affect Master Class",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: ASH AGUA",
                    "name": "ASH AGUA",
                    "path": "description",
                    "text": "+{ Talent Points for Tab 4",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: BUNNY BREW",
                    "name": "BUNNY BREW",
                    "path": "description",
                    "text": "+{ Talent Points for Tab 3.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: RAMIFICOCTION",
                    "name": "RAMIFICOCTION",
                    "path": "description",
                    "text": "+{ Talent Points for Tab 1. Shout out to that 1 person who'll make it this far without knowing what talents are, you're my hero!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: SIPPY SOUL",
                    "name": "SIPPY SOUL",
                    "path": "description",
                    "text": "+{ Talent Points for Tab 2.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "TWO STARZ",
                    "name": "TWO STARZ",
                    "path": "desc",
                    "text": "Gives +{ Star Talent points to spend as you wish",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Royal Talent Points I",
                    "name": "Royal Talent Points I",
                    "path": "description",
                    "text": "+{ Talent PTS for the Royal Guardian class.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Royal Talent Points II",
                    "name": "Royal Talent Points II",
                    "path": "description",
                    "text": "+{ Talent PTS for the Royal Guardian class.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Royal Talent Points III",
                    "name": "Royal Talent Points III",
                    "path": "description",
                    "text": "+{ Talent PTS for the Royal Guardian class.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Royal Talent Points IV",
                    "name": "Royal Talent Points IV",
                    "path": "description",
                    "text": "+{ Talent PTS for the Royal Guardian class.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "coconut",
                    "name": "Mafioso",
                    "path": "shinyBonus.description",
                    "text": "+{ Tab 2 Talent Pts",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "flake",
                    "name": "Frost Flake",
                    "path": "shinyBonus.description",
                    "text": "+{ Tab 3 Talent Pts",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "mimicA",
                    "name": "Mimic",
                    "path": "shinyBonus.description",
                    "text": "+{ Tab 1 Talent Pts",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "snailZ",
                    "name": "Snelbie",
                    "path": "shinyBonus.description",
                    "text": "+{ Tab 4 Talent Pts",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "snakeB",
                    "name": "Cryosnake",
                    "path": "shinyBonus.description",
                    "text": "+{ Star Talent Pts",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Star Scraper",
                    "name": "Star Scraper",
                    "path": "desc",
                    "text": "Get +33 Star Talent points, right now, for all characters, no questions asked.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "78",
                    "name": "78",
                    "path": "bonus",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G6",
                    "name": "Soda Can Card",
                    "path": "effect",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y18",
                    "name": "Falloween Pumpkin Card",
                    "path": "effect",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z15",
                    "name": "Gilded Efaunt Card",
                    "path": "effect",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ClamworksPromotionRepo",
                    "key": "1",
                    "name": "1",
                    "path": "bonus",
                    "text": "+1 Legend Talent PTS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ClamworksPromotionRepo",
                    "key": "4",
                    "name": "4",
                    "path": "bonus",
                    "text": "+1 Legend Talent PTS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w4b1",
                    "name": "Flying Worm",
                    "path": "desc",
                    "text": "{30 Talent Points for all classes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7e1",
                    "name": "Whallamus",
                    "path": "desc",
                    "text": "10x Class EXP and {10 Legend Talent PTS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Abomination Slayer VIII",
                    "name": "Abomination Slayer VIII",
                    "path": "description",
                    "text": "You have slain the crabcake abomination! @ +{ Windwalker Talent PTS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "My Talent is Best Talent",
                    "name": "My Talent is Best Talent",
                    "path": "description",
                    "text": "+{ Talent PTS for the Wind Walker class only",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Talented Masters",
                    "name": "Talented Masters",
                    "path": "description",
                    "text": "+{ Talent PTS for all other Master Classes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Talent Pts",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EventShopUpgradeRepo",
                    "key": "Legend Scroll",
                    "name": "Legend Scroll",
                    "path": "description",
                    "text": "Get +2 more Legend Talent PTS for World 7",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "WIZARD",
                    "name": "WIZARD",
                    "path": "familyBonus",
                    "text": "+{ STAR TAB TALENT POINTS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Ok fine, Talents for Thee too",
                    "name": "Ok fine, Talents for Thee too",
                    "path": "description",
                    "text": "+{ Talent PTS for all other Master Classes",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Talents for Me, not for Thee",
                    "name": "Talents for Me, not for Thee",
                    "path": "description",
                    "text": "+{ Talent PTS for the Death Bringer class only",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Star Dazzle",
                    "name": "Star Dazzle",
                    "path": "bonus",
                    "text": "+{ Star Talent Points",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "59",
                    "name": "Conical Crystal",
                    "path": "bonus",
                    "text": "+{ Talent PTS specifically for the Royal Guardian Masterclass",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "6",
                    "name": "Mawbone",
                    "path": "bonus",
                    "text": "+{ Talent PTS specifically for the Royal Guardian Masterclass",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LegendTalentRepo",
                    "key": "Super Duper Talents",
                    "name": "Super Duper Talents",
                    "path": "description",
                    "text": "Super Talent PTS give +{ more LVs to talents than they normally do",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LegendTalentRepo",
                    "key": "Super Talent Points",
                    "name": "Super Talent Points",
                    "path": "description",
                    "text": "You get +1 Super Talent Point at Class LV 500, LV 600, LV 700 and so on. Spend these on Talents to give them +$ LV!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MinigameUpgradeRepo",
                    "key": "Darts:1",
                    "name": "Darts:1",
                    "path": "text",
                    "text": "+{ Talent PTS for the first page!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrbletMarketUpgradeRepo",
                    "key": "TALENTED",
                    "name": "TALENTED",
                    "path": "description",
                    "text": "+{ Talent Points for Royal Guardians",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Obsidian",
                    "name": "Obsidian",
                    "path": "bonus",
                    "text": "+1 Legend Talent PTS to spend at Whallamus in World 7!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG6",
                    "name": "Soda Can Card",
                    "path": "cardData.effect",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY18",
                    "name": "Falloween Pumpkin Card",
                    "path": "cardData.effect",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ15",
                    "name": "Gilded Efaunt Card",
                    "path": "cardData.effect",
                    "text": "+{ Star Talent Pts (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC13",
                    "name": "Talent I Stamp",
                    "path": "bonus",
                    "text": "+{ Talent Points for Tab 1",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC14",
                    "name": "Talent II Stamp",
                    "path": "bonus",
                    "text": "+{ Talent Points for Tab 2",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC15",
                    "name": "Talent III Stamp",
                    "path": "bonus",
                    "text": "+{ Talent Points for Tab 3",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC16",
                    "name": "Talent IV Stamp",
                    "path": "bonus",
                    "text": "+{ Talent Points for Tab 4",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC17",
                    "name": "Talent V Stamp",
                    "path": "bonus",
                    "text": "+{ Talent Points for Tab 5",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC18",
                    "name": "Talent S Stamp",
                    "path": "bonus",
                    "text": "+{ Talent Points for Star Tab",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpelunkingTunnelRepo",
                    "key": "Exiled Throne",
                    "name": "Exiled Throne",
                    "path": "loreBonus",
                    "text": "1.50x chance for Marble Drops on Royal Guardians, and +50 Royal Guardian Talent PTS!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpelunkingTunnelRepo",
                    "key": "Lunarheim",
                    "name": "Lunarheim",
                    "path": "loreBonus",
                    "text": "+30 Max LV for Cooking Meals! @ +1 Super Talent PTS! @ +2 Gallery Slots!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpelunkingUpgradeRepo",
                    "key": "Royal Hardhat",
                    "name": "Royal Hardhat",
                    "path": "description",
                    "text": "+{ Talent PTS for your Royal Guardians!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Misc Stamp",
                    "name": "Misc Stamp",
                    "path": "descriptions[]",
                    "text": "+{ Talent Points for Tab 1",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The Fuzzy Dice",
                    "name": "The Fuzzy Dice",
                    "path": "bonuses[]",
                    "text": "+3 Talent Points",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Live Squid",
                    "name": "Live Squid",
                    "path": "unlockDescription",
                    "text": "+{ Legend Talent Point. Sponsored by Whallamus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "119",
                    "name": "Back To Basics",
                    "path": "description",
                    "text": "+{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "17",
                    "name": "Supernova Player",
                    "path": "description",
                    "text": "Gives { Star Talent Points.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "275",
                    "name": "Talented Reinvestor",
                    "path": "description",
                    "text": "Gives { extra Talent Point in the 'Calm Basics' Talent Tab",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "299",
                    "name": "Previous Points",
                    "path": "description",
                    "text": "+{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "44",
                    "name": "Jman Was Better",
                    "path": "description",
                    "text": "+{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "45",
                    "name": "Void Trial Rerun",
                    "path": "description",
                    "text": "Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "494",
                    "name": "Earlier Education",
                    "path": "description",
                    "text": "+{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "622",
                    "name": "Stonks!",
                    "path": "description",
                    "text": "Gives { Special Talent Points.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "8",
                    "name": "Star Player",
                    "path": "description",
                    "text": "Gives { Star Talent Points. Star Talents are found later in the game",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "119",
                    "name": "Back To Basics",
                    "path": "detail.description",
                    "text": "+{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "17",
                    "name": "Supernova Player",
                    "path": "detail.description",
                    "text": "Gives { Star Talent Points.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "275",
                    "name": "Talented Reinvestor",
                    "path": "detail.description",
                    "text": "Gives { extra Talent Point in the 'Calm Basics' Talent Tab",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "299",
                    "name": "Previous Points",
                    "path": "detail.description",
                    "text": "+{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "44",
                    "name": "Jman Was Better",
                    "path": "detail.description",
                    "text": "+{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "45",
                    "name": "Void Trial Rerun",
                    "path": "detail.description",
                    "text": "Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "494",
                    "name": "Earlier Education",
                    "path": "detail.description",
                    "text": "+{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "622",
                    "name": "Stonks!",
                    "path": "detail.description",
                    "text": "Gives { Special Talent Points.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "8",
                    "name": "Star Player",
                    "path": "detail.description",
                    "text": "Gives { Star Talent Points. Star Talents are found later in the game",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BARBARIAN",
                    "name": "BARBARIAN",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEGINNER",
                    "name": "BEGINNER",
                    "path": "talents[].detail.description",
                    "text": "Gives { Star Talent Points. Star Talents are found later in the game",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BOWMAN",
                    "name": "BOWMAN",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "CALM BASICS",
                    "name": "CALM BASICS",
                    "path": "talents[].detail.description",
                    "text": "Gives { Star Talent Points. Star Talents are found later in the game",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "HUNTER",
                    "name": "HUNTER",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "JOURNEYMAN",
                    "name": "JOURNEYMAN",
                    "path": "talents[].detail.description",
                    "text": "Gives { Star Talent Points.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "RAGE BASICS",
                    "name": "RAGE BASICS",
                    "path": "talents[].detail.description",
                    "text": "Gives { Star Talent Points. Star Talents are found later in the game",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SAVVY BASICS",
                    "name": "SAVVY BASICS",
                    "path": "talents[].detail.description",
                    "text": "Gives { Star Talent Points. Star Talents are found later in the game",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SHAMAN",
                    "name": "SHAMAN",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SQUIRE",
                    "name": "SQUIRE",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 1",
                    "name": "Special Talent 1",
                    "path": "talents[].detail.description",
                    "text": "Gives { Special Talent Points.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "VOIDWALKER",
                    "name": "VOIDWALKER",
                    "path": "talents[].detail.description",
                    "text": "Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIZARD",
                    "name": "WIZARD",
                    "path": "talents[].detail.description",
                    "text": "+{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TaskShopUpgradeRepo",
                    "key": "4:0",
                    "name": "4:0",
                    "path": "description1",
                    "text": "+{ Talent Pts for Tab 4, so you can",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TaskShopUpgradeRepo",
                    "key": "5:0",
                    "name": "5:0",
                    "path": "description1",
                    "text": "+{ Talent Pts for the 5th tab, which",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "My Talents, and Mine Alone",
                    "name": "My Talents, and Mine Alone",
                    "path": "description",
                    "text": "+{ Talent PTS for the Arcane Cultist class only",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Evolving Talent",
                    "name": "Evolving Talent",
                    "path": "description",
                    "text": "+{ Talent Points for Warrior, Archer, and Mage!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Natural Talent",
                    "name": "Natural Talent",
                    "path": "description",
                    "text": "+{ Talent Points. Go spend them!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Special Talent",
                    "name": "Special Talent",
                    "path": "description",
                    "text": "+{ Star Talent Points",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Stunning Talent",
                    "name": "Stunning Talent",
                    "path": "description",
                    "text": "+{ Talent Points for your Subclass. Talk to",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(15, <StatBonusModel>{
            "id": "drop-rate",
            "name": "Drop Rate",
            "group": "Economy",
            "keys": [
                "droprate",
                "droprarity"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: DROPPIN LOADS",
                    "name": "DROPPIN LOADS",
                    "path": "description",
                    "text": "+{% Drop Rate. Thanks to this upgrade, you can get even MORE angry when you keep not getting that rare item you're grinding for!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: ANEARFUL",
                    "name": "ANEARFUL",
                    "path": "description",
                    "text": "+{% Card drop rate. Even works offline, just like it always has! What do you mean this used to say something different...?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: SHIPINABOTTLE",
                    "name": "SHIPINABOTTLE",
                    "path": "description",
                    "text": "+{% Drop Rate MULTIPLIER! It's golden and pirate themed, of course it gives DR!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "TROVE",
                    "name": "TROVE",
                    "path": "desc",
                    "text": "Boosts drop rate by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 27",
                    "name": "Bonus 27",
                    "path": "effect",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 71",
                    "name": "Bonus 71",
                    "path": "effect",
                    "text": "+{% Marble Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArmoryUpgradeRepo",
                    "key": "Parchment Surplus",
                    "name": "Parchment Surplus",
                    "path": "description",
                    "text": "Boosts the drop rate of Parchments of Enchantment by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "27",
                    "name": "27",
                    "path": "description",
                    "text": "Increases Drop Rate for all your characters by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "skele",
                    "name": "Xylobone",
                    "path": "shinyBonus.description",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "slimeG",
                    "name": "Slime",
                    "path": "shinyBonus.description",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "w4b4",
                    "name": "Choccie",
                    "path": "shinyBonus.description",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Five Aces in the Deck",
                    "name": "Five Aces in the Deck",
                    "path": "desc",
                    "text": "Card drop rate boosted by 1.20x for all areas of the game.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "10",
                    "name": "10",
                    "path": "bonus",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "101",
                    "name": "101",
                    "path": "bonus",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "74",
                    "name": "74",
                    "path": "bonus",
                    "text": "+{% Dungeon Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A14",
                    "name": "Crystal Carrot Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "B2",
                    "name": "Mimic Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E10",
                    "name": "Bop Box Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H16",
                    "name": "Ancient Golem Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H17",
                    "name": "Crystal Glunko Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H3",
                    "name": "Mister Brightside Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "I13",
                    "name": "Minichief Spirit Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J12",
                    "name": "Coralcave Guardian Card",
                    "path": "effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J19",
                    "name": "Mantaray Card",
                    "path": "effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J21",
                    "name": "Ancientfish Card",
                    "path": "effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "J22",
                    "name": "Magni Pufferfin Card",
                    "path": "effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "X11",
                    "name": "Snakenhotep Card",
                    "path": "effect",
                    "text": "+{% Dungeon Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y1",
                    "name": "Giftmas Blobulyte Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y10",
                    "name": "Mr Blueberry Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y19",
                    "name": "IdleOn 4th Anniversary Card",
                    "path": "effect",
                    "text": "+{% Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y22",
                    "name": "Luckulyte Card",
                    "path": "effect",
                    "text": "+{% Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z21",
                    "name": "Emperor Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z24",
                    "name": "Domeo Magmus Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z6",
                    "name": "King Doot Card",
                    "path": "effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetBonusRepo",
                    "key": "6",
                    "name": "6",
                    "path": "bonus",
                    "text": "{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardSetRepo",
                    "key": "Event",
                    "name": "Event",
                    "path": "bonus",
                    "text": "{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ClamworksUpgradeRepo",
                    "key": "6",
                    "name": "ENCYSTATION UP",
                    "path": "description",
                    "text": "Boosts the drop rate of pearls by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Crystal3",
                    "name": "Crystal Custard",
                    "path": "desc",
                    "text": "{100% Drop Rate and Class Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet3",
                    "name": "Mallay",
                    "path": "desc",
                    "text": "1.30x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "caveD",
                    "name": "Crystal Glunko",
                    "path": "desc",
                    "text": "1.50x Damage, 1.40x Class EXP, 1.30x Drop Rate, and 1.20x extra Kills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "glass",
                    "name": "Quenchie",
                    "path": "desc",
                    "text": "+15% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "r0c",
                    "name": "Imperial Ogre",
                    "path": "desc",
                    "text": "{20% Marble and Parchment drop rate for Royal Guardians",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "slimeB",
                    "name": "Glunko The Massive",
                    "path": "desc",
                    "text": "3x Total Damage, 5x Class EXP gain, 1.5x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "slugG",
                    "name": "Lucky Slug",
                    "path": "desc",
                    "text": "{15% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "snakeR",
                    "name": "Santa Snake",
                    "path": "desc",
                    "text": "{25% Class EXP, {25% Drop Rate, 1.01x Class EXP, and 1.01x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w4c1",
                    "name": "Clammie",
                    "path": "desc",
                    "text": "{100% Class EXP and Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w6b3",
                    "name": "Mama Troll",
                    "path": "desc",
                    "text": "{100% Drop Rate and 1.50x Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "The Luck Factor",
                    "name": "The Luck Factor",
                    "path": "description",
                    "text": "Boosts the drop chance of ALL Tempest items, including medallions, by {% of your normal Drop Rate. @ Total Bonus: +$% Tempest Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ConstructionShrineRepo",
                    "key": "Clover Shrine",
                    "name": "Clover Shrine",
                    "path": "desc",
                    "text": "Boosts Drop Rate of players on this map by +{%. @ AFK Time to next Lv: @ }",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "1",
                    "name": "Slop Drop",
                    "path": "description",
                    "text": "Boost Drop Rate here in The Cove by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "12",
                    "name": "Droplier+",
                    "path": "description",
                    "text": "Mulitply Drop Rate here in this Cove by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "17",
                    "name": "Slop Drop+",
                    "path": "description",
                    "text": "Boost Drop Rate here by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "21",
                    "name": "Slop Drop++",
                    "path": "description",
                    "text": "Boost Drop Rate here in Cavern 18 by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CoveUpgradeRepo",
                    "key": "3",
                    "name": "Droplier",
                    "path": "description",
                    "text": "Mulitply Drop Rate here in this Cove by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Angelite",
                    "name": "Angelite",
                    "path": "description",
                    "text": "If you die, use up this item and revive instantly without losing 2 RNG items. Also +{% drop Rate.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Liars Craps",
                    "name": "Liars Craps",
                    "path": "description",
                    "text": "+{% drop rate, -{% Max HP.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Rabbit Paw",
                    "name": "Rabbit Paw",
                    "path": "description",
                    "text": "Increases your Drop Rate by +{%",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain11",
                    "name": "Relic Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Dungeon",
                    "name": "Dungeon",
                    "path": "passives[].effect",
                    "text": "Drop Rarity",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EmperorBonusRepo",
                    "key": "11",
                    "name": "11",
                    "path": "bonus",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquinoxChallengeRepo",
                    "key": "69",
                    "name": "69",
                    "path": "reward",
                    "text": "1.05x Drop Rate multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquinoxUpgradeRepo",
                    "key": "8",
                    "name": "Faux Jewels",
                    "path": "upgrade",
                    "text": "{5% Drop Rate. This is additive, so it's great but not THAT great. DR is DR though right? @   @ Total Bonus: {}% Drop",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "EFAUNT_SET",
                    "name": "EFAUNT_SET",
                    "path": "description",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "2",
                    "name": "2",
                    "path": "bonus",
                    "text": "% DROP RATE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "91",
                    "name": "91",
                    "path": "bonus",
                    "text": "% DROP RATE MULTI",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "99",
                    "name": "99",
                    "path": "bonus",
                    "text": "% BONUS DROP RATE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EventShopUpgradeRepo",
                    "key": "Singed Tome",
                    "name": "Singed Tome",
                    "path": "description",
                    "text": "Adds a new Drop Rate Multi bonus to the Tome in World 4",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ExoticMarketUpgradeRepo",
                    "key": "POMMELION SEED",
                    "name": "POMMELION SEED",
                    "path": "bonus",
                    "text": "+{% Drop Rate @ (Not Farming Related)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingLandRankUpgradeRepo",
                    "key": "Seed of Loot",
                    "name": "Seed of Loot",
                    "path": "description",
                    "text": "Increases the Drop Rate of all characters by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "ROYAL GUARDIAN",
                    "name": "ROYAL GUARDIAN",
                    "path": "familyBonus",
                    "text": "+{% DROP RATE MULTIPLIER",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GrimoireUpgradeRepo",
                    "key": "Skull of Major Droprate",
                    "name": "Skull of Major Droprate",
                    "path": "description",
                    "text": "+{% Drop Rate bonus for all characters, always!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "C2 Card Spotter",
                    "name": "C2 Card Spotter",
                    "path": "bonus",
                    "text": "+{% Card Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Gold Charm",
                    "name": "Gold Charm",
                    "path": "bonus",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Gloomie Lootie",
                    "name": "Gloomie Lootie",
                    "path": "description",
                    "text": "+5% Drop Rate for each Colony of Gloomie Mushrooms defeated! Drop rate here as in like, the one for stuff outside of the Caverns. @ Total Bonus: +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Sanctum of LOOT",
                    "name": "Sanctum of LOOT",
                    "path": "description",
                    "text": "+20% Drop Rate for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleMeasurementRepo",
                    "key": "15",
                    "name": "15",
                    "path": "description",
                    "text": "+{% DROP RATE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "Science Highlighter",
                    "name": "Science Highlighter",
                    "path": "bonus",
                    "text": "Adds a new bonus type to your crop scientist! Specifically '+1% Drop Rate' per Crop after 100! So having 105 crops would only give +5%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "14",
                    "name": "Gold Bangle",
                    "path": "bonus",
                    "text": "}x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Grounded Processor",
                    "name": "Grounded Processor",
                    "path": "bonus",
                    "text": "+{% Drop Rate if total is less than 5.00x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LegendTalentRepo",
                    "key": "Greatest Drop Party Ever",
                    "name": "Greatest Drop Party Ever",
                    "path": "description",
                    "text": "+{% Drop Rate for all players! @ This bonus is additive, not a multiplier.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MineheadOpponentRepo",
                    "key": "0",
                    "name": "Bronzehead",
                    "path": "bonus",
                    "text": "}x Total Damage and }x Drop Rate! @ (NOTE:All Bonuses earned from beating Opponents affect the rest of the game)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRepo",
                    "key": "2",
                    "name": "Wisdom",
                    "path": "rewards[].description",
                    "text": "+{% Player Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRewardRepo",
                    "key": "2:6",
                    "name": "2:6",
                    "path": "description",
                    "text": "+{% Player Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrbletMarketUpgradeRepo",
                    "key": "PARCHMORE",
                    "name": "PARCHMORE",
                    "path": "description",
                    "text": "+{% Parchment of Enchantment Drop Rate from Verminous Rats",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrionBonusRepo",
                    "key": "4",
                    "name": "4",
                    "path": "bonus",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Non Predatory Loot Box",
                    "name": "Non Predatory Loot Box",
                    "path": "bonuses[].bonus",
                    "text": "% Drop Rate",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "168",
                    "name": "Glimbo Insider Trading Secrets",
                    "path": "bonus",
                    "text": "+{% Drop Rate TRUE Multi per 100 Glimbo Trades! @ Total Bonus:^x DR",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "173",
                    "name": "Divine Design",
                    "path": "bonus",
                    "text": "<. Also, +{% Drop Rate.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RoyalStatueRepo",
                    "key": "1",
                    "name": "1",
                    "path": "description",
                    "text": "}千 DROP RATE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SneakingItemRepo",
                    "key": "NjTrP3",
                    "name": "Cotton Candy",
                    "path": "bonus",
                    "text": "}x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA14",
                    "name": "Crystal Carrot Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsB2",
                    "name": "Mimic Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE10",
                    "name": "Bop Box Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH16",
                    "name": "Ancient Golem Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH17",
                    "name": "Crystal Glunko Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH3",
                    "name": "Mister Brightside Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsI13",
                    "name": "Minichief Spirit Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ12",
                    "name": "Coralcave Guardian Card",
                    "path": "cardData.effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ19",
                    "name": "Mantaray Card",
                    "path": "cardData.effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ21",
                    "name": "Ancientfish Card",
                    "path": "cardData.effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsJ22",
                    "name": "Magni Pufferfin Card",
                    "path": "cardData.effect",
                    "text": "+{% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsX11",
                    "name": "Snakenhotep Card",
                    "path": "cardData.effect",
                    "text": "+{% Dungeon Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY1",
                    "name": "Giftmas Blobulyte Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY10",
                    "name": "Mr Blueberry Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY19",
                    "name": "IdleOn 4th Anniversary Card",
                    "path": "cardData.effect",
                    "text": "+{% Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY22",
                    "name": "Luckulyte Card",
                    "path": "cardData.effect",
                    "text": "+{% Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ21",
                    "name": "Emperor Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ24",
                    "name": "Domeo Magmus Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ6",
                    "name": "King Doot Card",
                    "path": "cardData.effect",
                    "text": "+{% Total Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CatchingNet12",
                    "name": "Wrangler of the Qoxzul",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentBows14",
                    "name": "Doublestring Godshooter",
                    "path": "misc2",
                    "text": "20% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape17",
                    "name": "Gilded Emperor Wings",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape18",
                    "name": "Chains of the Gilded Vaultguard",
                    "path": "misc2",
                    "text": "40% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentCape7",
                    "name": "Molten Cloak",
                    "path": "misc1",
                    "text": "30% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentGown1",
                    "name": "Cobalt Robe",
                    "path": "misc2",
                    "text": "60% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentGown3",
                    "name": "Evergreen Robe",
                    "path": "misc2",
                    "text": "75% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentGown5",
                    "name": "Corsair Uniform",
                    "path": "misc1",
                    "text": "50% Bonus Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats102",
                    "name": "Fanned Blossomage",
                    "path": "misc1",
                    "text": "2% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats106",
                    "name": "Crown of the Gods",
                    "path": "misc1",
                    "text": "15% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats108",
                    "name": "3rd Anniversary Ice Cream Topper",
                    "path": "misc2",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats116",
                    "name": "Goldberry",
                    "path": "misc1",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats119",
                    "name": "Emperor Kabuto",
                    "path": "misc1",
                    "text": "25% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats127",
                    "name": "Seal Team Skipper Hat",
                    "path": "misc1",
                    "text": "100% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats129",
                    "name": "Polkadot Beanie",
                    "path": "misc1",
                    "text": "1% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats130",
                    "name": "Leprechaun Hat",
                    "path": "misc1",
                    "text": "2% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats134",
                    "name": "Starry Hairpins",
                    "path": "misc1",
                    "text": "1% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats32",
                    "name": "Bandit Bob Mask",
                    "path": "misc1",
                    "text": "2% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats34",
                    "name": "Parasite",
                    "path": "misc1",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats40",
                    "name": "Pardoned Turkey",
                    "path": "misc1",
                    "text": "2% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats46",
                    "name": "Strawbiggy",
                    "path": "misc1",
                    "text": "4% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats50",
                    "name": "Green Beanie",
                    "path": "misc1",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats52",
                    "name": "Efaunt Helmet",
                    "path": "misc1",
                    "text": "5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats81",
                    "name": "Siege Captain Cap",
                    "path": "misc1",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats83",
                    "name": "Skulled Helmet of the Divine",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats86",
                    "name": "Carrotman Mask",
                    "path": "misc1",
                    "text": "1% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats90",
                    "name": "Straw Hat",
                    "path": "misc1",
                    "text": "5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentHats96",
                    "name": "Bamboo Hat",
                    "path": "misc1",
                    "text": "1% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain11",
                    "name": "Relic Chain",
                    "path": "misc1",
                    "text": "+[3, 5, 8] % Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag10",
                    "name": "3rd Anniversary IdleOn Nametag",
                    "path": "misc2",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag19",
                    "name": "Aethermoon Nametag",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag20",
                    "name": "Deadbones Nametag",
                    "path": "misc1",
                    "text": "25% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag21",
                    "name": "Treasure Nametag",
                    "path": "misc1",
                    "text": "25% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag22",
                    "name": "Tome Apprentice Nametag",
                    "path": "misc1",
                    "text": "5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag28",
                    "name": "Tome Legend Nametag",
                    "path": "misc1",
                    "text": "20% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag29",
                    "name": "Reliquarium Nametag",
                    "path": "misc1",
                    "text": "20% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag3",
                    "name": "Balling Nametag",
                    "path": "misc1",
                    "text": "40% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag32",
                    "name": "Sweet Chocolate Nametag",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag33",
                    "name": "Pot of Gold Nametag",
                    "path": "misc1",
                    "text": "30% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametag35",
                    "name": "5th Anniversary IdleOn Nametag",
                    "path": "misc1",
                    "text": "5% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica10",
                    "name": "3rd Anniversary IdleOn Nametag",
                    "path": "misc2",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica19",
                    "name": "Aethermoon Nametag",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica20",
                    "name": "Deadbones Nametag",
                    "path": "misc1",
                    "text": "25% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica21",
                    "name": "Treasure Nametag",
                    "path": "misc1",
                    "text": "25% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica22",
                    "name": "Tome Apprentice Nametag",
                    "path": "misc1",
                    "text": "5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica28",
                    "name": "Tome Legend Nametag",
                    "path": "misc1",
                    "text": "20% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica29",
                    "name": "Reliquarium Nametag",
                    "path": "misc1",
                    "text": "20% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica3",
                    "name": "Balling Nametag",
                    "path": "misc1",
                    "text": "40% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica32",
                    "name": "Sweet Chocolate Nametag",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica33",
                    "name": "Pot of Gold Nametag",
                    "path": "misc1",
                    "text": "30% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentNametagReplica35",
                    "name": "5th Anniversary IdleOn Nametag",
                    "path": "misc1",
                    "text": "5% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants30",
                    "name": "Tatters of the Gods",
                    "path": "misc1",
                    "text": "25% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPants31",
                    "name": "Emperor Zubon",
                    "path": "misc1",
                    "text": "35% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant17",
                    "name": "Chaotic Amarok Pendant",
                    "path": "misc2",
                    "text": "5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPendant18",
                    "name": "Strung Steamy",
                    "path": "misc1",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentPunching11",
                    "name": "Mittens of the Gods",
                    "path": "misc2",
                    "text": "40% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts38",
                    "name": "Robe of the Gods",
                    "path": "misc1",
                    "text": "30% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShirts39",
                    "name": "Emperor Sokutai Ho",
                    "path": "misc1",
                    "text": "40% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes36",
                    "name": "Devious Slippers of the Divine",
                    "path": "misc1",
                    "text": "15% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes38",
                    "name": "Drip of the Gods",
                    "path": "misc1",
                    "text": "30% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentShoes40",
                    "name": "Emperor Geta",
                    "path": "misc1",
                    "text": "40% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentSword9",
                    "name": "Massive Godbreaker",
                    "path": "misc2",
                    "text": "20% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentTools15",
                    "name": "Destroyer of the Mollo Gomme",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentToolsHatchet10",
                    "name": "Annihilator of the Yggdrasil",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentWands13",
                    "name": "Magnifique Godcaster",
                    "path": "misc2",
                    "text": "20% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FishingRod12",
                    "name": "Angler of the Iliunne",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG13",
                    "name": "Golden Cake",
                    "path": "goldenFoodData.effect",
                    "text": "Increases Drop Rate by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolBronzePop",
                    "name": "Bronze Obol of Pop",
                    "path": "misc1",
                    "text": "2% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolFrog",
                    "name": "Grumpy Obol of the Grandfrogger",
                    "path": "misc2",
                    "text": "1% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolGoldLuck",
                    "name": "Golden Obol of Triple Sixes",
                    "path": "misc1",
                    "text": "7% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolGoldPop",
                    "name": "Golden Obol of Poppity Pop",
                    "path": "misc1",
                    "text": "4% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolHyper0",
                    "name": "Hyper Obol of Lucky Rolls",
                    "path": "misc1",
                    "text": "4% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolHyperB0",
                    "name": "Hyper Obol of Rare Drops",
                    "path": "misc1",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolKnight",
                    "name": "Vigilant Obol of Ice Guard",
                    "path": "misc1",
                    "text": "8% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolLava",
                    "name": "Magma Obol of Big Time Domeo",
                    "path": "misc1",
                    "text": "14% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPinkLuck",
                    "name": "Dementia Obol of Infinisixes",
                    "path": "misc1",
                    "text": "15% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPinkPop",
                    "name": "Dementia Obol of Pop Pop Pop Pop",
                    "path": "misc1",
                    "text": "9% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPlatinumLuck",
                    "name": "Platinum Obol of Yahtzee Sixes",
                    "path": "misc1",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPlatinumPop",
                    "name": "Platinum Obol of Poppity Poppy",
                    "path": "misc1",
                    "text": "6% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolSilverLuck",
                    "name": "Silver Obol of Double Sixes",
                    "path": "misc1",
                    "text": "5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolSilverPop",
                    "name": "Silver Obol of Pop Pop",
                    "path": "misc1",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampA38",
                    "name": "Golden Sixes Stamp",
                    "path": "bonus",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC9",
                    "name": "Card Stamp",
                    "path": "bonus",
                    "text": "+{% Card Drop Rate. Go get them cards boy-o!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrapBoxSet10",
                    "name": "Containment of the Zrgyios",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy17",
                    "name": "One of the Divine",
                    "path": "misc1",
                    "text": "42% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy2",
                    "name": "Lucky Lad",
                    "path": "misc1",
                    "text": "7% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy20",
                    "name": "Luckier Lad",
                    "path": "misc1",
                    "text": "50% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy24",
                    "name": "Nine Dart Finish",
                    "path": "misc1",
                    "text": "9% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy25",
                    "name": "Luckiest Lad",
                    "path": "misc1",
                    "text": "777% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "Trophy9",
                    "name": "Ultra Unboxer",
                    "path": "misc1",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica17",
                    "name": "One of the Divine",
                    "path": "misc1",
                    "text": "42% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica2",
                    "name": "Lucky Lad",
                    "path": "misc1",
                    "text": "7% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica20",
                    "name": "Luckier Lad",
                    "path": "misc1",
                    "text": "50% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica24",
                    "name": "Nine Dart Finish",
                    "path": "misc1",
                    "text": "9% Drop Rate Multi",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica25",
                    "name": "Nine Dart Finish",
                    "path": "misc1",
                    "text": "777% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "TrophyReplica9",
                    "name": "Ultra Unboxer",
                    "path": "misc1",
                    "text": "3% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "WorshipSkull11",
                    "name": "Crystal Skull of Esquire Vnoze",
                    "path": "misc2",
                    "text": "10% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpelunkingUpgradeRepo",
                    "key": "Golden Hardhat",
                    "name": "Golden Hardhat",
                    "path": "description",
                    "text": "+{% Drop Rate. For all characters, all the time, except for the past. Only works starting now!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Combat Stamp:19",
                    "name": "Combat Stamp:19",
                    "path": "bonus",
                    "text": "DropRate",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Combat Stamp",
                    "name": "Combat Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Misc Stamp",
                    "name": "Misc Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Card Drop Rate. Go get them cards boy-o!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Druipi Major",
                    "name": "Druipi Major",
                    "path": "bonuses[]",
                    "text": "+12% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Pirate Booty",
                    "name": "Pirate Booty",
                    "path": "bonuses[]",
                    "text": "+5% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "9",
                    "name": "9",
                    "path": "description",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Unagi Nigiri",
                    "name": "Unagi Nigiri",
                    "path": "unlockDescription",
                    "text": "}x Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "168",
                    "name": "Orb Of Remembrance",
                    "path": "description",
                    "text": "+1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "239",
                    "name": "Graded Rate",
                    "path": "description",
                    "text": "+{% Drop Rate per Resource Grade across all worlds.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "24",
                    "name": "Curse Of Mr Looty Booty",
                    "path": "description",
                    "text": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "279",
                    "name": "Robbinghood",
                    "path": "description",
                    "text": "Monster drop rate increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "328",
                    "name": "Archlord Of The Pirates",
                    "path": "description",
                    "text": "+{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "655",
                    "name": "Boss Battle Spillover",
                    "path": "description",
                    "text": "+{% Drop Rate for each difficulty of weekly boss battle defeated this week.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "168",
                    "name": "Orb Of Remembrance",
                    "path": "detail.description",
                    "text": "+1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "239",
                    "name": "Graded Rate",
                    "path": "detail.description",
                    "text": "+{% Drop Rate per Resource Grade across all worlds.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "24",
                    "name": "Curse Of Mr Looty Booty",
                    "path": "detail.description",
                    "text": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "279",
                    "name": "Robbinghood",
                    "path": "detail.description",
                    "text": "Monster drop rate increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "328",
                    "name": "Archlord Of The Pirates",
                    "path": "detail.description",
                    "text": "+{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "655",
                    "name": "Boss Battle Spillover",
                    "path": "detail.description",
                    "text": "+{% Drop Rate for each difficulty of weekly boss battle defeated this week.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ARCHER",
                    "name": "ARCHER",
                    "path": "talents[].detail.description",
                    "text": "Monster drop rate increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "DIVINE KNIGHT",
                    "name": "DIVINE KNIGHT",
                    "path": "talents[].detail.description",
                    "text": "+1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "JOURNEYMAN",
                    "name": "JOURNEYMAN",
                    "path": "talents[].detail.description",
                    "text": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "ROYAL GUARDIAN",
                    "name": "ROYAL GUARDIAN",
                    "path": "talents[].detail.description",
                    "text": "+{% Drop Rate per Resource Grade across all worlds.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SIEGE BREAKER",
                    "name": "SIEGE BREAKER",
                    "path": "talents[].detail.description",
                    "text": "+{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 4",
                    "name": "Special Talent 4",
                    "path": "talents[].detail.description",
                    "text": "+{% Drop Rate for each difficulty of weekly boss battle defeated this week.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TesseractUpgradeRepo",
                    "key": "Drop Rate Crossfire",
                    "name": "Drop Rate Crossfire",
                    "path": "description",
                    "text": "{% of your Drop Rate affects Prisma Bubble drop chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TomeBonusRepo",
                    "key": "2",
                    "name": "2",
                    "path": "bonus",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Card Retirement",
                    "name": "Card Retirement",
                    "path": "description",
                    "text": "Cards that give Card Drop Rate bonuses become",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Drops for Days",
                    "name": "Drops for Days",
                    "path": "description",
                    "text": "+{% Drop Rate, also known by the",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Midas Minded",
                    "name": "Midas Minded",
                    "path": "bonus",
                    "text": "+{% Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(16, <StatBonusModel>{
            "id": "card-drop",
            "name": "Card Drop Chance",
            "group": "Economy",
            "keys": [
                "carddrop"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: CARD CHAMP",
                    "name": "CARD CHAMP",
                    "path": "description",
                    "text": "+{% Card Drop Chance for all card types, even Party Dungeon cards!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: ANEARFUL",
                    "name": "ANEARFUL",
                    "path": "description",
                    "text": "+{% Card drop rate. Even works offline, just like it always has! What do you mean this used to say something different...?",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Five Aces in the Deck",
                    "name": "Five Aces in the Deck",
                    "path": "desc",
                    "text": "Card drop rate boosted by 1.20x for all areas of the game.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "12",
                    "name": "12",
                    "path": "bonus",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A9",
                    "name": "Gigafrog Card",
                    "path": "effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "B11",
                    "name": "Snelbie Card",
                    "path": "effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "E2",
                    "name": "Sir Stache Card",
                    "path": "effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y8",
                    "name": "Egggulyte Card",
                    "path": "effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonKeychainBonusRepo",
                    "key": "EquipmentKeychain4",
                    "name": "8 Ball Chain",
                    "path": "bonuses[].bonus",
                    "text": "% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "26",
                    "name": "26",
                    "path": "bonus",
                    "text": "% CARD DROP CHANCE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "C2 Card Spotter",
                    "name": "C2 Card Spotter",
                    "path": "bonus",
                    "text": "+{% Card Drop Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA9",
                    "name": "Gigafrog Card",
                    "path": "cardData.effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsB11",
                    "name": "Snelbie Card",
                    "path": "cardData.effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsE2",
                    "name": "Sir Stache Card",
                    "path": "cardData.effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY8",
                    "name": "Egggulyte Card",
                    "path": "cardData.effect",
                    "text": "+{% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentKeychain4",
                    "name": "8 Ball Chain",
                    "path": "misc1",
                    "text": "+[3, 6, 10] % Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolBronzeCard",
                    "name": "Bronze Obol of Cards",
                    "path": "misc1",
                    "text": "1% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolGoldCard",
                    "name": "Golden Obol of Cards",
                    "path": "misc1",
                    "text": "5% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPinkCard",
                    "name": "Dementia Obol of Cards",
                    "path": "misc1",
                    "text": "10% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolPlatinumCard",
                    "name": "Platinum Obol of Cards",
                    "path": "misc1",
                    "text": "7% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "ObolSilverCard",
                    "name": "Silver Obol of Cards",
                    "path": "misc1",
                    "text": "3% Card Drop Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC9",
                    "name": "Card Stamp",
                    "path": "bonus",
                    "text": "+{% Card Drop Rate. Go get them cards boy-o!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Misc Stamp:5",
                    "name": "Misc Stamp:5",
                    "path": "bonus",
                    "text": "CardDrop",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Misc Stamp",
                    "name": "Misc Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Card Drop Rate. Go get them cards boy-o!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Pokaminni",
                    "name": "Pokaminni",
                    "path": "bonuses[]",
                    "text": "+15% Card Drop",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "28",
                    "name": "Cards Galore",
                    "path": "description",
                    "text": "+{% Card Drop Chance. As with all card drop bonuses, this affects AFK too.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "628",
                    "name": "Cardiovascular!",
                    "path": "description",
                    "text": "+{% additional card drop chance. It's multiplicative, so it always helps!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "28",
                    "name": "Cards Galore",
                    "path": "detail.description",
                    "text": "+{% Card Drop Chance. As with all card drop bonuses, this affects AFK too.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "628",
                    "name": "Cardiovascular!",
                    "path": "detail.description",
                    "text": "+{% additional card drop chance. It's multiplicative, so it always helps!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "JOURNEYMAN",
                    "name": "JOURNEYMAN",
                    "path": "talents[].detail.description",
                    "text": "+{% Card Drop Chance. As with all card drop bonuses, this affects AFK too.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 2",
                    "name": "Special Talent 2",
                    "path": "talents[].detail.description",
                    "text": "+{% additional card drop chance. It's multiplicative, so it always helps!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Card Retirement",
                    "name": "Card Retirement",
                    "path": "description",
                    "text": "Cards that give Card Drop Rate bonuses become",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(17, <StatBonusModel>{
            "id": "money",
            "name": "Coins from Monsters",
            "group": "Economy",
            "keys": [
                "cash",
                "monstercash",
                "money"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: NICKEL OF WISDOM",
                    "name": "NICKEL OF WISDOM",
                    "path": "description",
                    "text": "+{% Cash from Monsters for every 250 WIS. Wisdom allows the nickel to trick others into thinking its a Dime, increasing its value!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: PENNY OF STRENGTH",
                    "name": "PENNY OF STRENGTH",
                    "path": "description",
                    "text": "+{% Cash from Monsters for every 250 STR. The pennies reflect your strength in themselves, thus making them more valuable!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: DOLLAR OF AGILITY",
                    "name": "DOLLAR OF AGILITY",
                    "path": "description",
                    "text": "+{% Cash from Monsters for every 250 AGI. The extra agility allows the dollars to stretch in size and increase in value!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: DIETER DRINK",
                    "name": "DIETER DRINK",
                    "path": "description",
                    "text": "Monsters drop +{% more money.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 10",
                    "name": "Bonus 10",
                    "path": "effect",
                    "text": "+{% Cash from Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 11",
                    "name": "Bonus 11",
                    "path": "effect",
                    "text": "+{% Cash from Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BellBonusRepo",
                    "key": "6",
                    "name": "6",
                    "path": "description",
                    "text": "+{% COINS FROM FOUNTAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingArenaBonusRepo",
                    "key": "14",
                    "name": "14",
                    "path": "description",
                    "text": "2X MONSTER CASH",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingArenaBonusRepo",
                    "key": "5",
                    "name": "5",
                    "path": "description",
                    "text": "1.5X MONSTER CASH",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "11",
                    "name": "11",
                    "path": "bonus",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "90",
                    "name": "90",
                    "path": "bonus",
                    "text": "+{% Money from mobs (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "A13",
                    "name": "Nutto Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "B14",
                    "name": "Bandit Bob Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G1",
                    "name": "Purp Mushroom Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H6",
                    "name": "Molti Card",
                    "path": "effect",
                    "text": "+{% Money from mobs (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y2",
                    "name": "Meaning of Giftmas Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Y23",
                    "name": "Potluck Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z0",
                    "name": "Baba Yaga Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z12",
                    "name": "Dilapidated Slush Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z20",
                    "name": "Sacrilegious Kattlekruk Card",
                    "path": "effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Pet10",
                    "name": "Cool Bird",
                    "path": "desc",
                    "text": "4x Coins from Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "PotG",
                    "name": "Potluck",
                    "path": "desc",
                    "text": "2.5x Coins from Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7a1",
                    "name": "Equinox Broadbass",
                    "path": "desc",
                    "text": "1.50x Coins from monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7a5",
                    "name": "Balloonfish",
                    "path": "desc",
                    "text": "4x Coins from monsters, and 4x Masterclass drops",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Bunt Cake",
                    "name": "Bunt Cake",
                    "path": "bonusText",
                    "text": "+{% Cash from Monsters",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Salad",
                    "name": "Salad",
                    "path": "bonusText",
                    "text": "+{% Cash from Monsters",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonEnhancementRepo",
                    "key": "2:% CASH FROM MOBS",
                    "name": "2:% CASH FROM MOBS",
                    "path": "effect",
                    "text": "% CASH FROM MOBS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonItemRepo",
                    "key": "Tax Ledger",
                    "name": "Tax Ledger",
                    "path": "description",
                    "text": "Monsters drop +{% more Cash to spend at NPC shop.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DungeonPassiveRepo",
                    "key": "Flurbo",
                    "name": "Flurbo",
                    "path": "passives[].effect",
                    "text": "Monster Cash",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EquipmentSetRepo",
                    "key": "GOLD_SET",
                    "name": "GOLD_SET",
                    "path": "description",
                    "text": "}x Coins Dropped by Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "40",
                    "name": "40",
                    "path": "bonus",
                    "text": "% CASH FROM MOBS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EventShopUpgradeRepo",
                    "key": "Government Subsidy",
                    "name": "Government Subsidy",
                    "path": "description",
                    "text": "Get 1.60x more coins from defeating monsters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GambitBonusRepo",
                    "key": "7",
                    "name": "7",
                    "path": "description",
                    "text": "} Coins from monsters 梦",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "familyBonus",
                    "text": "{千 COINS FROM MOBS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "Science Environmentally Sourced Pencil",
                    "name": "Science Environmentally Sourced Pencil",
                    "path": "bonus",
                    "text": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+15% Cash from Mobs' per crop found!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabBonusRepo",
                    "key": "Fungi Finger Pocketer",
                    "name": "Fungi Finger Pocketer",
                    "path": "description",
                    "text": "+2% extra cash from monsters for every 1 million Green Mushroom kills your account has, which can be viewed at Death Note. @ - @ Total Bonus: {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MinigameUpgradeRepo",
                    "key": "Hoops:1",
                    "name": "Hoops:1",
                    "path": "text",
                    "text": "+{% Coins dropped by monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Utilitarian Capsule",
                    "name": "Utilitarian Capsule",
                    "path": "bonuses[].bonus",
                    "text": "% Cash from Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "149",
                    "name": "Glimbo Linguistics",
                    "path": "bonus",
                    "text": "You can now speak to Glimbo, and make trades with him! Also boosts coins dropped by monsters by }x!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Maneki Kat",
                    "name": "Maneki Kat",
                    "path": "bonus",
                    "text": "+{% coins from all monsters per class level of your highest leveled character. Total Bonus: +}% coins",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SneakingItemRepo",
                    "key": "NjTrP16",
                    "name": "Gumball Necklace",
                    "path": "bonus",
                    "text": "}x Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsA13",
                    "name": "Nutto Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsB14",
                    "name": "Bandit Bob Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG1",
                    "name": "Purp Mushroom Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH6",
                    "name": "Molti Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from mobs (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY2",
                    "name": "Meaning of Giftmas Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsY23",
                    "name": "Potluck Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ0",
                    "name": "Baba Yaga Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ12",
                    "name": "Dilapidated Slush Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ20",
                    "name": "Sacrilegious Kattlekruk Card",
                    "path": "cardData.effect",
                    "text": "+{% Money from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "FoodG6",
                    "name": "Golden Bread",
                    "path": "goldenFoodData.effect",
                    "text": "Boosts coins dropped by mobs by [%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Aji Sashimi",
                    "name": "Aji Sashimi",
                    "path": "unlockDescription",
                    "text": "}x extra coins dropped by monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Tobo Twins",
                    "name": "Tobo Twins",
                    "path": "unlockDescription",
                    "text": "}x extra coins dropped by monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "3",
                    "name": "Spare Change",
                    "path": "description",
                    "text": "All Regular Monsters drop {% more money",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "30",
                    "name": "Coin Toss",
                    "path": "description",
                    "text": "Throws a coin which deals {% Dmg. Damage also increases the more money you have",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "433",
                    "name": "Dustwalker",
                    "path": "description",
                    "text": "+{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "3",
                    "name": "Spare Change",
                    "path": "detail.description",
                    "text": "All Regular Monsters drop {% more money",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "30",
                    "name": "Coin Toss",
                    "path": "detail.description",
                    "text": "Throws a coin which deals {% Dmg. Damage also increases the more money you have",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "433",
                    "name": "Dustwalker",
                    "path": "detail.description",
                    "text": "+{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "talents[].detail.description",
                    "text": "Throws a coin which deals {% Dmg. Damage also increases the more money you have",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Bored to Death",
                    "name": "Bored to Death",
                    "path": "description",
                    "text": "+{% Coins from Monsters per POW 10 Bean Kills.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Bubble Money",
                    "name": "Bubble Money",
                    "path": "description",
                    "text": "+{% Coins from Mobs for each time you upgrade",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Dirty Money",
                    "name": "Dirty Money",
                    "path": "description",
                    "text": "+{% Coins from Monsters per POW 10 Poop Kills",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Monster Tax",
                    "name": "Monster Tax",
                    "path": "description",
                    "text": "+{% Coins dropped by Monsters.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Jawbreaker",
                    "name": "Jawbreaker",
                    "path": "bonus",
                    "text": "+{% Coins from Monsters",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(18, <StatBonusModel>{
            "id": "carry-capacity",
            "name": "Carry Capacity",
            "group": "Economy",
            "keys": [
                "allcarrycap"
            ],
            "grants": [
                {
                    "repository": "BribeRepo",
                    "key": "Bottomless Bags",
                    "name": "Bottomless Bags",
                    "path": "desc",
                    "text": "Boosts Carry Capacity by +5%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "frogBIG",
                    "name": "Gigafrog",
                    "path": "desc",
                    "text": "{25% Carry Capacity for all item types",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "ram",
                    "name": "Dedotated Ram",
                    "path": "desc2",
                    "text": "Use Storage Chest from anywhere, and +30% Carry Capacity",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ConstructionShrineRepo",
                    "key": "Pantheon Shrine",
                    "name": "Pantheon Shrine",
                    "path": "desc",
                    "text": "Boosts Carry Capacity of players on this map by +{%. @ AFK Time to next Lv: @ }",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GuildBonusRepo",
                    "key": "Rucksack",
                    "name": "Rucksack",
                    "path": "bonus",
                    "text": "+{% Total Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB21",
                    "name": "Bag o Heads Stamp",
                    "path": "bonus",
                    "text": "+{% Carry Capacity for Fishing Items",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB23",
                    "name": "Bugsack Stamp",
                    "path": "bonus",
                    "text": "+{% Carry Capacity for Catching Items",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB4",
                    "name": "Lil' Mining Baggy Stamp",
                    "path": "stampData.upgradeText",
                    "text": "{} Mining Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB6",
                    "name": "Choppin' Bag Stamp",
                    "path": "stampData.upgradeText",
                    "text": "{} Choppin Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB8",
                    "name": "Matty Bag Stamp",
                    "path": "stampData.upgradeText",
                    "text": "{} Material Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC2",
                    "name": "Mason Jar Stamp",
                    "path": "bonus",
                    "text": "+{% Carry Capacity for ALL item types!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Misc Stamp:1",
                    "name": "Misc Stamp:1",
                    "path": "bonus",
                    "text": "AllCarryCap",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Misc Stamp",
                    "name": "Misc Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Carry Capacity for ALL item types!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Carry Capacity for Fishing Items",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Mr No Sleep",
                    "name": "Mr No Sleep",
                    "path": "bonuses[]",
                    "text": "+30% Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Pack Mule",
                    "name": "Pack Mule",
                    "path": "bonuses[]",
                    "text": "+10% Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "The OG Skiller",
                    "name": "The OG Skiller",
                    "path": "bonuses[]",
                    "text": "+5% Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "634",
                    "name": "Telekinetic Storage",
                    "path": "description",
                    "text": "Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "78",
                    "name": "Extra Bags",
                    "path": "description",
                    "text": "Carry Capacity for materials is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "634",
                    "name": "Telekinetic Storage",
                    "path": "detail.description",
                    "text": "Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "78",
                    "name": "Extra Bags",
                    "path": "detail.description",
                    "text": "Carry Capacity for materials is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEGINNER",
                    "name": "BEGINNER",
                    "path": "talents[].detail.description",
                    "text": "Carry Capacity for materials is increased by {%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "Special Talent 2",
                    "name": "Special Talent 2",
                    "path": "talents[].detail.description",
                    "text": "Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Ruck Sack",
                    "name": "Ruck Sack",
                    "path": "bonus",
                    "text": "+{% Carry Capacity",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Zerg Rushogen",
                    "name": "Zerg Rushogen",
                    "path": "curse",
                    "text": "-{% Carry Capacity",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(19, <StatBonusModel>{
            "id": "meal-cooking-speed",
            "name": "Meal Cooking Speed",
            "group": "Cooking",
            "keys": [
                "mcook",
                "mealcook",
                "zmealfarm"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: DREADNOG",
                    "name": "DREADNOG",
                    "path": "description",
                    "text": "+{% Cooking Speed for meals. No, MEALS, not meel, dont cook him!! Stop!! STOP!!!!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: LONG ISLAND TEA",
                    "name": "LONG ISLAND TEA",
                    "path": "description",
                    "text": "+{% Meal Cooking Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Burned Mello",
                    "name": "Burned Mello",
                    "path": "bonusText",
                    "text": "+{% Meal Cooking Spd",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Corndog",
                    "name": "Corndog",
                    "path": "bonusText",
                    "text": "+{% Meal Cooking Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Double Cherry",
                    "name": "Double Cherry",
                    "path": "bonusText",
                    "text": "+{% Meal Cooking Spd",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Egg",
                    "name": "Egg",
                    "path": "bonusText",
                    "text": "+{% Meal Cooking Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Soda",
                    "name": "Soda",
                    "path": "bonusText",
                    "text": "+{% Meal Cooking Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "MSA now gives +10% bonus Meal Cooking speed per 10 total Waves",
                    "name": "MSA Mealing",
                    "path": "description",
                    "text": "MSA now gives +10% bonus Meal Cooking speed per 10 total Waves",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB37",
                    "name": "Cooked Meal Stamp",
                    "path": "bonus",
                    "text": "+{% Meal Cooking Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Skills Stamp:34",
                    "name": "Skills Stamp:34",
                    "path": "bonus",
                    "text": "MealCook",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Meal Cooking Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "59",
                    "name": "Blood Marrow",
                    "path": "description",
                    "text": "+{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "59",
                    "name": "Blood Marrow",
                    "path": "detail.description",
                    "text": "+{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "VOIDWALKER",
                    "name": "VOIDWALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Kitchen Dream-mare",
                    "name": "Kitchen Dream-mare",
                    "path": "description",
                    "text": "}x meal cooking speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(20, <StatBonusModel>{
            "id": "recipe-cooking-speed",
            "name": "Recipe Cooking Speed",
            "group": "Cooking",
            "keys": [
                "rcook"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: SPOOK PINT",
                    "name": "SPOOK PINT",
                    "path": "description",
                    "text": "+{% New Recipe Cooking Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Canopy",
                    "name": "Canopy",
                    "path": "bonusText",
                    "text": "+{% Recipe Cooking Spd",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Pie",
                    "name": "Pie",
                    "path": "bonusText",
                    "text": "+{% Recipe Cooking Spd",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB38",
                    "name": "Spice Stamp",
                    "path": "bonus",
                    "text": "+{% New Recipe Cooking Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% New Recipe Cooking Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(21, <StatBonusModel>{
            "id": "refinery-speed",
            "name": "Refinery Speed",
            "group": "Construction",
            "keys": [
                "polyrefspd",
                "refspd"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: RED MALT",
                    "name": "RED MALT",
                    "path": "description",
                    "text": "+{% Refinery Cycle Speed. I just want to see you squirm a bit more as you decide where to spend your precious salts hahahaha!!",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "PIPE GAUGE",
                    "name": "PIPE GAUGE",
                    "path": "desc",
                    "text": "Increases the speed of refinery cycles by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 25",
                    "name": "Bonus 25",
                    "path": "effect",
                    "text": "+{% Refinery Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "33",
                    "name": "33",
                    "path": "description",
                    "text": "Boosts Refinery Cycle Speed by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "Pet4",
                    "name": "Whale",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Refinery Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "beanG",
                    "name": "Bored Bean",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Refinery Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "demonP",
                    "name": "Demon Genie",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Refinery Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Tasty Treat",
                    "name": "Tasty Treat",
                    "path": "bonusText",
                    "text": "+{% Polymer Refinery Spd",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "DIVINE KNIGHT",
                    "name": "DIVINE KNIGHT",
                    "path": "familyBonus",
                    "text": "+{% Refinery Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabBonusRepo",
                    "key": "Gilded Cyclical Tubing",
                    "name": "Gilded Cyclical Tubing",
                    "path": "description",
                    "text": "All refinery cycles occur 3x faster. Faster cycles means more salts!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LegendTalentRepo",
                    "key": "More Soot More Salt",
                    "name": "More Soot More Salt",
                    "path": "description",
                    "text": "Refinery cycles are }x faster",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "49",
                    "name": "Polymer Refinery",
                    "path": "bonus",
                    "text": "Unlocks a new tab in the Refinery, POLYMERIZATION! Also, +{% faster refinery cycles for ALL tabs!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftConstructMasteryRepo",
                    "key": "0",
                    "name": "0",
                    "path": "bonus",
                    "text": "+1% REFINERY SPD PER 10 TOT LV",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SaltLickRepo",
                    "key": "Refinery2",
                    "name": "Explosive Salts",
                    "path": "desc",
                    "text": "+{% Refinery Speed for all cycle types. In other words, cycles take less time.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampC22",
                    "name": "Refinery Stamp",
                    "path": "bonus",
                    "text": "+{% Faster refinery cycles",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Misc Stamp",
                    "name": "Misc Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Faster refinery cycles",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "130",
                    "name": "Refinery Throttle",
                    "path": "description",
                    "text": "Automatically trigger { Refinery Cycles. Still costs materials, though.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "130",
                    "name": "Refinery Throttle",
                    "path": "detail.description",
                    "text": "Automatically trigger { Refinery Cycles. Still costs materials, though.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SQUIRE",
                    "name": "SQUIRE",
                    "path": "talents[].detail.description",
                    "text": "Automatically trigger { Refinery Cycles. Still costs materials, though.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(22, <StatBonusModel>{
            "id": "printer-sample",
            "name": "Printer Sample Size",
            "group": "Construction",
            "keys": [
                "sample"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: SAMPLE IT",
                    "name": "SAMPLE IT",
                    "path": "description",
                    "text": "+{% Sample Size when taking samples for the 3d printer. Finally, your statisitcal analysis will be accurate!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: SNOW SLURRY",
                    "name": "SNOW SLURRY",
                    "path": "description",
                    "text": "+{% Printer sample size. My my there are a lot of these 'sample size' bonuses in the game... too many...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 5",
                    "name": "Bonus 5",
                    "path": "effect",
                    "text": "+{% Sample Size",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w5b6",
                    "name": "Biggole Mole",
                    "path": "desc",
                    "text": "3d Printer samples grow {1%/day for 100 days",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompassUpgradeRepo",
                    "key": "Moon of Print",
                    "name": "Moon of Print",
                    "path": "description",
                    "text": "3d Printer Samples grow by +{% every day for 100 days",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "60",
                    "name": "60",
                    "path": "bonus",
                    "text": "% SAMPLE SIZE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GameClassRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "familyBonus",
                    "text": "+{% PRINTER SAMPLE SIZE",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Utilitarian Capsule",
                    "name": "Utilitarian Capsule",
                    "path": "bonuses[].bonus",
                    "text": "% Printer Sample Size",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Gold Relic",
                    "name": "Gold Relic",
                    "path": "bonus",
                    "text": "All 3d printer samples grow by +2% per day for 40 days. Resets when taking a sample. Bonus shown in 3d Printer.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB30",
                    "name": "Stample Stamp",
                    "path": "stampData.upgradeText",
                    "text": "{}% Sample Size",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB32",
                    "name": "Amplestample Stamp",
                    "path": "stampData.upgradeText",
                    "text": "{}% Sample Size",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "133",
                    "name": "Super Samples",
                    "path": "description",
                    "text": "+{% Sample Size when taking Samples for the 3d printer.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "32",
                    "name": "Printer Go Brrr",
                    "path": "description",
                    "text": "Print { Hours of printer samples instantly. }% chance to have no cooldown!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "133",
                    "name": "Super Samples",
                    "path": "detail.description",
                    "text": "+{% Sample Size when taking Samples for the 3d printer.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "32",
                    "name": "Printer Go Brrr",
                    "path": "detail.description",
                    "text": "Print { Hours of printer samples instantly. }% chance to have no cooldown!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "MAESTRO",
                    "name": "MAESTRO",
                    "path": "talents[].detail.description",
                    "text": "Print { Hours of printer samples instantly. }% chance to have no cooldown!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "SQUIRE",
                    "name": "SQUIRE",
                    "path": "talents[].detail.description",
                    "text": "+{% Sample Size when taking Samples for the 3d printer.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TaskShopUpgradeRepo",
                    "key": "2:4",
                    "name": "2:4",
                    "path": "description1",
                    "text": "+0.5% Printer Sample Size per purchase.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "The Royal Sampler",
                    "name": "The Royal Sampler",
                    "path": "bonus",
                    "text": "+{% 3d Printer Sample Size",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(23, <StatBonusModel>{
            "id": "lab-exp",
            "name": "Lab EXP",
            "group": "Laboratory",
            "keys": [
                "lexp"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: MATRIX EVOLVED",
                    "name": "MATRIX EVOLVED",
                    "path": "description",
                    "text": "+{% Lab EXP Gain. Also +{% ineptitude to face the reality of what's REALLY going on behind the scenes...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: BLOAT DRAFT",
                    "name": "BLOAT DRAFT",
                    "path": "description",
                    "text": "+{% Lab EXP gain. Strange, you'd think someone dumb enough to drink a bloated blobfish drink wouldn't get bonus lab exp at all...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemySigilRepo",
                    "key": "LAB TESSTUBE",
                    "name": "LAB TESSTUBE",
                    "path": "desc",
                    "text": "Boosts Lab EXP gain by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 29",
                    "name": "Bonus 29",
                    "path": "effect",
                    "text": "+{% Lab EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "31",
                    "name": "31",
                    "path": "description",
                    "text": "Increases Lab EXP gain by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "79",
                    "name": "79",
                    "path": "bonus",
                    "text": "+{% Lab EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G7",
                    "name": "Gelatinous Cuboid Card",
                    "path": "effect",
                    "text": "+{% Lab EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "Crystal4",
                    "name": "Crystal Capybara",
                    "path": "desc",
                    "text": "1.75x Lab EXP and Divinity EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Garlicles Bread",
                    "name": "Garlicles Bread",
                    "path": "bonusText",
                    "text": "+{% Lab EXP",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Pretzel",
                    "name": "Pretzel",
                    "path": "bonusText",
                    "text": "+{% Lab EXP",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Sawdust",
                    "name": "Sawdust",
                    "path": "bonusText",
                    "text": "+{% Lab EXP",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Nobisect",
                    "name": "Nobisect",
                    "path": "majorBonus",
                    "text": "This character is always active within the Lab Mainframe. However, they will not gain any Lab EXP!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EtcBonusRepo",
                    "key": "65",
                    "name": "65",
                    "path": "bonus",
                    "text": "% LAB EXP",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Conductive Nanochip",
                    "name": "Conductive Nanochip",
                    "path": "bonus",
                    "text": "+{% Lab EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabJewelRepo",
                    "key": "Purple Rhombol",
                    "name": "Purple Rhombol",
                    "path": "effect",
                    "text": "All players get +}% Lab EXP gain.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PostOfficeBoxUpgradeRepo",
                    "key": "Science Spare Parts",
                    "name": "Science Spare Parts",
                    "path": "bonuses[].bonus",
                    "text": "% Lab EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG7",
                    "name": "Gelatinous Cuboid Card",
                    "path": "cardData.effect",
                    "text": "+{% Lab EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentRings30",
                    "name": "Souped Lab Ring",
                    "path": "misc1",
                    "text": "25% Lab Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB42",
                    "name": "Lab Tube Stamp",
                    "path": "bonus",
                    "text": "+{% Lab Exp Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Lab Exp Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Scienscion",
                    "name": "Scienscion",
                    "path": "bonuses[]",
                    "text": "+20% Lab EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Sesame Salmon Muramajor",
                    "name": "Sesame Salmon Muramajor",
                    "path": "unlockDescription",
                    "text": "}x Lab EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "536",
                    "name": "Green Tube",
                    "path": "description",
                    "text": "Players to the left of you in Lab get +{% Lab EXP, including you.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "537",
                    "name": "Essence Transferral",
                    "path": "description",
                    "text": "{% of Lab EXP earned by this character is also given to your lowest Lab Lv player",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "538",
                    "name": "Upload Squared",
                    "path": "description",
                    "text": "+{% Lab EXP and Efficiency for this character only",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentEnhancementRepo",
                    "key": "536",
                    "name": "536",
                    "path": "description",
                    "text": "Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "536",
                    "name": "Green Tube",
                    "path": "detail.description",
                    "text": "Players to the left of you in Lab get +{% Lab EXP, including you.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "537",
                    "name": "Essence Transferral",
                    "path": "detail.description",
                    "text": "{% of Lab EXP earned by this character is also given to your lowest Lab Lv player",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "538",
                    "name": "Upload Squared",
                    "path": "detail.description",
                    "text": "+{% Lab EXP and Efficiency for this character only",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BUBONIC CONJUROR",
                    "name": "BUBONIC CONJUROR",
                    "path": "talents[].detail.description",
                    "text": "Players to the left of you in Lab get +{% Lab EXP, including you.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Lab Knowledge",
                    "name": "Lab Knowledge",
                    "path": "description",
                    "text": "+{% Lab EXP Gain for all players",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(24, <StatBonusModel>{
            "id": "line-width",
            "name": "Line Width in Lab",
            "group": "Laboratory",
            "keys": [
                "linepct",
                "pxline"
            ],
            "grants": [
                {
                    "repository": "BreedingArenaBonusRepo",
                    "key": "13",
                    "name": "13",
                    "path": "description",
                    "text": "+20% LINE WIDTH FOR ALL PLAYERS",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "Pet3",
                    "name": "Mallay",
                    "path": "shinyBonus.description",
                    "text": "+{% Line Width in Lab",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "83",
                    "name": "83",
                    "path": "bonus",
                    "text": "+{px Line Width (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G14",
                    "name": "Crystal Custard Card",
                    "path": "effect",
                    "text": "+{px Line Width (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Eel",
                    "name": "Eel",
                    "path": "bonusText",
                    "text": "+{% Line Width in Lab",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Pancakes",
                    "name": "Pancakes",
                    "path": "bonusText",
                    "text": "+{Px Line Width in Lab",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Wild Boar",
                    "name": "Wild Boar",
                    "path": "bonusText",
                    "text": "+{Px Line Width in Lab",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "LabChipRepo",
                    "key": "Conductive Motherboard",
                    "name": "Conductive Motherboard",
                    "path": "bonus",
                    "text": "+{% Line Width within Mainframe",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabJewelRepo",
                    "key": "Black Diamond Rhinestone",
                    "name": "Black Diamond Rhinestone",
                    "path": "effect",
                    "text": "All meals now give a 1.}x higher bonus! Go ahead and check it out at the Dinner Menu! @ Doesn't apply to the meal that gives Line Width bonus.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabJewelRepo",
                    "key": "Sapphire Rhombol",
                    "name": "Sapphire Rhombol",
                    "path": "effect",
                    "text": "Even if this jewel is off, all players within a 150px radius of this jewel, shown by the circle, have +25% Line Width. @ Also gives +}% Breeding EXP, but only when active.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG14",
                    "name": "Crystal Custard Card",
                    "path": "cardData.effect",
                    "text": "+{px Line Width (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "535",
                    "name": "Purple Tube",
                    "path": "description",
                    "text": "Players to the right of you in Lab get +{% Line Width, including you.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "535",
                    "name": "Purple Tube",
                    "path": "detail.description",
                    "text": "Players to the right of you in Lab get +{% Line Width, including you.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BUBONIC CONJUROR",
                    "name": "BUBONIC CONJUROR",
                    "path": "talents[].detail.description",
                    "text": "Players to the right of you in Lab get +{% Line Width, including you.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(25, <StatBonusModel>{
            "id": "sailing-speed",
            "name": "Sailing Speed",
            "group": "Sailing",
            "keys": [
                "sailspd",
                "sailing"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: BOATY BUBBLE",
                    "name": "BOATY BUBBLE",
                    "path": "description",
                    "text": "+{% Sailing Speed for all boats",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: OJ JOOCE",
                    "name": "OJ JOOCE",
                    "path": "description",
                    "text": "+{% Sailing Speed. If only there was a way to also lower the minimum sailing time... I'm sure you'll find it eventually...",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "24",
                    "name": "24",
                    "path": "description",
                    "text": "Boosts Sailing Captain EXP gain and Sailing Speed by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "87",
                    "name": "87",
                    "path": "bonus",
                    "text": "+{% Sailing Speed (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "92",
                    "name": "92",
                    "path": "bonus",
                    "text": "+{% Sailing Speed (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "H12",
                    "name": "Crawler Card",
                    "path": "effect",
                    "text": "+{% Sailing Speed (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "Z18",
                    "name": "Kattlekruk Card",
                    "path": "effect",
                    "text": "+{% Sailing Speed (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Popped Corn",
                    "name": "Popped Corn",
                    "path": "bonusText",
                    "text": "+{% Sailing Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Bagur",
                    "name": "Bagur",
                    "path": "blessingBonus",
                    "text": "+{% Sailing Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Goharut",
                    "name": "Goharut",
                    "path": "blessingBonus",
                    "text": "+{% Sailing Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "DivinityGodRepo",
                    "key": "Purrmep",
                    "name": "Purrmep",
                    "path": "passiveBonus",
                    "text": "+{% Boat Sailing speed and +{% Gaming Plant grow speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "MSA now gives +1% bonus Sailing Speed per 10 total Waves",
                    "name": "MSA Sailing",
                    "path": "description",
                    "text": "MSA now gives +1% bonus Sailing Speed per 10 total Waves",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "12:1",
                    "name": "12:1",
                    "path": "bonus",
                    "text": "+15% BOAT SAILING SPEED",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "10 AD Tablet",
                    "name": "10 AD Tablet",
                    "path": "bonus",
                    "text": "+{% Sailing Speed for every 10 items found after 500, as shown at The Slab. @ Total Bonus: +}% speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingCaptainBonusRepo",
                    "key": "0",
                    "name": "0",
                    "path": "bonus",
                    "text": "+{% Boat Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsH12",
                    "name": "Crawler Card",
                    "path": "cardData.effect",
                    "text": "+{% Sailing Speed (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsZ18",
                    "name": "Kattlekruk Card",
                    "path": "cardData.effect",
                    "text": "+{% Sailing Speed (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB43",
                    "name": "Sailboat Stamp",
                    "path": "bonus",
                    "text": "+{% Sailing Speed",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Skills Stamp:40",
                    "name": "Skills Stamp:40",
                    "path": "bonus",
                    "text": "SailSpd",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Sailing Speed",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Speedy Sailing",
                    "name": "Speedy Sailing",
                    "path": "description",
                    "text": "+{% Faster Sailing speed for all boats!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(26, <StatBonusModel>{
            "id": "artifact-chance",
            "name": "Artifact Find Chance",
            "group": "Sailing",
            "keys": [
                "artifactchance"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: TURTLE TISANE",
                    "name": "TURTLE TISANE",
                    "path": "description",
                    "text": "+{% Artifact find chance, Sigil SPD, Cooking SPD, and Construction Build rate. All MULTIPLICATIVE! A very special vial indeed...",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 32",
                    "name": "Bonus 32",
                    "path": "effect",
                    "text": "+{% Artifact Find",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 66",
                    "name": "Bonus 66",
                    "path": "effect",
                    "text": "+{% Artifact Find",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "20",
                    "name": "20",
                    "path": "description",
                    "text": "Boosts Artifact Find chance in Sailing by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "mamoth",
                    "name": "Mamooth",
                    "path": "shinyBonus.description",
                    "text": "+{% Higher Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "steak",
                    "name": "Tyson",
                    "path": "shinyBonus.description",
                    "text": "+{% Higher Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "w4b2",
                    "name": "Soda Can",
                    "path": "shinyBonus.description",
                    "text": "+{% Higher Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BribeRepo",
                    "key": "Artifact Pilfering",
                    "name": "Artifact Pilfering",
                    "path": "desc",
                    "text": "Boosts Artifact find chance by a pleasantly large +20%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7a7",
                    "name": "Litterfish",
                    "path": "desc",
                    "text": "1.25x Artifact Find chance (World 5 feature)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CompanionRepo",
                    "key": "w7b3b",
                    "name": "Glimbo",
                    "path": "desc",
                    "text": "1.60x Kills multi, and 2x Artifact Find Chance for Sailing!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "EventShopUpgradeRepo",
                    "key": "Noble Sluggo",
                    "name": "Noble Sluggo",
                    "path": "description",
                    "text": "Roams your dock, giving 1.50x Artifact Find chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ExoticMarketUpgradeRepo",
                    "key": "5 LEAF CLOVER",
                    "name": "5 LEAF CLOVER",
                    "path": "bonus",
                    "text": "}x Artifact Find Chance @ (Not Farming Related)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "FarmingStickerRepo",
                    "key": "Chocotastic Muffin Sticker",
                    "name": "Chocotastic Muffin Sticker",
                    "path": "description",
                    "text": "Increases Artifact Find Chance by a measly, almost imperceivable +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingPaletteRepo",
                    "key": "Bright Cyan",
                    "name": "Bright Cyan",
                    "path": "bonus",
                    "text": "}x Artifact Find chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingSuperbitRepo",
                    "key": "1.02x Artifact chance per Spelunk Discovery.          Total Bonus: {x",
                    "name": "Artifacto Discoveries",
                    "path": "description",
                    "text": "1.02x Artifact chance per Spelunk Discovery.          Total Bonus: {x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "HoleBuildingRepo",
                    "key": "Tune of Artifaction",
                    "name": "Tune of Artifaction",
                    "path": "description",
                    "text": "Gives you +10% Artifact Find Chance for every Power of 10 Natural Notes you have. @ Total Bonus: +{% Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "The Artifact Matrix",
                    "name": "The Artifact Matrix",
                    "path": "bonus",
                    "text": "Extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to Artifact Find Chance!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "The Endercaptain",
                    "name": "The Endercaptain",
                    "path": "bonus",
                    "text": "Adds the Endercaptain to Recruitment pool. They're very rare, and have a hidden account-wide +25% Loot Multi and Artifact Find.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JellyObstructionRepo",
                    "key": "19",
                    "name": "Sapphire Ring",
                    "path": "bonus",
                    "text": "}x artifact find chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabBonusRepo",
                    "key": "Artifact Attraction",
                    "name": "Artifact Attraction",
                    "path": "description",
                    "text": "Artifact find chance is 1.5x higher! If you've found all artifacts at max rarity, then this bonus changes to 1,000x artifact find chance!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRepo",
                    "key": "1",
                    "name": "Justice",
                    "path": "rewards[].description",
                    "text": "}x Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MonumentRewardRepo",
                    "key": "1:2",
                    "name": "1:2",
                    "path": "description",
                    "text": "}x Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "105",
                    "name": "Revival of the Undead Battalion",
                    "path": "bonus",
                    "text": "Your Sailing Boats turn into the Undead Battalion at LV 400+ These boats find 3x more Treasure, are 3x faster, and have 3x higher Artifact Find Chance!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "106",
                    "name": "The Maw",
                    "path": "bonus",
                    "text": "Unlocks a new island in Sailing, THE MAW! @ Also, }x Artifact Find Chance. You'll need it.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "ResearchGridBonusRepo",
                    "key": "109",
                    "name": "Transcendent Artifacts",
                    "path": "bonus",
                    "text": "Unlocks Transcendent Sailing Artifacts tier, and boosts Artifact Find Chance by a smol +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Fauxory Tusk",
                    "name": "Fauxory Tusk",
                    "path": "bonus",
                    "text": "+{% artifact find chance per sailing LV. @ Total Bonus: +}% artifact chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingCaptainBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "bonus",
                    "text": "+{% Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SneakingItemRepo",
                    "key": "NjTrP2",
                    "name": "Glowing Veil",
                    "path": "bonus",
                    "text": "}x Artifact Find Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Artifosho",
                    "name": "Artifosho",
                    "path": "bonuses[]",
                    "text": "+15% Artifact Find",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SummoningWinBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "description",
                    "text": "<x Artifact Find",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SushiRepo",
                    "key": "Cucumber Uramaki",
                    "name": "Cucumber Uramaki",
                    "path": "unlockDescription",
                    "text": "}x artifact find chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TomeEpilogueBonusRepo",
                    "key": "3",
                    "name": "3",
                    "path": "bonus",
                    "text": "}x Artifact Find",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(27, <StatBonusModel>{
            "id": "pet-damage",
            "name": "Pet Damage",
            "group": "Breeding",
            "keys": [
                "petdmg"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: ELECTROLYTE",
                    "name": "ELECTROLYTE",
                    "path": "description",
                    "text": "+{% Mob Team Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 30",
                    "name": "Bonus 30",
                    "path": "effect",
                    "text": "+{% Breed Mob DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingUpgradeRepo",
                    "key": "Blooming Axe",
                    "name": "Blooming Axe",
                    "path": "boostEffect",
                    "text": "+}% Mob Damage",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Croissant",
                    "name": "Croissant",
                    "path": "bonusText",
                    "text": "+{% Mob Fighting Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Wedding Cake",
                    "name": "Wedding Cake",
                    "path": "bonusText",
                    "text": "+{% Mob Fighting Damage",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "GamingPaletteRepo",
                    "key": "Lilac Purple",
                    "name": "Lilac Purple",
                    "path": "bonus",
                    "text": "}x Mob Damage in Breeding fights",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Power Bowower",
                    "name": "Power Bowower",
                    "path": "bonuses[]",
                    "text": "+30% Mob DMG for",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "370",
                    "name": "Arena Spirit",
                    "path": "description",
                    "text": "Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "370",
                    "name": "Arena Spirit",
                    "path": "detail.description",
                    "text": "Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEAST MASTER",
                    "name": "BEAST MASTER",
                    "path": "talents[].detail.description",
                    "text": "Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Pet Punchies",
                    "name": "Pet Punchies",
                    "path": "description",
                    "text": "+{% Mob Damage for all Mobs, so you can win Mob",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(28, <StatBonusModel>{
            "id": "shiny-pets",
            "name": "Shiny Pet Chance and Speed",
            "group": "Breeding",
            "keys": [],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: PETTING THE RIFT",
                    "name": "PETTING THE RIFT",
                    "path": "description",
                    "text": "+{% Shiny Mob Chance for every new Rift level you reach. Go find the Rift Ripper, above the Octodars in World 4.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "glass",
                    "name": "Quenchie",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Shiny Mob Lv Up Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "mushG",
                    "name": "Green Mushroom",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Shiny Mob Lv Up Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "plank",
                    "name": "Wode Board",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Shiny Mob Lv Up Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingPetRepo",
                    "key": "potatoB",
                    "name": "Crescent Spud",
                    "path": "shinyBonus.description",
                    "text": "+{% Faster Shiny Mob Lv Up Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingUpgradeRepo",
                    "key": "Failsafe Restitution Cloud",
                    "name": "Failsafe Restitution Cloud",
                    "path": "description",
                    "text": "Unlocks the 5th Breeding Multiplier, Failure. This increases every time you fail to get a new/shiny Mob, up to a max, and depletes when you succeed.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingUpgradeRepo",
                    "key": "Grand Martial of Shinytown",
                    "name": "Grand Martial of Shinytown",
                    "path": "description",
                    "text": "Boosts the rate at which Shiny Mobs level up from being in the fenceyard. This will help you rack up those 100+ Day requirements!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingUpgradeRepo",
                    "key": "Paint Bucket",
                    "name": "Paint Bucket",
                    "path": "description",
                    "text": "Unlocks Shiny Mob Breeding. Shiny Mobs come in 1 of 5 colours, and boost their Special Passive bonus when in the Fenceyard.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "JadeEmporiumUpgradeRepo",
                    "key": "Science Crayon",
                    "name": "Science Crayon",
                    "path": "bonus",
                    "text": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+7% Shiny Mob Lv Up Rate and Mob Breeding Rate' per Crop!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "LabJewelRepo",
                    "key": "Emerald Ulthurite",
                    "name": "Emerald Ulthurite",
                    "path": "effect",
                    "text": "Shiny Mobs in the Fenceyard level up their Passive Bonuses +}% faster",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SailingArtifactRepo",
                    "key": "Giants Eye",
                    "name": "Giants Eye",
                    "path": "bonus",
                    "text": "+{% Shiny Mob breed chance per day. Stacks until successfully breeding a shiny!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Breedabilli",
                    "name": "Breedabilli",
                    "path": "bonuses[]",
                    "text": "+15% Shiny Mob LV spd",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(29, <StatBonusModel>{
            "id": "breedability",
            "name": "Breedability",
            "group": "Breeding",
            "keys": [
                "breed"
            ],
            "grants": [
                {
                    "repository": "ArcadeBonusRepo",
                    "key": "Bonus 49",
                    "name": "Bonus 49",
                    "path": "effect",
                    "text": "+{% Breedability Rate",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingGeneRepo",
                    "key": "Breeder",
                    "name": "Breeder",
                    "path": "combatDescription",
                    "text": "When in Fence Yard, increases Breedability Multiplier of this Mob species",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingUpgradeRepo",
                    "key": "Breedability Mobs",
                    "name": "Breedability Mobs",
                    "path": "description",
                    "text": "Unlocks Breedability, which increases chance to breed new Mobs. Put a 'pink' Mobs in the Fenceyard to increase their multiplier.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Eggplant",
                    "name": "Eggplant",
                    "path": "bonusText",
                    "text": "+{% Mob Breedability Rate",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StarSignRepo",
                    "key": "Breedabilli",
                    "name": "Breedabilli",
                    "path": "bonuses[]",
                    "text": "+35% Breedable Spd",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "427",
                    "name": "Pumpin' Power",
                    "path": "description",
                    "text": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "427",
                    "name": "Pumpin' Power",
                    "path": "detail.description",
                    "text": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "WIND WALKER",
                    "name": "WIND WALKER",
                    "path": "talents[].detail.description",
                    "text": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(30, <StatBonusModel>{
            "id": "new-pet-odds",
            "name": "New Pet Chance",
            "group": "Breeding",
            "keys": [
                "npet",
                "newpet"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: DONUT DRINK",
                    "name": "DONUT DRINK",
                    "path": "description",
                    "text": "+{% Chance to breed a new pet. Multiplicative, so +5% here would change a 1 in 100 to 1 in 95 chance.",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Chocala Truffle",
                    "name": "Chocala Truffle",
                    "path": "bonusText",
                    "text": "+{% New Mob Breed Odds",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Donut",
                    "name": "Donut",
                    "path": "bonusText",
                    "text": "+{% New Mob Breed Odds",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Frenk Fries",
                    "name": "Frenk Fries",
                    "path": "bonusText",
                    "text": "+{% New Mob Breed Odds",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Pizza",
                    "name": "Pizza",
                    "path": "bonusText",
                    "text": "+{% New Mob Breed Odds",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB41",
                    "name": "Egg Stamp",
                    "path": "bonus",
                    "text": "+{% New Mob Chance",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Skills Stamp:38",
                    "name": "Skills Stamp:38",
                    "path": "bonus",
                    "text": "NewPet",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(31, <StatBonusModel>{
            "id": "breeding-exp",
            "name": "Breeding EXP",
            "group": "Breeding",
            "keys": [
                "brexp"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: CAPACHINO",
                    "name": "CAPACHINO",
                    "path": "description",
                    "text": "+{% Breeding EXP gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BallotBonusRepo",
                    "key": "16",
                    "name": "16",
                    "path": "description",
                    "text": "Speeds up Egg Incubation time and Breeding EXP gain by +{%",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "BreedingUpgradeRepo",
                    "key": "No Upgrade Selected",
                    "name": "No Upgrade Selected",
                    "path": "description",
                    "text": "TAP AN UPGRADE ABOVE! Also, as a reward for reading this, I'll let you know that upgrading this 'nothing' bonus actually boosts breeding exp gain 1% per LV lmao",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "76",
                    "name": "76",
                    "path": "bonus",
                    "text": "+{% Breeding EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "G2",
                    "name": "TV Card",
                    "path": "effect",
                    "text": "+{% Breeding EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CookingMealRepo",
                    "key": "Spaghetti",
                    "name": "Spaghetti",
                    "path": "bonusText",
                    "text": "+{% Breeding EXP",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "LabJewelRepo",
                    "key": "Sapphire Rhombol",
                    "name": "Sapphire Rhombol",
                    "path": "effect",
                    "text": "Even if this jewel is off, all players within a 150px radius of this jewel, shown by the circle, have +25% Line Width. @ Also gives +}% Breeding EXP, but only when active.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "RiftSkillMasteryRepo",
                    "key": "10:0",
                    "name": "10:0",
                    "path": "bonus",
                    "text": "+25% BREEDING EXP GAIN",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsG2",
                    "name": "TV Card",
                    "path": "cardData.effect",
                    "text": "+{% Breeding EXP (Passive)",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "EquipmentStatues22",
                    "name": "Egg Statue",
                    "path": "bonus",
                    "text": "%Breeding Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB40",
                    "name": "Nest Eggs Stamp",
                    "path": "bonus",
                    "text": "+{% Breeding EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Breeding EXP Gain",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "StatueRepo",
                    "key": "21",
                    "name": "Egg",
                    "path": "effect",
                    "text": "%@Breeding Exp",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "372",
                    "name": "Shining Beacon Of Egg",
                    "path": "description",
                    "text": "+{% Breeding EXP gain, no matter which player you hatch eggs on!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "372",
                    "name": "Shining Beacon Of Egg",
                    "path": "detail.description",
                    "text": "+{% Breeding EXP gain, no matter which player you hatch eggs on!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "BEAST MASTER",
                    "name": "BEAST MASTER",
                    "path": "talents[].detail.description",
                    "text": "+{% Breeding EXP gain, no matter which player you hatch eggs on!",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "VaultUpgradeRepo",
                    "key": "Breeding Knowledge",
                    "name": "Breeding Knowledge",
                    "path": "description",
                    "text": "+{% Breeding EXP Gain.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        }),
        new StatBonusBase(32, <StatBonusModel>{
            "id": "shiny-critter",
            "name": "Shiny Critter Chance",
            "group": "Trapping",
            "keys": [
                "shinychance"
            ],
            "grants": [
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: CUZ I CATCH EM ALL",
                    "name": "CUZ I CATCH EM ALL",
                    "path": "description",
                    "text": "{x more likely to catch shiny critters when opening a trap.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: FUR REFRESHER",
                    "name": "FUR REFRESHER",
                    "path": "description",
                    "text": "+{% higher Shiny Critter chance. This is a multiplier, so +1% from this vial means 1.01x, so 5% shiny chance would go to 5.05%.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "AlchemyBubbleRepo",
                    "key": "Vials: ORANGE MALT",
                    "name": "ORANGE MALT",
                    "path": "description",
                    "text": "+{% higher Shiny Critter chance. This stacks with the shiny chance from the Fur Refresher vial. You see, they have the same shaped vial.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardBonusRepo",
                    "key": "53",
                    "name": "53",
                    "path": "bonus",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "D19",
                    "name": "Froge Card",
                    "path": "effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F19",
                    "name": "Blobfish Card",
                    "path": "effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F4",
                    "name": "Mousey Card",
                    "path": "effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F47",
                    "name": "Tuttle Card",
                    "path": "effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "CardRepo",
                    "key": "F6",
                    "name": "Pingy Card",
                    "path": "effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "MeritocracyBonusRepo",
                    "key": "4",
                    "name": "4",
                    "path": "description",
                    "text": "Multiplies how many Shiny Critters you get from Trapping by }x",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "OrionFeatherRepo",
                    "key": "Bonus Catching",
                    "name": "Bonus Catching",
                    "path": "bonus2",
                    "text": "+?% chance for extra shiny catches",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "PoppyUpgradeRepo",
                    "key": "22",
                    "name": "Bonus Catching",
                    "path": "description",
                    "text": "+?% chance for extra shiny catches",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsD19",
                    "name": "Froge Card",
                    "path": "cardData.effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF19",
                    "name": "Blobfish Card",
                    "path": "cardData.effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF4",
                    "name": "Mousey Card",
                    "path": "cardData.effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF47",
                    "name": "Tuttle Card",
                    "path": "cardData.effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "CardsF6",
                    "name": "Pingy Card",
                    "path": "cardData.effect",
                    "text": "+{% Shiny Critter Chance",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB26",
                    "name": "Purp Froge Stamp",
                    "path": "bonus",
                    "text": "+{% Shiny Catch rate, multiplier",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "SpecificItemRepo",
                    "key": "StampB28",
                    "name": "Shiny Crab Stamp",
                    "path": "bonus",
                    "text": "+{% Shiny Catch rate, multiplier",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampBonusIndexRepo",
                    "key": "Skills Stamp:25",
                    "name": "Skills Stamp:25",
                    "path": "bonus",
                    "text": "ShinyChance",
                    "route": BonusRouteEnum.Key,
                    "confidence": 0.7
                },
                {
                    "repository": "StampDescriptionRepo",
                    "key": "Skills Stamp",
                    "name": "Skills Stamp",
                    "path": "descriptions[]",
                    "text": "+{% Shiny Catch rate, multiplier",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentDetailRepo",
                    "key": "313",
                    "name": "Reflective Eyesight",
                    "path": "description",
                    "text": "{x Shiny Critter chance. Triggers again every 10 Trapping LVs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentRepo",
                    "key": "313",
                    "name": "Reflective Eyesight",
                    "path": "detail.description",
                    "text": "{x Shiny Critter chance. Triggers again every 10 Trapping LVs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "TalentTreeRepo",
                    "key": "HUNTER",
                    "name": "HUNTER",
                    "path": "talents[].detail.description",
                    "text": "{x Shiny Critter chance. Triggers again every 10 Trapping LVs",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                },
                {
                    "repository": "WorshipPrayerRepo",
                    "key": "Shiny Snitch",
                    "name": "Shiny Snitch",
                    "path": "bonus",
                    "text": "Shiny Critters drop in bundles of { instead of 1.",
                    "route": BonusRouteEnum.Phrase,
                    "confidence": 0.7
                }
            ]
        })    
]
}
