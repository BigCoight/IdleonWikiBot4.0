import { MenagerieJellyModel } from '../model/menagerieJellyModel';

export class MenagerieJellyBase { constructor(public index: number, public data: MenagerieJellyModel) { } }



export const initMenagerieJellyRepo = () => {
    return [    
        new MenagerieJellyBase(0, <MenagerieJellyModel>{
            "number": 1,
            "colour": "Pink",
            "words": "",
            "unlock": 4,
            "rank": 4,
            "boxLabel": undefined,
            "boxOutputs": undefined,
            "rereadDivisor": undefined,
            "rereadSpread": undefined,
            "rereadMost": undefined,
            "rereadPower": undefined,
            "rereadTries": undefined
        }),
        new MenagerieJellyBase(1, <MenagerieJellyModel>{
            "number": 2,
            "colour": "Blue",
            "words": "Give me ladles, and I'll use them every day!",
            "unlock": 6,
            "rank": 6,
            "boxLabel": "Ladles given",
            "boxOutputs": [
                [
                    "Hours of Cooking a day",
                    "L * 1"
                ]
            ],
            "rereadDivisor": undefined,
            "rereadSpread": undefined,
            "rereadMost": undefined,
            "rereadPower": undefined,
            "rereadTries": undefined
        }),
        new MenagerieJellyBase(2, <MenagerieJellyModel>{
            "number": 3,
            "colour": "Red",
            "words": "I'll keep track of all the Spelunking Pages you read... so we can re-read them together!",
            "unlock": 8,
            "rank": 9,
            "boxLabel": "Days kept",
            "boxOutputs": [
                [
                    "Re-reading multiplier",
                    "floor(max(1, pow(L, 0.74)))"
                ],
                [
                    "Fewest re-reads of a chapter",
                    "min(ceil((floor(max(1, pow(L, 0.74)))) / 3), 7)"
                ],
                [
                    "Most re-reads of a chapter",
                    "min(ceil((floor(max(1, pow(L, 0.74)))) / 3 + 3), 7)"
                ]
            ],
            "rereadDivisor": 3,
            "rereadSpread": 3,
            "rereadMost": 7,
            "rereadPower": 0.74,
            "rereadTries": [
                0.125,
                0.375,
                0.5,
                0.5
            ]
        }),
        new MenagerieJellyBase(3, <MenagerieJellyModel>{
            "number": 4,
            "colour": "Silver",
            "words": "Obols auto recycle into fragments!",
            "unlock": 11,
            "rank": 15,
            "boxLabel": undefined,
            "boxOutputs": undefined,
            "rereadDivisor": undefined,
            "rereadSpread": undefined,
            "rereadMost": undefined,
            "rereadPower": undefined,
            "rereadTries": undefined
        }),
        new MenagerieJellyBase(4, <MenagerieJellyModel>{
            "number": 5,
            "colour": "Yellow",
            "words": "Leave your 8th Construction Slot open for me to build in!",
            "unlock": 13,
            "rank": 19,
            "boxLabel": "Build levels, added up",
            "boxOutputs": [
                [
                    "Next build costs",
                    "pow(10, 5) * pow(max(3.2, 8 - 0.15 * (L + (0 + (0 + 0)))), L + (0 + (0 + 0)))"
                ]
            ],
            "rereadDivisor": undefined,
            "rereadSpread": undefined,
            "rereadMost": undefined,
            "rereadPower": undefined,
            "rereadTries": undefined
        }),
        new MenagerieJellyBase(5, <MenagerieJellyModel>{
            "number": 6,
            "colour": "Green",
            "words": "You must be good to get this far... but are you one of the greats? Turn in 12 Top 0.1% Nametags to claim the Top 0.01% Nametag!",
            "unlock": 24,
            "rank": 41,
            "boxLabel": undefined,
            "boxOutputs": undefined,
            "rereadDivisor": undefined,
            "rereadSpread": undefined,
            "rereadMost": undefined,
            "rereadPower": undefined,
            "rereadTries": undefined
        })    
]
}
