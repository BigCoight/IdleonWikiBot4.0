import { EventEpochModel } from '../model/eventEpochModel';
import { EventJackpotPityStartModel } from '../model/eventJackpotPityStartModel';
import { RunningEventModel } from '../model/runningEventModel';

export class RunningEventBase { constructor(public index: number, public data: RunningEventModel) { } }



export const initRunningEventFacts = () => {
    return [    
        new RunningEventBase(0, <RunningEventModel>{
            "key": "running",
            "serverKeys": [
                "CropFun"
            ],
            "epochs": [
                {
                    "epoch": 1789974000000,
                    "test": "1789974e6>c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[10])"
                },
                {
                    "epoch": 1789974000000,
                    "test": "c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[10])<1789974e6+864e5*Math.max(0,u.getServerVarLoad(\"EventTimerBypass\"))"
                }
            ],
            "names": {
                "Event_EndedSentence": "Event_ends_Sept_14th",
                "Event_EndedSentence2": "Event_ends_Sept_14th",
                "Event_Game_Name": "Singed_Cards",
                "Event_BoxDrop": "Quest109",
                "Event_BigPetName": "Verminous",
                "Event_BoxDropNAME": "Baskets",
                "Event_InProgSentence": "Get_Event_Points_by_playing_High_Low!_Collect_50_Baskets",
                "Event_SpectacularPetType": "174",
                "Event_SpectacularPetCost": "375"
            },
            "pityStarts": [
                {
                    "value": 59,
                    "setIn": "ActorEvents_266._customBlock_OnPlayStart4"
                }
            ],
            "pityCountsDownIn": [
                "ActorEvents_670._event_OwlEvent"
            ]
        })    
]
}
