import { DailyDigDropModel } from '../model/dailyDigDropModel';
import { DailyDigKindModel } from '../model/dailyDigKindModel';

export class DailyDigKindBase { constructor(public index: number, public data: DailyDigKindModel) { } }



export const initDailyDigFacts = () => {
    return [    
        new DailyDigKindBase(0, <DailyDigKindModel>{
            "kind": 0,
            "kindField": 4,
            "drops": [
                {
                    "item": "PremiumGem",
                    "itemFrom": undefined,
                    "itemComputed": undefined,
                    "quantity": "Math.floor(EventFun[5]/25)",
                    "times": 25
                }
            ],
            "raises": {}
        }),
        new DailyDigKindBase(1, <DailyDigKindModel>{
            "kind": 1,
            "kindField": 4,
            "drops": [],
            "raises": {
                "325": "EventFun[5]"
            }
        }),
        new DailyDigKindBase(2, <DailyDigKindModel>{
            "kind": 2,
            "kindField": 4,
            "drops": [],
            "raises": {
                "383": "EventFun[5]"
            }
        }),
        new DailyDigKindBase(3, <DailyDigKindModel>{
            "kind": 3,
            "kindField": 4,
            "drops": [
                {
                    "item": undefined,
                    "itemFrom": "Event_BoxDrop",
                    "itemComputed": undefined,
                    "quantity": "Math.floor(EventFun[5]/2)",
                    "times": 1
                },
                {
                    "item": undefined,
                    "itemFrom": "Event_BoxDrop",
                    "itemComputed": undefined,
                    "quantity": "Math.floor(EventFun[5]/2)",
                    "times": 1
                }
            ],
            "raises": {}
        }),
        new DailyDigKindBase(4, <DailyDigKindModel>{
            "kind": 4,
            "kindField": 4,
            "drops": [
                {
                    "item": "Quest89",
                    "itemFrom": undefined,
                    "itemComputed": undefined,
                    "quantity": "Math.floor(EventFun[5]/2)",
                    "times": 1
                },
                {
                    "item": "Quest89",
                    "itemFrom": undefined,
                    "itemComputed": undefined,
                    "quantity": "Math.floor(EventFun[5]/2)",
                    "times": 1
                }
            ],
            "raises": {}
        })    
]
}
