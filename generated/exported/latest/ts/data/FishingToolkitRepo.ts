import { FishingToolkitModel } from '../model/fishingToolkitModel';
import { GameText } from '../model/gameText';

export class FishingToolkitBase { constructor(public id: string, public data: FishingToolkitModel) { } }



export const initFishingToolkitRepo = () => {
    return [    
        new FishingToolkitBase("Weight0", <FishingToolkitModel>{
            "name": new GameText("Fly"),
            "depth1": 2,
            "depth2": 1,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 0,
            "fishingPower": 0,
            "displayName": undefined
        }),
        new FishingToolkitBase("Weight1", <FishingToolkitModel>{
            "name": new GameText("Wormie"),
            "depth1": 0,
            "depth2": 15,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 5,
            "fishingSpeed": 0,
            "fishingPower": 0,
            "displayName": new GameText("Wormie_Weight")
        }),
        new FishingToolkitBase("Weight2", <FishingToolkitModel>{
            "name": new GameText("Iron_Hook"),
            "depth1": 3,
            "depth2": 2,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 3,
            "fishingPower": 1,
            "displayName": new GameText("Iron_Hook")
        }),
        new FishingToolkitBase("Weight3", <FishingToolkitModel>{
            "name": new GameText("Basic_Bobber"),
            "depth1": 0,
            "depth2": 3,
            "depth3": 3,
            "depth4": 0,
            "fishingExp": 4,
            "fishingSpeed": 4,
            "fishingPower": 1,
            "displayName": new GameText("Basic_Bobber")
        }),
        new FishingToolkitBase("Weight4", <FishingToolkitModel>{
            "name": new GameText("Dualhook_Prongs"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 4,
            "depth4": 4,
            "fishingExp": 0,
            "fishingSpeed": 8,
            "fishingPower": 3,
            "displayName": new GameText("Dualhook_Prongs")
        }),
        new FishingToolkitBase("Weight5", <FishingToolkitModel>{
            "name": new GameText("Pound_of_Steel"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 30,
            "fishingExp": 2,
            "fishingSpeed": 2,
            "fishingPower": 0,
            "displayName": new GameText("One_Pound_of|Steel")
        }),
        new FishingToolkitBase("Weight6", <FishingToolkitModel>{
            "name": new GameText("Pound_of_Feathers"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 35,
            "depth4": 10,
            "fishingExp": 0,
            "fishingSpeed": 5,
            "fishingPower": 0,
            "displayName": new GameText("One_Pound_of|Feathers")
        }),
        new FishingToolkitBase("Weight7", <FishingToolkitModel>{
            "name": new GameText("Massless_Unit"),
            "depth1": 20,
            "depth2": 0,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 10,
            "fishingSpeed": 0,
            "fishingPower": 0,
            "displayName": new GameText("Massless_Unit_for|Physics_Questions")
        }),
        new FishingToolkitBase("Weight8", <FishingToolkitModel>{
            "name": new GameText("Literal_Elephant"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 20,
            "depth4": 60,
            "fishingExp": 0,
            "fishingSpeed": 0,
            "fishingPower": 6,
            "displayName": new GameText("Literal_Elephant")
        }),
        new FishingToolkitBase("Weight9", <FishingToolkitModel>{
            "name": new GameText("Valve_Circles"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 40,
            "fishingExp": 5,
            "fishingSpeed": 10,
            "fishingPower": 5,
            "displayName": new GameText("Valve_Patented|Circle_Thingies")
        }),
        new FishingToolkitBase("Weight10", <FishingToolkitModel>{
            "name": new GameText("Dynamite"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 10,
            "depth4": 20,
            "fishingExp": 0,
            "fishingSpeed": 0,
            "fishingPower": 2,
            "displayName": new GameText("Dynamite")
        }),
        new FishingToolkitBase("Weight11", <FishingToolkitModel>{
            "name": new GameText("Not_Dynamite"),
            "depth1": 12,
            "depth2": 12,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 0,
            "fishingPower": 4,
            "displayName": new GameText("Not_Dynamite")
        }),
        new FishingToolkitBase("Weight12", <FishingToolkitModel>{
            "name": new GameText("Triple_Threat"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 6,
            "fishingSpeed": 6,
            "fishingPower": 6,
            "displayName": new GameText("Triple_Threat")
        }),
        new FishingToolkitBase("Weight13", <FishingToolkitModel>{
            "name": new GameText("Crash_Box"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 11,
            "fishingExp": 0,
            "fishingSpeed": 12,
            "fishingPower": 5,
            "displayName": new GameText("Crash_Box")
        }),
        new FishingToolkitBase("Weight14", <FishingToolkitModel>{
            "name": new GameText("Fat_Albert"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 10,
            "fishingSpeed": 0,
            "fishingPower": 19,
            "displayName": new GameText("Fat_Albert")
        }),
        new FishingToolkitBase("Line0", <FishingToolkitModel>{
            "name": new GameText("Fishing_Twine"),
            "depth1": 0,
            "depth2": 3,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 0,
            "fishingPower": 0,
            "displayName": undefined
        }),
        new FishingToolkitBase("Line1", <FishingToolkitModel>{
            "name": new GameText("Copper_Twine"),
            "depth1": 0,
            "depth2": 3,
            "depth3": 5,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 3,
            "fishingPower": 0,
            "displayName": new GameText("Copper_Twine")
        }),
        new FishingToolkitBase("Line2", <FishingToolkitModel>{
            "name": new GameText("Silver_Twine"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 20,
            "depth4": 0,
            "fishingExp": 15,
            "fishingSpeed": 0,
            "fishingPower": 0,
            "displayName": new GameText("Silver_Twine")
        }),
        new FishingToolkitBase("Line3", <FishingToolkitModel>{
            "name": new GameText("Gold_Twine"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 8,
            "depth4": 20,
            "fishingExp": 22,
            "fishingSpeed": 6,
            "fishingPower": 2,
            "displayName": new GameText("Gold_Twine")
        }),
        new FishingToolkitBase("Line4", <FishingToolkitModel>{
            "name": new GameText("Platinum_Twine"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 30,
            "depth4": 30,
            "fishingExp": 35,
            "fishingSpeed": 12,
            "fishingPower": 5,
            "displayName": new GameText("Platinum_Twine")
        }),
        new FishingToolkitBase("Line5", <FishingToolkitModel>{
            "name": new GameText("Leafy_Vines"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 10,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 0,
            "fishingPower": 2,
            "displayName": new GameText("Leafy_Vines")
        }),
        new FishingToolkitBase("Line6", <FishingToolkitModel>{
            "name": new GameText("Fun_Flags"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 8,
            "depth4": 8,
            "fishingExp": 0,
            "fishingSpeed": 1,
            "fishingPower": 3,
            "displayName": new GameText("Fun_Flags")
        }),
        new FishingToolkitBase("Line7", <FishingToolkitModel>{
            "name": new GameText("Electrical_Wire"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 5,
            "depth4": 20,
            "fishingExp": 0,
            "fishingSpeed": 2,
            "fishingPower": 5,
            "displayName": new GameText("Electrical_Wiring")
        }),
        new FishingToolkitBase("Line8", <FishingToolkitModel>{
            "name": new GameText("Wiener_Links"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 17,
            "depth4": 5,
            "fishingExp": 0,
            "fishingSpeed": 3,
            "fishingPower": 10,
            "displayName": new GameText("Wiener_Links")
        }),
        new FishingToolkitBase("Line9", <FishingToolkitModel>{
            "name": new GameText("Zeus_Gon_Fishin"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 30,
            "fishingExp": 0,
            "fishingSpeed": 5,
            "fishingPower": 20,
            "displayName": new GameText("Zeus_Gon_Fishin")
        }),
        new FishingToolkitBase("Line10", <FishingToolkitModel>{
            "name": new GameText("Needledrop"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 5,
            "depth4": 10,
            "fishingExp": 5,
            "fishingSpeed": 0,
            "fishingPower": 0,
            "displayName": new GameText("Needledrop")
        }),
        new FishingToolkitBase("Line11", <FishingToolkitModel>{
            "name": new GameText("Spoons_Lol"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 15,
            "fishingExp": 9,
            "fishingSpeed": 2,
            "fishingPower": 1,
            "displayName": new GameText("Scripticus|Spoons")
        }),
        new FishingToolkitBase("Line12", <FishingToolkitModel>{
            "name": new GameText("Its_a_Boy"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 0,
            "fishingSpeed": 15,
            "fishingPower": 5,
            "displayName": new GameText("Its_a_Boy|Celebration")
        }),
        new FishingToolkitBase("Line13", <FishingToolkitModel>{
            "name": new GameText("Its_a_Girl"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 15,
            "fishingSpeed": 5,
            "fishingPower": 0,
            "displayName": new GameText("Its_a_Girl|Celebration")
        }),
        new FishingToolkitBase("Line14", <FishingToolkitModel>{
            "name": new GameText("Its_Alright"),
            "depth1": 0,
            "depth2": 0,
            "depth3": 0,
            "depth4": 0,
            "fishingExp": 8,
            "fishingSpeed": 8,
            "fishingPower": 8,
            "displayName": new GameText("Its_Alright|Celebration")
        })    
]
}
