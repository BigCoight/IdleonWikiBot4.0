import { GameText } from '../model/gameText';
import { ResourceFundBonusLineModel } from '../model/resourceFundBonusLineModel';

export class ResourceFundBonusLineBase { constructor(public index: number, public data: ResourceFundBonusLineModel) { } }



export const initResourceFundBonusLineRepo = () => {
    return [    
        new ResourceFundBonusLineBase(0, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 0,
            "text": new GameText("+{ Base Mining Efficiency"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(1, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 1,
            "text": new GameText("+{% Mining Efficiency"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(2, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 2,
            "text": new GameText("+}x Mining Efficiency"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(3, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 3,
            "text": new GameText("+{ Carry Capacity for Ores"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(4, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 4,
            "text": new GameText("+{% Forge Speed"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(5, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 5,
            "text": new GameText("+{ Forge Capacity"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(6, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 6,
            "text": new GameText("+{% Mining EXP Gain"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(7, <ResourceFundBonusLineModel>{
            "fund": 0,
            "line": 7,
            "text": new GameText("+{% Mining AFK Gains Rate"),
            "skill": new GameText("Mining")
        }),
        new ResourceFundBonusLineBase(8, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 0,
            "text": new GameText("+{ Base Choppin Efficiency"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(9, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 1,
            "text": new GameText("+{% Choppin Efficiency"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(10, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 2,
            "text": new GameText("+}x Choppin Efficiency"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(11, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 3,
            "text": new GameText("+{ Carry Capacity for Logs"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(12, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 4,
            "text": new GameText("+{% Filler"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(13, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 5,
            "text": new GameText("+{ Filler"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(14, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 6,
            "text": new GameText("+{% Choppin EXP Gain"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(15, <ResourceFundBonusLineModel>{
            "fund": 1,
            "line": 7,
            "text": new GameText("+{% Choppin AFK Gains Rate"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(16, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 0,
            "text": new GameText("+{ Base Fishing Efficiency"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(17, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 1,
            "text": new GameText("+{% Fishing Efficiency"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(18, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 2,
            "text": new GameText("}x Fishing Efficiency"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(19, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 3,
            "text": new GameText("+{ Carry Capacity for Fish"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(20, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 4,
            "text": new GameText("+{% Filler"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(21, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 5,
            "text": new GameText("+{ Filler"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(22, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 6,
            "text": new GameText("+{% Fishing EXP Gain"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(23, <ResourceFundBonusLineModel>{
            "fund": 2,
            "line": 7,
            "text": new GameText("+{% Fishing AFK Gains Rate"),
            "skill": new GameText("Fishing")
        }),
        new ResourceFundBonusLineBase(24, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 0,
            "text": new GameText("+{ Base Catching Efficiency"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(25, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 1,
            "text": new GameText("+{% Catching Efficiency"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(26, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 2,
            "text": new GameText("}x Catching Efficiency"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(27, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 3,
            "text": new GameText("+{ Carry Capacity for Bugs"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(28, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 4,
            "text": new GameText("+{% Filler"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(29, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 5,
            "text": new GameText("+{ Filler"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(30, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 6,
            "text": new GameText("+{% Catching EXP Gain"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(31, <ResourceFundBonusLineModel>{
            "fund": 3,
            "line": 7,
            "text": new GameText("+{% Catching AFK Gains Rate"),
            "skill": new GameText("Catching")
        }),
        new ResourceFundBonusLineBase(32, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 0,
            "text": new GameText("+{ Base Damage"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(33, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 1,
            "text": new GameText("+{% Total Damage"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(34, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 2,
            "text": new GameText("+{% Coins from Mobs"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(35, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 3,
            "text": new GameText("+{% Class EXP Gain"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(36, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 4,
            "text": new GameText("+{% Drop Rate"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(37, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 5,
            "text": new GameText("+{ Carry Cap for Mats"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(38, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 6,
            "text": new GameText("+{% Filler"),
            "skill": undefined
        }),
        new ResourceFundBonusLineBase(39, <ResourceFundBonusLineModel>{
            "fund": 4,
            "line": 7,
            "text": new GameText("+{% Filler"),
            "skill": undefined
        })    
]
}
