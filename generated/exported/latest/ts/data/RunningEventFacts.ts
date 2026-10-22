import { EventEpochModel } from '../model/eventEpochModel';
import { EventJackpotPityStartModel } from '../model/eventJackpotPityStartModel';
import { RunningEventModel } from '../model/runningEventModel';

export class RunningEventBase { constructor(public index: number, public data: RunningEventModel) { } }



export const initRunningEventFacts = () => {
    return [    
        new RunningEventBase(0, <RunningEventModel>{
            "key": "running",
            "serverKeys": [
                "SpoopyYes"
            ],
            "epochs": [
                {
                    "epoch": 1794211200000,
                    "test": "17942112e5>c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[10])"
                },
                {
                    "epoch": 1794211200000,
                    "test": "c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[10])<17942112e5+864e5*Math.max(0,u.getServerVarLoad(\"EventTimerBypass\"))"
                }
            ],
            "names": {
                "Event_EndedSentence": "Event_ends_Nov_9th",
                "Event_EndedSentence2": "Event_ends_Nov_9th",
                "Event_NPCtype": "Falloween_Pumpkin",
                "Event_CritterTown": "Critter5",
                "Event_Game_Name": "The_Wheel",
                "Event_BoxDrop": "Quest79",
                "Event_BigPetName": "Pipsqueak",
                "Event_BoxDropNAME": "Treats",
                "Event_InProgSentence": "Get_Event_Points_by_spinning_the_Wheel!_Collect_50_Treats",
                "Event_SpectacularPetType": "173",
                "Event_SpectacularPetCost": "390"
            },
            "pityStarts": [
                {
                    "value": 54,
                    "setIn": "ActorEvents_266._customBlock_OnPlayStart4"
                }
            ],
            "pityCountsDownIn": [
                "ActorEvents_670._event_OwlEvent"
            ]
        })    
]
}
