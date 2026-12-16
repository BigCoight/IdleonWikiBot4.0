import { DailyGiftSetModel } from '../model/dailyGiftSetModel';
import { GameText } from '../model/gameText';
import { GiftSetBonusModel } from '../model/giftSetBonusModel';

export class DailyGiftSetBase { constructor(public index: number, public data: DailyGiftSetModel) { } }



export const initDailyGiftSetRepo = () => {
    return [    
        new DailyGiftSetBase(0, <DailyGiftSetModel>{
            "set": 0,
            "topPlushie": new GameText("Plushie4"),
            "nametag": "EquipmentNametag45",
            "cape": "EquipmentCape24",
            "hat": "EquipmentHats152",
            "plushie3": new GameText("Plushie3"),
            "plushie2": new GameText("Plushie2"),
            "plushie1": new GameText("Plushie1"),
            "plushie0": new GameText("Plushie0"),
            "misc": new GameText("Misc"),
            "bonus0": {
                "stat": new GameText("Mining_Efficiency"),
                "kind": "pct"
            },
            "bonus1": {
                "stat": new GameText("Mining_EXP_Gain"),
                "kind": "multi"
            },
            "bonus2": {
                "stat": new GameText("Ore_Carry_Cap"),
                "kind": "base"
            },
            "bonus3": {
                "stat": new GameText("Mining_AFK_Rate"),
                "kind": "pct"
            },
            "colourStep0": 1000,
            "colourStep1": 500,
            "colourStep2": 100,
            "colourStep3": 25
        }),
        new DailyGiftSetBase(1, <DailyGiftSetModel>{
            "set": 1,
            "topPlushie": new GameText("Plushie4"),
            "nametag": "EquipmentNametag16",
            "cape": "EquipmentCape14",
            "hat": "EquipmentHats147",
            "plushie3": new GameText("Plushie3"),
            "plushie2": new GameText("Plushie2"),
            "plushie1": new GameText("Plushie1"),
            "plushie0": new GameText("Plushie0"),
            "misc": new GameText("Misc"),
            "bonus0": {
                "stat": new GameText("Choppin_Efficiency"),
                "kind": "pct"
            },
            "bonus1": {
                "stat": new GameText("Choppin_EXP_Gain"),
                "kind": "multi"
            },
            "bonus2": {
                "stat": new GameText("Log_Carry_Capacity"),
                "kind": "base"
            },
            "bonus3": {
                "stat": new GameText("AFK_Gains_Rate"),
                "kind": "pct"
            },
            "colourStep0": 1000,
            "colourStep1": 500,
            "colourStep2": 100,
            "colourStep3": 10
        })    
]
}
