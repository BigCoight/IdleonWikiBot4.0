import { GameText } from '../model/gameText';
import { ResourceFundBonusLineModel } from '../model/resourceFundBonusLineModel';

export class ResourceFundBonusLineBase { constructor(public index: number, public data: ResourceFundBonusLineModel) { } }



export const initResourceFundBonusLineRepo = () => {
    return [    
        new ResourceFundBonusLineBase(0, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 0,
            "text": new GameText("+{_Base_Mining_Efficiency"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(1, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 1,
            "text": new GameText("+{%_Mining_Efficiency"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(2, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 2,
            "text": new GameText("+}x_Mining_Efficiency"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(3, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 3,
            "text": new GameText("+{_Carry_Capacity_for_Ores"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(4, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 4,
            "text": new GameText("+{%_Forge_Speed"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(5, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 5,
            "text": new GameText("+{_Forge_Capacity"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(6, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 6,
            "text": new GameText("+{%_Mining_EXP_Gain"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(7, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 7,
            "text": new GameText("+{%_Mining_AFK_Gains_Rate"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(8, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 0,
            "text": new GameText("+{_Base_Choppin_Efficiency"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(9, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 1,
            "text": new GameText("+{%_Choppin_Efficiency"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(10, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 2,
            "text": new GameText("+}x_Choppin_Efficiency"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(11, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 3,
            "text": new GameText("+{_Carry_Capacity_for_Logs"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(12, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 4,
            "text": new GameText("+{%_Filler"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(13, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 5,
            "text": new GameText("+{_Filler"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(14, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 6,
            "text": new GameText("+{%_Choppin_EXP_Gain"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(15, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 7,
            "text": new GameText("+{%_Choppin_AFK_Gains_Rate"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(16, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 0,
            "text": new GameText("+{_Base_Fishing_Efficiency"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(17, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 1,
            "text": new GameText("+{%_Fishing_Efficiency"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(18, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 2,
            "text": new GameText("}x_Fishing_Efficiency"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(19, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 3,
            "text": new GameText("+{_Carry_Capacity_for_Fish"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(20, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 4,
            "text": new GameText("+{%_Filler"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(21, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 5,
            "text": new GameText("+{_Filler"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(22, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 6,
            "text": new GameText("+{%_Fishing_EXP_Gain"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(23, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 7,
            "text": new GameText("+{%_Fishing_AFK_Gains_Rate"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(24, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 0,
            "text": new GameText("+{_Base_Catching_Efficiency"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(25, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 1,
            "text": new GameText("+{%_Catching_Efficiency"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(26, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 2,
            "text": new GameText("}x_Catching_Efficiency"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(27, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 3,
            "text": new GameText("+{_Carry_Capacity_for_Bugs"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(28, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 4,
            "text": new GameText("+{%_Filler"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(29, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 5,
            "text": new GameText("+{_Filler"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(30, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 6,
            "text": new GameText("+{%_Catching_EXP_Gain"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(31, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 7,
            "text": new GameText("+{%_Catching_AFK_Gains_Rate"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(32, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 0,
            "text": new GameText("+{_Base_Damage"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(33, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 1,
            "text": new GameText("+{%_Total_Damage"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(34, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 2,
            "text": new GameText("+{%_Coins_from_Mobs"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(35, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 3,
            "text": new GameText("+{%_Class_EXP_Gain"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(36, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 4,
            "text": new GameText("+{%_Drop_Rate"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(37, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 5,
            "text": new GameText("+{_Carry_Cap_for_Mats"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(38, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 6,
            "text": new GameText("+{%_Filler"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(39, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 7,
            "text": new GameText("+{%_Filler"),
            "skill": undefined
        })    
]
}
