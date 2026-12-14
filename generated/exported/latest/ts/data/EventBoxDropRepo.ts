import { EventBoxCapRewardModel } from '../model/eventBoxCapRewardModel';
import { EventBoxDropModel } from '../model/eventBoxDropModel';
import { EventBoxLevelStepModel } from '../model/eventBoxLevelStepModel';
import { EventBoxSlotCapModel } from '../model/eventBoxSlotCapModel';
import { EventTokenModel } from '../model/eventTokenModel';

export class EventBoxDropBase { constructor(public index: number, public data: EventBoxDropModel) { } }



export const initEventBoxDropRepo = () => {
    return [    
        new EventBoxDropBase(0, <EventBoxDropModel>{
            "key": "drop",
            "item": "Quest79",
            "itemFrom": "Event_BoxDrop",
            "place": "ActorEvents_1._event_KILL",
            "gates": [
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")",
                "20>a.engine.getGameAttribute(\"CurrentMap\")||23<a.engine.getGameAttribute(\"CurrentMap\")",
                "1!=this._IsWorshipMob",
                "\"On\"==\"\"+q._customBlock_eventStatus()",
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")",
                "20>a.engine.getGameAttribute(\"CurrentMap\")||23<a.engine.getGameAttribute(\"CurrentMap\")",
                "12<c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])",
                "50>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[29])"
            ],
            "oneIn": "Math.max(3,3+Math.round(2*Math.floor(Math.min(1e4,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0]))/25)+20*Math.floor(Math.min(1e4,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0]))/200)))",
            "oneInAtLeast": 3,
            "oneInBase": 3,
            "oneInSteps": [
                {
                    "times": 2,
                    "perLevels": 25
                },
                {
                    "times": 20,
                    "perLevels": 200
                }
            ],
            "oneInLevelCap": 10000,
            "levelAbove": 12,
            "caps": [
                {
                    "slot": 29,
                    "below": 50
                }
            ],
            "onDrop": {
                "29": 1
            },
            "atCap": {
                "slot": 29,
                "at": 50,
                "raises": {
                    "325": 1
                }
            },
            "tokens": [
                {
                    "item": "Quest111",
                    "unless": "D.contains(a.engine.getGameAttribute(\"InventoryOrder\"),\"Quest111\")",
                    "sets": {}
                },
                {
                    "item": "Quest114",
                    "unless": "D.contains(a.engine.getGameAttribute(\"InventoryOrder\"),\"Quest114\")",
                    "sets": {}
                },
                {
                    "item": "Quest119",
                    "unless": "D.contains(a.engine.getGameAttribute(\"InventoryOrder\"),\"Quest119\")&&0!=a.engine.getGameAttribute(\"OptionsListAccount\")[605]",
                    "sets": {
                        "605": 1
                    }
                }
            ]
        })    
]
}
