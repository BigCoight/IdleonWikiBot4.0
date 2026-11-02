import { FarmingStickerModel } from '../model/farmingStickerModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class FarmingStickerBase { constructor(public index: number, public data: FarmingStickerModel) { } }



export const initFarmingStickerRepo = () => {
    return [    
        new FarmingStickerBase(0, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 0,
            "name": new GameText("Mega_Mongo_Sticker"),
            "description": new GameText("Multiplies_Class_EXP_gain_for_all_of_your_players_by_a_staggering_}x"),
            "valuePerSticker": 10,
            "seed": new GameText("BASIC")
        }),
        new FarmingStickerBase(1, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 1,
            "name": new GameText("Laissez_Maize_Sticker"),
            "description": new GameText("Boosts_your_Research_EXP_gain_rate_by_approximately_+{%"),
            "valuePerSticker": 5,
            "seed": new GameText("EARTHY")
        }),
        new FarmingStickerBase(2, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "name": new GameText("Chocotastic_Muffin_Sticker"),
            "description": new GameText("Increases_Artifact_Find_Chance_by_a_measly,_almost_imperceivable_+{%"),
            "valuePerSticker": 15,
            "seed": new GameText("BULBO")
        }),
        new FarmingStickerBase(3, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 250,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "name": new GameText("UWU_Kawaii_Rice_Sticker"),
            "description": new GameText("Multiplies_your_Bits_Gained_in_Gaming_by_a_whopping_}x"),
            "valuePerSticker": 250,
            "seed": new GameText("SUSHI")
        }),
        new FarmingStickerBase(4, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 4,
            "name": new GameText("Sporrious_Stalk_Sticker"),
            "description": new GameText("Boost_Crop_Evolution_chance_by_what_some_consider_a_lot,_that_being_}x"),
            "valuePerSticker": 40,
            "seed": new GameText("MUSHIE")
        }),
        new FarmingStickerBase(5, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 5,
            "name": new GameText("Glassical_Bananical_Sticker"),
            "description": new GameText("Multiplies_Megacrop_growth_chance,_AKA_your_Sticker_Find_chance,_by_}x"),
            "valuePerSticker": 30,
            "seed": new GameText("GLASSY")
        }),
        new FarmingStickerBase(6, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 60,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 6,
            "name": new GameText("Threepeat_Champ_Sticker"),
            "description": new GameText("Multiplies_Spelunking_POW_by_}x_in_an_effort_to_help_you_defeat_Lore_bosses!"),
            "valuePerSticker": 60,
            "seed": new GameText("MEDAL")
        }),
        new FarmingStickerBase(7, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 7,
            "name": new GameText("Nonexistent_Sticker"),
            "description": new GameText("Exclusive_access_to_secret_areas_that_only_cool_people_are_in"),
            "valuePerSticker": 1,
            "seed": undefined
        }),
        new FarmingStickerBase(8, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 8,
            "name": new GameText("Nonexistent_Sticker"),
            "description": new GameText("Unlimited_Tradeable_pets"),
            "valuePerSticker": 1,
            "seed": undefined
        }),
        new FarmingStickerBase(9, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 9,
            "name": new GameText("Nonexistent_Sticker"),
            "description": new GameText("Infinite_Gems"),
            "valuePerSticker": 1,
            "seed": undefined
        }),
        new FarmingStickerBase(10, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 10,
            "name": new GameText("Nonexistent_Sticker"),
            "description": new GameText("200%_Character_Size"),
            "valuePerSticker": 1,
            "seed": undefined
        }),
        new FarmingStickerBase(11, <FarmingStickerModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 11,
            "name": new GameText("Nonexistent_Sticker"),
            "description": new GameText("Complete_ownership_of_all_players'_storage_chests"),
            "valuePerSticker": 1,
            "seed": undefined
        })    
]
}
