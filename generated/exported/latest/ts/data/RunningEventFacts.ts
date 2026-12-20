import { EventEpochModel } from '../model/eventEpochModel';
import { EventJackpotPityStartModel } from '../model/eventJackpotPityStartModel';
import { RunningEventModel } from '../model/runningEventModel';

export class RunningEventBase { constructor(public index: number, public data: RunningEventModel) { } }



export const initRunningEventFacts = () => {
    return [    
        new RunningEventBase(0, <RunningEventModel>{
            "key": "running",
            "serverKeys": [
                "Snowgoog"
            ],
            "epochs": [
                {
                    "epoch": 1799654400000,
                    "test": "17996544e5>c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[10])"
                },
                {
                    "epoch": 1799654400000,
                    "test": "c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[10])<17996544e5+864e5*Math.max(0,t.getServerVarLoad(\"EventTimerBypass\"))"
                }
            ],
            "names": {
                "Event_EndedSentence": "Event_ends_Jan_4th",
                "Event_EndedSentence2": "Event_ends_Jan_4th",
                "Event_NPCtype": "Giftmas_Blobulyte",
                "Event_CritterTown": "Critter7",
                "Event_Game_Name": "The_Ticket",
                "Event_BoxDrop": "Quest113",
                "Event_BigPetName": "Guppy",
                "Event_BoxDropNAME": "Presents",
                "Event_InProgSentence": "Get_Event_Points_by_playing_the_Ticket!_Collect_50_Presents",
                "Event_GameAnimation": "Ticketz",
                "Event_SpectacularPetType": "178",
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
