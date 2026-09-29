import { EventBoxOutcomeModel } from '../model/eventBoxOutcomeModel';
import { RollRangeModel } from '../model/rollRangeModel';

export class EventBoxOutcomeBase { constructor(public index: number, public data: EventBoxOutcomeModel) { } }



export const initEventBoxRepo = () => {
    return [    
        new EventBoxOutcomeBase(0, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "Quest43",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.47474747474747475,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 48
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(1, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "Quest44",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 48,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(2, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 62
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(3, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 4,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 62,
                    "stop": 77
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(4, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "CardsY8",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 77,
                    "stop": 81.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(5, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "CardsY9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 81.5,
                    "stop": 86
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(6, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 86,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(7, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(8, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "StoneWe",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 91.5
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(9, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "StoneTe",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 91.5,
                    "stop": 96
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(10, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "StoneAe",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 96,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(11, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(12, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 5,
            "quantityHigh": 9,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(13, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 5,
            "quantityHigh": 9,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(14, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(15, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(16, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(17, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "FoodG13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(18, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "FoodG13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(19, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(20, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(21, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(22, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(23, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(24, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(25, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(26, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(27, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(28, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(29, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(30, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(31, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(32, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(33, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(34, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.027272727272727303,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(35, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Quest71",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.027272727272727303,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(36, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "Quest71",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.027272727272727303,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58.2
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(37, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(38, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "Ht",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(39, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "Ht",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 1
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(40, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 58.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(41, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "EquipmentHats63",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 58.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(42, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentHats63",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 58.3
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(43, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(44, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "EquipmentHats46",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(45, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "EquipmentHats46",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(46, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(47, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "EquipmentHats120",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(48, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentHats120",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(49, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(50, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "EquipmentHats110",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(51, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "EquipmentHats110",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(52, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.00020202020202016182,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.62
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(53, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "EquipmentNametag8",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.00020202020202016182,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.62
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(54, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "EquipmentNametag8",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.00020202020202016182,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.62
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(55, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0018181818181818154,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.62,
                    "stop": 58.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(56, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "EquipmentHats121",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0018181818181818154,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.62,
                    "stop": 58.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(57, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "EquipmentHats121",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0018181818181818154,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.62,
                    "stop": 58.8
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(58, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002020202020202049,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 59
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(59, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "EquipmentHats139",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002020202020202049,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 59
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(60, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "EquipmentHats139",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002020202020202049,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 59
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(61, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 59,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(62, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 59,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(63, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 59,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(64, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(65, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "Quest50",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(66, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "Quest50",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(67, <EventBoxOutcomeModel>{
            "index": 56,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(68, <EventBoxOutcomeModel>{
            "index": 57,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(69, <EventBoxOutcomeModel>{
            "index": 58,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(70, <EventBoxOutcomeModel>{
            "index": 59,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(71, <EventBoxOutcomeModel>{
            "index": 60,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 4,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(72, <EventBoxOutcomeModel>{
            "index": 61,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 4,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(73, <EventBoxOutcomeModel>{
            "index": 62,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(74, <EventBoxOutcomeModel>{
            "index": 63,
            "item": undefined,
            "family": "FoodG",
            "familyLow": 1,
            "familyHigh": 6,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(75, <EventBoxOutcomeModel>{
            "index": 64,
            "item": undefined,
            "family": "FoodG",
            "familyLow": 1,
            "familyHigh": 6,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(76, <EventBoxOutcomeModel>{
            "index": 65,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 95
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(77, <EventBoxOutcomeModel>{
            "index": 66,
            "item": "StoneAeB",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 95
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(78, <EventBoxOutcomeModel>{
            "index": 67,
            "item": "StoneAeB",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 95
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(79, <EventBoxOutcomeModel>{
            "index": 68,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(80, <EventBoxOutcomeModel>{
            "index": 69,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 11,
            "familyHigh": 12,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(81, <EventBoxOutcomeModel>{
            "index": 70,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 11,
            "familyHigh": 12,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(82, <EventBoxOutcomeModel>{
            "index": 71,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(83, <EventBoxOutcomeModel>{
            "index": 72,
            "item": "StoneT1eb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(84, <EventBoxOutcomeModel>{
            "index": 73,
            "item": "StoneT1eb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(85, <EventBoxOutcomeModel>{
            "index": 74,
            "item": "EquipmentNametag21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(86, <EventBoxOutcomeModel>{
            "index": 75,
            "item": "StoneWeb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(87, <EventBoxOutcomeModel>{
            "index": 76,
            "item": "StoneWeb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest49",
            "trigger": "OpenSummerCooler",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(88, <EventBoxOutcomeModel>{
            "index": 0,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": "crabcakeB",
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.5,
            "ranges": [],
            "picks": [
                "2==c.randomInt(1,2)"
            ],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest50",
            "trigger": "OpenSummerOyster",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(89, <EventBoxOutcomeModel>{
            "index": 1,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": "shovelY",
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.5,
            "ranges": [],
            "picks": [
                "!(2==c.randomInt(1,2))"
            ],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest50",
            "trigger": "OpenSummerOyster",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(90, <EventBoxOutcomeModel>{
            "index": 0,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": "sheepB",
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.37,
            "ranges": [],
            "picks": [
                "38>c.randomInt(1,100)"
            ],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest43",
            "trigger": "EasterCandyBunny",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(91, <EventBoxOutcomeModel>{
            "index": 1,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": "snakeY",
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.63,
            "ranges": [],
            "picks": [
                "!(38>c.randomInt(1,100))"
            ],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest43",
            "trigger": "EasterCandyBunny",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(92, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "mushG",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.37,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 0,
                    "stop": 37
                }
            ],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest44",
            "trigger": "EasterGoldEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(93, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "babayaga",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.21,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 37,
                    "stop": 58
                }
            ],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest44",
            "trigger": "EasterGoldEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(94, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "babaHour",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.12,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest44",
            "trigger": "EasterGoldEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(95, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "poopBig",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.17,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 87
                }
            ],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest44",
            "trigger": "EasterGoldEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(96, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "mini3a",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 87,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest44",
            "trigger": "EasterGoldEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(97, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "babaMummy",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest44",
            "trigger": "EasterGoldEgg",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(98, <EventBoxOutcomeModel>{
            "index": 0,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": "slimeR",
            "spawns": true,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 1,
            "ranges": [],
            "picks": [],
            "states": [
                "-1==c.getCurrentSceneName().indexOf(\"Colosseum\")",
                "1!=a.engine.getGameAttribute(\"NONdummies\")[46]",
                "1==m._customBlock_Thingies(\"CAN_create_EventMob\",0,0)",
                "73!=a.engine.getGameAttribute(\"CurrentMap\")",
                "42!=a.engine.getGameAttribute(\"CurrentMap\")",
                "102!=a.engine.getGameAttribute(\"CurrentMap\")",
                "41!=a.engine.getGameAttribute(\"CurrentMap\")",
                "72!=a.engine.getGameAttribute(\"CurrentMap\")",
                "306!=a.engine.getGameAttribute(\"CurrentMap\")",
                "\"GrasslandsF\"!=c.getCurrentSceneName()",
                "\"zDesertCalmD\"!=c.getCurrentSceneName()",
                "-1==c.getCurrentSceneName().toUpperCase().indexOf(\"BOSS\")",
                "\"wLavaAhole\"!=c.getCurrentSceneName()",
                "166!=a.engine.getGameAttribute(\"CurrentMap\")",
                "1<=c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID])"
            ],
            "grants": [],
            "box": "Quest39",
            "trigger": "OpenLoveLetter",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(99, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.18811881188118812,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(100, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 7,
            "quantityHigh": 11,
            "quantityComputed": undefined,
            "chance": 0.18811881188118812,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(101, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 2,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.18811881188118812,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(102, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06930693069306931,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 20,
                    "stop": 27
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(103, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "Pearl2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06930693069306931,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 20,
                    "stop": 27
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(104, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.07920792079207921,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 27,
                    "stop": 35
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(105, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "Pearl1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.07920792079207921,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 27,
                    "stop": 35
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(106, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1188118811881188,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 35,
                    "stop": 47
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(107, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1188118811881188,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 35,
                    "stop": 47
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(108, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.039603960396039604,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 47,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(109, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.039603960396039604,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 47,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(110, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.034653465346534656,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(111, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.034653465346534656,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(112, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0069306930693069585,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(113, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0069306930693069585,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(114, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002970297029702942,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(115, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002970297029702942,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(116, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.5,
                    "stop": 55.6
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(117, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "EquipmentHats51",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.5,
                    "stop": 55.6
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(118, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.6,
                    "stop": 55.7
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(119, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "EquipmentHats128",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.6,
                    "stop": 55.7
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(120, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099009337,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.7,
                    "stop": 55.8
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(121, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "EquipmentHats129",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099009337,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.7,
                    "stop": 55.8
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(122, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.8,
                    "stop": 55.9
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(123, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "EquipmentHats47",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.8,
                    "stop": 55.9
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(124, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.9,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(125, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "EquipmentHats48",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.9,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(126, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 56,
                    "stop": 67
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(127, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 56,
                    "stop": 67
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(128, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 67,
                    "stop": 68
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(129, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "Pearl6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 67,
                    "stop": 68
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(130, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.12871287128712872,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 68,
                    "stop": 81
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(131, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "Pearl6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.12871287128712872,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 68,
                    "stop": 81
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(132, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 81,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(133, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "Quest71",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 81,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(134, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 82,
                    "stop": 93
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(135, <EventBoxOutcomeModel>{
            "index": 36,
            "item": undefined,
            "family": "FoodEvent",
            "familyLow": 5,
            "familyHigh": 8,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 82,
                    "stop": 93
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(136, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.019801980198019802,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 93,
                    "stop": 95
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(137, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "CardsY4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.019801980198019802,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 93,
                    "stop": 95
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(138, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0297029702970297,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(139, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "CardsY15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0297029702970297,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(140, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "EquipmentNametag32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.039603960396039604,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(141, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "CardsY5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.039603960396039604,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest40",
            "trigger": "OpenChocoBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(142, <EventBoxOutcomeModel>{
            "index": 0,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": -10
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(143, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "Quest50",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": -10
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(144, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "Quest50",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": -10
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(145, <EventBoxOutcomeModel>{
            "index": 3,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.4444444444444444,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(146, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.4444444444444444,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(147, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.4444444444444444,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(148, <EventBoxOutcomeModel>{
            "index": 6,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1717171717171717,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 62
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(149, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "Quest71",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1717171717171717,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 62
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(150, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "Quest71",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1717171717171717,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 62
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(151, <EventBoxOutcomeModel>{
            "index": 9,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 62,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(152, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 62,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(153, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 62,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(154, <EventBoxOutcomeModel>{
            "index": 12,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 78
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(155, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 78
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(156, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 78
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(157, <EventBoxOutcomeModel>{
            "index": 15,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 78,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(158, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 78,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(159, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 78,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(160, <EventBoxOutcomeModel>{
            "index": 18,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 86
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(161, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 86
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(162, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 86
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(163, <EventBoxOutcomeModel>{
            "index": 21,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 86,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(164, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "Pearl5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 86,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(165, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "Pearl5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 86,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(166, <EventBoxOutcomeModel>{
            "index": 24,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 91.5
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(167, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "StoneWeb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 91.5
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(168, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "StoneWeb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 91.5
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(169, <EventBoxOutcomeModel>{
            "index": 27,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 91.5,
                    "stop": 94.5
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(170, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "StoneT1eb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 91.5,
                    "stop": 94.5
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(171, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "StoneT1eb",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 91.5,
                    "stop": 94.5
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(172, <EventBoxOutcomeModel>{
            "index": 30,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.05555555555555555,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 94.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                ".5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67])"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(173, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "StoneAeB",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.05555555555555555,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 94.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "\"On\"==\"\"+p._customBlock_eventStatus()",
                "!(.5>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[67]))"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(174, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "StoneAeB",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.05555555555555555,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 94.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(\"On\"==\"\"+p._customBlock_eventStatus())"
            ],
            "grants": [],
            "box": "Quest70",
            "trigger": "iOSbox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(175, <EventBoxOutcomeModel>{
            "index": 0,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 2,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.16161616161616163,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 17
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(176, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "CardsY14",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 17,
                    "stop": 23
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(177, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.20202020202020202,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 23,
                    "stop": 43
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(178, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "StoneHelm1b",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 43,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(179, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "StoneT1e",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(180, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "FoodEvent1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(181, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "FoodEvent2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 77
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(182, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "FoodEvent3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 77,
                    "stop": 83
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(183, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "FoodEvent4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 83,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(184, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest64",
            "trigger": "Xmas2021",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(185, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(186, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(187, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(188, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 4,
            "quantityHigh": 6,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(189, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 4,
            "quantityHigh": 6,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(190, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 7,
            "quantityHigh": 9,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(191, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 7,
            "quantityHigh": 9,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(192, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(193, <EventBoxOutcomeModel>{
            "index": 8,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(194, <EventBoxOutcomeModel>{
            "index": 9,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(195, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(196, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(197, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(198, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(199, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(200, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(201, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(202, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(203, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(204, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(205, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(206, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(207, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(208, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(209, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(210, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09595959595959595,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(211, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09595959595959595,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(212, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09595959595959595,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(213, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 69
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(214, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "Pearl5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 69
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(215, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "Pearl5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 69
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(216, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69,
                    "stop": 69.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(217, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "ResetCompleted",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69,
                    "stop": 69.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(218, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "ResetCompleted",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69,
                    "stop": 69.1
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(219, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.1,
                    "stop": 69.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(220, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "ResetCompletedS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.1,
                    "stop": 69.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(221, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "ResetCompletedS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.1,
                    "stop": 69.2
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(222, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.2,
                    "stop": 69.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(223, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "ResetBox",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.2,
                    "stop": 69.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(224, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "ResetBox",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.2,
                    "stop": 69.3
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(225, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.3,
                    "stop": 69.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(226, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "ClassSwap",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.3,
                    "stop": 69.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(227, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "ClassSwap",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.3,
                    "stop": 69.4
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(228, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.4,
                    "stop": 69.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(229, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "EquipmentHats56",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.4,
                    "stop": 69.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(230, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "EquipmentHats56",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.4,
                    "stop": 69.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(231, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.5,
                    "stop": 69.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(232, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "EquipmentHats32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.5,
                    "stop": 69.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(233, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "EquipmentHats32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.5,
                    "stop": 69.6
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(234, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.6,
                    "stop": 69.7
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(235, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "EquipmentHats38",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.6,
                    "stop": 69.7
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(236, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "EquipmentHats38",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.6,
                    "stop": 69.7
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(237, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.013131313131313103,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.7,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(238, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "FoodEvent2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.013131313131313103,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.7,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(239, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "FoodEvent2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.013131313131313103,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.7,
                    "stop": 71
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(240, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 73
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(241, <EventBoxOutcomeModel>{
            "index": 56,
            "item": "FoodEvent4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 73
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(242, <EventBoxOutcomeModel>{
            "index": 57,
            "item": "FoodEvent4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 71,
                    "stop": 73
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(243, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 73,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(244, <EventBoxOutcomeModel>{
            "index": 59,
            "item": undefined,
            "family": "FoodG",
            "familyLow": 1,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 73,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(245, <EventBoxOutcomeModel>{
            "index": 60,
            "item": undefined,
            "family": "FoodG",
            "familyLow": 1,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 73,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(246, <EventBoxOutcomeModel>{
            "index": 61,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 97
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(247, <EventBoxOutcomeModel>{
            "index": 62,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 97
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(248, <EventBoxOutcomeModel>{
            "index": 63,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 97
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(249, <EventBoxOutcomeModel>{
            "index": 64,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 97,
                    "stop": 98.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(250, <EventBoxOutcomeModel>{
            "index": 65,
            "item": "CardsY16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 97,
                    "stop": 98.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(251, <EventBoxOutcomeModel>{
            "index": 66,
            "item": "CardsY16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 97,
                    "stop": 98.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(252, <EventBoxOutcomeModel>{
            "index": 67,
            "item": "EquipmentNametag5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(253, <EventBoxOutcomeModel>{
            "index": 68,
            "item": "CardsY17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(254, <EventBoxOutcomeModel>{
            "index": 69,
            "item": "CardsY17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.015151515151515152,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest75",
            "trigger": "OpenSpringBox",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(255, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(256, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 2,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(257, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 2,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(258, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(259, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(260, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 8,
            "quantityHigh": 10,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(261, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 8,
            "quantityHigh": 10,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(262, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 25
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(263, <EventBoxOutcomeModel>{
            "index": 8,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 25
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(264, <EventBoxOutcomeModel>{
            "index": 9,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 25,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 25
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(265, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 25,
                    "stop": 31
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(266, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 25,
                    "stop": 31
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(267, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 25,
                    "stop": 31
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(268, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1414141414141414,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 31,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(269, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.1414141414141414,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 31,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(270, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.1414141414141414,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 31,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(271, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(272, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(273, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 50
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(274, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(275, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(276, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 50,
                    "stop": 54
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(277, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(278, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(279, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(280, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(281, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(282, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.005050505050505051,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(283, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09595959595959595,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(284, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09595959595959595,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(285, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09595959595959595,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(286, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 69
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(287, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "Pearl5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 69
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(288, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "Pearl5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.04040404040404041,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 69
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(289, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69,
                    "stop": 69.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(290, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "ResetCompleted",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69,
                    "stop": 69.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(291, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "ResetCompleted",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69,
                    "stop": 69.1
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(292, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.1,
                    "stop": 69.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(293, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "ResetCompletedS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.1,
                    "stop": 69.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(294, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "ResetCompletedS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.1,
                    "stop": 69.2
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(295, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.2,
                    "stop": 69.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(296, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "ResetBox",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.2,
                    "stop": 69.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(297, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "ResetBox",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.2,
                    "stop": 69.3
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(298, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.3,
                    "stop": 69.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(299, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "ClassSwap",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.3,
                    "stop": 69.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(300, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "ClassSwap",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010962,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.3,
                    "stop": 69.4
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(301, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0007070707070706382,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.4,
                    "stop": 69.47
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(302, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "EquipmentHats31",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0007070707070706382,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.4,
                    "stop": 69.47
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(303, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "EquipmentHats31",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0007070707070706382,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.4,
                    "stop": 69.47
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(304, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0007070707070707817,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.47,
                    "stop": 69.54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(305, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "EquipmentHats32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0007070707070707817,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.47,
                    "stop": 69.54
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(306, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "EquipmentHats32",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0007070707070707817,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.47,
                    "stop": 69.54
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(307, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.54,
                    "stop": 69.64
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(308, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "EquipmentHats85",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.54,
                    "stop": 69.64
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(309, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "EquipmentHats85",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.54,
                    "stop": 69.64
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(310, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0030303030303030017,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.64,
                    "stop": 69.94
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(311, <EventBoxOutcomeModel>{
            "index": 56,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": "\"EquipmentHats\"+Math.round(86+c.randomInt(0,2))",
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0030303030303030017,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.64,
                    "stop": 69.94
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(312, <EventBoxOutcomeModel>{
            "index": 57,
            "item": undefined,
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": "\"EquipmentHats\"+Math.round(86+c.randomInt(0,2))",
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0030303030303030017,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.64,
                    "stop": 69.94
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(313, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.14202020202020205,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.94,
                    "stop": 84
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(314, <EventBoxOutcomeModel>{
            "index": 59,
            "item": "ExpBalloon1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.14202020202020205,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.94,
                    "stop": 84
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(315, <EventBoxOutcomeModel>{
            "index": 60,
            "item": "ExpBalloon1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.14202020202020205,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 69.94,
                    "stop": 84
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(316, <EventBoxOutcomeModel>{
            "index": 61,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 84,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(317, <EventBoxOutcomeModel>{
            "index": 62,
            "item": "ExpBalloon2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 84,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(318, <EventBoxOutcomeModel>{
            "index": 63,
            "item": "ExpBalloon2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 84,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(319, <EventBoxOutcomeModel>{
            "index": 64,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(320, <EventBoxOutcomeModel>{
            "index": 65,
            "item": "ExpBalloon3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(321, <EventBoxOutcomeModel>{
            "index": 66,
            "item": "ExpBalloon3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(322, <EventBoxOutcomeModel>{
            "index": 67,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.08080808080808081,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(323, <EventBoxOutcomeModel>{
            "index": 68,
            "item": "CardsY18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.08080808080808081,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(324, <EventBoxOutcomeModel>{
            "index": 69,
            "item": "CardsY18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.08080808080808081,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest79",
            "trigger": "OpenSummerCooler2",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(325, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(326, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(327, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(328, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 15,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(329, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 15,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(330, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(331, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "FoodG13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(332, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "FoodG13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 5,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 30
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(333, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 30.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(334, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "Timecandy6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 30.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(335, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Timecandy6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30,
                    "stop": 30.1
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(336, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1505050505050505,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30.1,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(337, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1505050505050505,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30.1,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(338, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1505050505050505,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 30.1,
                    "stop": 45
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(339, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(340, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(341, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 45,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(342, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03535353535353535,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(343, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03535353535353535,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(344, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03535353535353535,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(345, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0070707070707071,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(346, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0070707070707071,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(347, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0070707070707071,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(348, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0030303030303030017,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(349, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0030303030303030017,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(350, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0030303030303030017,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(351, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.026262626262626276,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(352, <EventBoxOutcomeModel>{
            "index": 27,
            "item": undefined,
            "family": "ExpBalloon",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.026262626262626276,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(353, <EventBoxOutcomeModel>{
            "index": 28,
            "item": undefined,
            "family": "ExpBalloon",
            "familyLow": 1,
            "familyHigh": 3,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.026262626262626276,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58.1
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(354, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.1,
                    "stop": 58.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(355, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "EquipmentHats135",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.1,
                    "stop": 58.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(356, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentHats135",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.1,
                    "stop": 58.2
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(357, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 58.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(358, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "EquipmentHats108",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 58.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(359, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "EquipmentHats108",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.2,
                    "stop": 58.3
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(360, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(361, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "EquipmentHats133",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(362, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentHats133",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(363, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(364, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "EquipmentHats134",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(365, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "EquipmentHats134",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(366, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(367, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "EquipmentHats117",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(368, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "EquipmentHats117",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(369, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.7
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(370, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "EquipmentHats115",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.7
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(371, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "EquipmentHats115",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.7
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(372, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.7,
                    "stop": 58.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(373, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "EquipmentHats116",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.7,
                    "stop": 58.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(374, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "EquipmentHats116",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.7,
                    "stop": 58.8
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(375, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 58.9
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(376, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "EquipmentHats109",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 58.9
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(377, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "EquipmentHats109",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 58.9
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(378, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.9,
                    "stop": 59
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(379, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "EquipmentHats80",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.9,
                    "stop": 59
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(380, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "EquipmentHats80",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.9,
                    "stop": 59
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(381, <EventBoxOutcomeModel>{
            "index": 56,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 59,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(382, <EventBoxOutcomeModel>{
            "index": 57,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 59,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(383, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 59,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(384, <EventBoxOutcomeModel>{
            "index": 59,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(385, <EventBoxOutcomeModel>{
            "index": 60,
            "item": "FoodEvent4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(386, <EventBoxOutcomeModel>{
            "index": 61,
            "item": "FoodEvent4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(387, <EventBoxOutcomeModel>{
            "index": 62,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 75
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(388, <EventBoxOutcomeModel>{
            "index": 63,
            "item": "FoodEvent2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 75
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(389, <EventBoxOutcomeModel>{
            "index": 64,
            "item": "FoodEvent2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 75
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(390, <EventBoxOutcomeModel>{
            "index": 65,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 75,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(391, <EventBoxOutcomeModel>{
            "index": 66,
            "item": "Pearl1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 75,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(392, <EventBoxOutcomeModel>{
            "index": 67,
            "item": "Pearl1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 75,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(393, <EventBoxOutcomeModel>{
            "index": 68,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(394, <EventBoxOutcomeModel>{
            "index": 69,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 4,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(395, <EventBoxOutcomeModel>{
            "index": 70,
            "item": undefined,
            "family": "Pearl",
            "familyLow": 4,
            "familyHigh": 5,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(396, <EventBoxOutcomeModel>{
            "index": 71,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 85
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(397, <EventBoxOutcomeModel>{
            "index": 72,
            "item": "CardsY19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 85
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(398, <EventBoxOutcomeModel>{
            "index": 73,
            "item": "CardsY19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 85
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(399, <EventBoxOutcomeModel>{
            "index": 74,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 85,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(400, <EventBoxOutcomeModel>{
            "index": 75,
            "item": "CardsY24",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 85,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(401, <EventBoxOutcomeModel>{
            "index": 76,
            "item": "CardsY24",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 85,
                    "stop": 92
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(402, <EventBoxOutcomeModel>{
            "index": 77,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 96.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(403, <EventBoxOutcomeModel>{
            "index": 78,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 6,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 96.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(404, <EventBoxOutcomeModel>{
            "index": 79,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 6,
            "familyHigh": 9,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 96.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(405, <EventBoxOutcomeModel>{
            "index": 80,
            "item": "EquipmentNametag35",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03535353535353535,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 96.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(406, <EventBoxOutcomeModel>{
            "index": 81,
            "item": "CardsY24",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03535353535353535,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 96.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(600>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(407, <EventBoxOutcomeModel>{
            "index": 82,
            "item": "CardsY24",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03535353535353535,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 96.5,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest85",
            "trigger": "3rdYearAnni",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(408, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "Quest89",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1717171717171717,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 18
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(409, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "Quest89",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.47474747474747475,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 18,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(410, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.08080808080808081,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 73
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(411, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "Timecandy6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 73,
                    "stop": 75
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(412, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 75,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(413, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "ExpBalloon2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 4,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 85
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(414, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "ExpBalloon3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 85,
                    "stop": 90
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(415, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06060606060606061,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 90,
                    "stop": 96
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(416, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 96,
                    "stop": 97
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(417, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 97,
                    "stop": 98
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(418, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": 99
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(419, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 99,
                    "stop": 101
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(420, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 101,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest91",
            "trigger": "OpenGiftmasGold24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(421, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0019191919191919207,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(422, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.18999999999999997,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(423, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.18999999999999997,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "300<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(424, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 8,
            "quantityHigh": 12,
            "quantityComputed": undefined,
            "chance": 0.18999999999999997,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(600<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(300<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(425, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.00031986531986532006,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 39
                }
            ],
            "picks": [
                "6==c.randomInt(1,6)",
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(426, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "FoodG13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.03166666666666666,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 39
                }
            ],
            "picks": [
                "6==c.randomInt(1,6)",
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(427, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0015993265993266006,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 39
                }
            ],
            "picks": [
                "!(6==c.randomInt(1,6))",
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(428, <EventBoxOutcomeModel>{
            "index": 7,
            "item": undefined,
            "family": "FoodG",
            "familyLow": 1,
            "familyHigh": 4,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.15833333333333333,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 39
                }
            ],
            "picks": [
                "!(6==c.randomInt(1,6))",
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(429, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.00090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 39,
                    "stop": 48
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(430, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 39,
                    "stop": 48
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(431, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.000454545454545455,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 48,
                    "stop": 52.5
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(432, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 48,
                    "stop": 52.5
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(433, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0002020202020202022,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 52.5,
                    "stop": 54.5
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(434, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.02,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 52.5,
                    "stop": 54.5
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(435, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 7.070707070707106e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(436, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.007000000000000029,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(437, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 3.0303030303030045e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(438, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0029999999999999714,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(439, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.00025252525252525274,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(440, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "ExpBalloon1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.024999999999999998,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55.5,
                    "stop": 58
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(441, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 1.0101010101010254e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58,
                    "stop": 58.1
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(442, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "EquipmentHats109",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010000000000000141,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58,
                    "stop": 58.1
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(443, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 2.020202020201979e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.1,
                    "stop": 58.3
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(444, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "Ht",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0019999999999999575,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.1,
                    "stop": 58.3
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(445, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 1.0101010101010254e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(446, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "ResetCompletedS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010000000000000141,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.3,
                    "stop": 58.4
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(447, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 1.0101010101010254e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(448, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "EquipmentHats111",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010000000000000141,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.4,
                    "stop": 58.5
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(449, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 1.0101010101010254e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(450, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentHats85",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010000000000000141,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.5,
                    "stop": 58.6
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(451, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 2.020202020201979e-05,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(452, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag14",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0019999999999999575,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(453, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0019999999999999575,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.6,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(454, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(455, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(456, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(457, <EventBoxOutcomeModel>{
            "index": 36,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 2,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(458, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(459, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "CardsY14",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(460, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(461, <EventBoxOutcomeModel>{
            "index": 40,
            "item": undefined,
            "family": "FoodEvent",
            "familyLow": 1,
            "familyHigh": 4,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 5,
            "quantityHigh": 10,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(462, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(463, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "StoneHelm1b",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(464, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(465, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "StoneT1e",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(466, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": 58.8
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(467, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "StoneZ4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": 58.8
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [
                "!(1400>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(468, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0006262626262626271,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 65
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(469, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.06200000000000003,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 58.8,
                    "stop": 65
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(470, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0005050505050505055,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(471, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.049999999999999996,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(472, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.001010101010101011,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(473, <EventBoxOutcomeModel>{
            "index": 52,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 2,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09999999999999999,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(474, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0002020202020202022,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(475, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "CardsY14",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.02,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(476, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.001010101010101011,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 92
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(477, <EventBoxOutcomeModel>{
            "index": 56,
            "item": undefined,
            "family": "FoodEvent",
            "familyLow": 1,
            "familyHigh": 4,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 5,
            "quantityHigh": 10,
            "quantityComputed": undefined,
            "chance": 0.09999999999999999,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 92
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(478, <EventBoxOutcomeModel>{
            "index": 57,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0003030303030303033,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 95
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(479, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "StoneHelm1b",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 92,
                    "stop": 95
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(480, <EventBoxOutcomeModel>{
            "index": 59,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0003030303030303033,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(481, <EventBoxOutcomeModel>{
            "index": 60,
            "item": "StoneT1e",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.03,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 95,
                    "stop": 98
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(482, <EventBoxOutcomeModel>{
            "index": 61,
            "item": "Quest91",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0002020202020202022,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [
                ".99<c.randomFloat()"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(483, <EventBoxOutcomeModel>{
            "index": 62,
            "item": "StoneZ4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.02,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 98,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(.99<c.randomFloat())"
            ],
            "states": [],
            "grants": [],
            "box": "Quest92",
            "trigger": "OpenGiftmasPresent24",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(484, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "Quest89",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 1,
            "ranges": [],
            "picks": [],
            "states": [],
            "grants": [],
            "box": "Quest88",
            "trigger": "OpenSummerGoldenOyster",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(485, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(486, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(487, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 2,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(488, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "100<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(489, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "100<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(490, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 12,
            "quantityHigh": 15,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(100<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(491, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 12,
            "quantityHigh": 15,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(400<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(100<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(492, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.35353535353535354,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(493, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.35353535353535354,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(494, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.35353535353535354,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(495, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(496, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(497, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(498, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.006060606060606075,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56,
                    "stop": 56.6
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(499, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.006060606060606075,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56,
                    "stop": 56.6
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(500, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.006060606060606075,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56,
                    "stop": 56.6
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(501, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0020202020202019773,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.6,
                    "stop": 56.8
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(502, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0020202020202019773,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.6,
                    "stop": 56.8
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(503, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0020202020202019773,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.6,
                    "stop": 56.8
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(504, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.8,
                    "stop": 56.9
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(505, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.8,
                    "stop": 56.9
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(506, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.8,
                    "stop": 56.9
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(507, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.9,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(508, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.9,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(509, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.9,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(510, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 60
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(511, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "ExpBalloon1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 60
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(512, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "ExpBalloon1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 60
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(513, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60,
                    "stop": 60.1
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(514, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentHats141",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60,
                    "stop": 60.1
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(515, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "EquipmentHats141",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60,
                    "stop": 60.1
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(516, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.1,
                    "stop": 60.2
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(517, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "EquipmentHats117",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.1,
                    "stop": 60.2
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(518, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "EquipmentHats117",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.1,
                    "stop": 60.2
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(519, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.2,
                    "stop": 60.3
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(520, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "EquipmentNametag12",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.2,
                    "stop": 60.3
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(521, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "EquipmentNametag12",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.2,
                    "stop": 60.3
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(522, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.3,
                    "stop": 60.4
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(523, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "EquipmentHats46",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.3,
                    "stop": 60.4
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(524, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "EquipmentHats46",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.3,
                    "stop": 60.4
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(525, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.4,
                    "stop": 60.5
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(526, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "EquipmentHats37",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.4,
                    "stop": 60.5
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(527, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "EquipmentHats37",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.4,
                    "stop": 60.5
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(528, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(529, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(530, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.045454545454545456,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.5,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(531, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(532, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(533, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(534, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(535, <EventBoxOutcomeModel>{
            "index": 50,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 6,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(536, <EventBoxOutcomeModel>{
            "index": 51,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 6,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(537, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(538, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "CardsY18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(539, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "CardsY18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.020202020202020204,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(540, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(541, <EventBoxOutcomeModel>{
            "index": 56,
            "item": "CardsY20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(542, <EventBoxOutcomeModel>{
            "index": 57,
            "item": "CardsY20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0707070707070707,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 82,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(543, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "EquipmentNametag9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(544, <EventBoxOutcomeModel>{
            "index": 59,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(545, <EventBoxOutcomeModel>{
            "index": 60,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(400<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest109",
            "trigger": "OpenCropfallBasket",
            "opensWith": "_customEvent_OpenEventBox2"
        }),
        new EventBoxOutcomeBase(546, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(547, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(548, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 1,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(549, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "150<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(550, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 3,
            "quantityHigh": 4,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "150<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(551, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 15,
            "quantityHigh": 20,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(150<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(552, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 15,
            "quantityHigh": 20,
            "quantityComputed": undefined,
            "chance": 0.1919191919191919,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(150<c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(553, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.35353535353535354,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(554, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "GfoodcouponS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 5,
            "quantityHigh": 50,
            "quantityComputed": undefined,
            "chance": 0.35353535353535354,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(555, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "GfoodcouponS",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 5,
            "quantityHigh": 50,
            "quantityComputed": undefined,
            "chance": 0.35353535353535354,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 20,
                    "stop": 55
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(556, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(557, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(558, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.010101010101010102,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 55,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(559, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.006060606060606075,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56,
                    "stop": 56.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(560, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.006060606060606075,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56,
                    "stop": 56.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(561, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.006060606060606075,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56,
                    "stop": 56.6
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(562, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0020202020202019773,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.6,
                    "stop": 56.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(563, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0020202020202019773,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.6,
                    "stop": 56.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(564, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0020202020202019773,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.6,
                    "stop": 56.8
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(565, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.8,
                    "stop": 56.9
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(566, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.8,
                    "stop": 56.9
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(567, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.8,
                    "stop": 56.9
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(568, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.9,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(569, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.9,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(570, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 56.9,
                    "stop": 57
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(571, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 60
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(572, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "ExpBalloon3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 60
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(573, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "ExpBalloon3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.030303030303030304,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 57,
                    "stop": 60
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(574, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60,
                    "stop": 60.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(575, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentNametag11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60,
                    "stop": 60.1
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(576, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "EquipmentNametag11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60,
                    "stop": 60.1
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(577, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.1,
                    "stop": 60.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(578, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "EquipmentNametag14",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.1,
                    "stop": 60.2
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(579, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "EquipmentNametag14",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.1,
                    "stop": 60.2
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(580, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.2,
                    "stop": 60.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(581, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "EquipmentHats125",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.2,
                    "stop": 60.3
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(582, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "EquipmentHats125",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.2,
                    "stop": 60.3
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(583, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.3,
                    "stop": 60.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(584, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "EquipmentHats126",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.3,
                    "stop": 60.4
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(585, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "EquipmentHats126",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.3,
                    "stop": 60.4
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(586, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.4,
                    "stop": 60.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(587, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "EquipmentHats42",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.4,
                    "stop": 60.5
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(588, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "EquipmentHats42",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.4,
                    "stop": 60.5
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(589, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.5,
                    "stop": 60.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(590, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "EquipmentHats88",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.5,
                    "stop": 60.6
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(591, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "EquipmentHats88",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.5,
                    "stop": 60.6
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(592, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.6,
                    "stop": 60.7
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(593, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "EquipmentHats85",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.6,
                    "stop": 60.7
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(594, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "EquipmentHats85",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101010244,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.6,
                    "stop": 60.7
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(595, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.7,
                    "stop": 60.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(596, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "EquipmentHats111",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.7,
                    "stop": 60.8
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(597, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "EquipmentHats111",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0010101010101009526,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.7,
                    "stop": 60.8
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(598, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.042424242424242455,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.8,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(599, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.042424242424242455,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.8,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(600, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 2,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.042424242424242455,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 60.8,
                    "stop": 65
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(601, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(602, <EventBoxOutcomeModel>{
            "index": 56,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(603, <EventBoxOutcomeModel>{
            "index": 57,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 5,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.050505050505050504,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 65,
                    "stop": 70
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(604, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(605, <EventBoxOutcomeModel>{
            "index": 59,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 2,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(606, <EventBoxOutcomeModel>{
            "index": 60,
            "item": undefined,
            "family": "CardsY",
            "familyLow": 0,
            "familyHigh": 2,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10101010101010101,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 70,
                    "stop": 80
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(607, <EventBoxOutcomeModel>{
            "index": 61,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(608, <EventBoxOutcomeModel>{
            "index": 62,
            "item": "CardsY21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(609, <EventBoxOutcomeModel>{
            "index": 63,
            "item": "CardsY21",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.09090909090909091,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 80,
                    "stop": 89
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(610, <EventBoxOutcomeModel>{
            "index": 64,
            "item": "EquipmentNametag15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(611, <EventBoxOutcomeModel>{
            "index": 65,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(800>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(612, <EventBoxOutcomeModel>{
            "index": 66,
            "item": "Gfoodcoupon",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 3,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.1111111111111111,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": false,
                    "start": 89,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500<=c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))"
            ],
            "grants": [],
            "box": "Quest113",
            "trigger": "OpenGiftmasPresent25",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(613, <EventBoxOutcomeModel>{
            "index": 0,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.18811881188118812,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(614, <EventBoxOutcomeModel>{
            "index": 1,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 8,
            "quantityHigh": 11,
            "quantityComputed": undefined,
            "chance": 0.18811881188118812,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25])",
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(615, <EventBoxOutcomeModel>{
            "index": 2,
            "item": "PremiumGem",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": 2,
            "quantityHigh": 3,
            "quantityComputed": undefined,
            "chance": 0.18811881188118812,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 1,
                    "stop": 20
                }
            ],
            "picks": [],
            "states": [
                "!(500>c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[25]))",
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(616, <EventBoxOutcomeModel>{
            "index": 3,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 20,
                    "stop": 31
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(617, <EventBoxOutcomeModel>{
            "index": 4,
            "item": "Quest112",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 20,
                    "stop": 31
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(618, <EventBoxOutcomeModel>{
            "index": 5,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0049504950495049506,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 31,
                    "stop": 31.5
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(619, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "Quest76",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0049504950495049506,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 31,
                    "stop": 31.5
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(620, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15346534653465346,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 31.5,
                    "stop": 47
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(621, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "Timecandy1",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.15346534653465346,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 31.5,
                    "stop": 47
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(622, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.039603960396039604,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 47,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(623, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "Timecandy2",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.039603960396039604,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 47,
                    "stop": 51
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(624, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.034653465346534656,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(625, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "Timecandy3",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.034653465346534656,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 51,
                    "stop": 54.5
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(626, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0069306930693069585,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(627, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "Timecandy4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0069306930693069585,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 54.5,
                    "stop": 55.2
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(628, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002970297029702942,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(629, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "Timecandy5",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.002970297029702942,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.2,
                    "stop": 55.5
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(630, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.5,
                    "stop": 55.6
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(631, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "EquipmentHats50",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.5,
                    "stop": 55.6
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(632, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.6,
                    "stop": 55.7
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(633, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "EquipmentHats96",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.6,
                    "stop": 55.7
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(634, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099009337,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.7,
                    "stop": 55.8
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(635, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "EquipmentHats130",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099009337,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.7,
                    "stop": 55.8
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(636, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.8,
                    "stop": 55.9
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(637, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "EquipmentHats131",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.8,
                    "stop": 55.9
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(638, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.9,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(639, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "EquipmentHats87",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0009900990099010042,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 55.9,
                    "stop": 56
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(640, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 56,
                    "stop": 67
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(641, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "Pearl4",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 56,
                    "stop": 67
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(642, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 67,
                    "stop": 68
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(643, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "Pearl6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 67,
                    "stop": 68
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(644, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.12871287128712872,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 68,
                    "stop": 81
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(645, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "Pearl6",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 10,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.12871287128712872,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 68,
                    "stop": 81
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(646, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 81,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(647, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "Quest71",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.009900990099009901,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 81,
                    "stop": 82
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(648, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 82,
                    "stop": 93
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(649, <EventBoxOutcomeModel>{
            "index": 36,
            "item": undefined,
            "family": "FoodG",
            "familyLow": 1,
            "familyHigh": 6,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.10891089108910891,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 82,
                    "stop": 93
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(650, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0297029702970297,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 93,
                    "stop": 96
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(651, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "CardsY22",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0297029702970297,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 93,
                    "stop": 96
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(652, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "EquipmentNametag34",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0594059405940594,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 96,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "500==a.engine.getGameAttribute(\"OptionsListAccount\")[25]"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(653, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "CardsY23",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": 1,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": undefined,
            "chance": 0.0594059405940594,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 102,
                    "whole": false,
                    "start": 96,
                    "stop": undefined
                }
            ],
            "picks": [],
            "states": [
                "!(500==a.engine.getGameAttribute(\"OptionsListAccount\")[25])"
            ],
            "grants": [],
            "box": "Quest117",
            "trigger": "GoldrushEventBox",
            "opensWith": "_customEvent_OpenEventBox3"
        }),
        new EventBoxOutcomeBase(654, <EventBoxOutcomeModel>{
            "index": 0,
            "item": undefined,
            "family": "CardsH",
            "familyLow": 1,
            "familyHigh": 16,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.18209099999999998,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 70
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "3!=u"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(655, <EventBoxOutcomeModel>{
            "index": 1,
            "item": undefined,
            "family": "CardsH",
            "familyLow": 1,
            "familyHigh": 16,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.219765,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 70
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "3!=u"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(656, <EventBoxOutcomeModel>{
            "index": 2,
            "item": undefined,
            "family": "CardsH",
            "familyLow": 1,
            "familyHigh": 16,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.226044,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 70
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "3!=u"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(657, <EventBoxOutcomeModel>{
            "index": 3,
            "item": undefined,
            "family": "CardsF",
            "familyLow": 24,
            "familyHigh": 33,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.08180899999999999,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 70,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "3!=u"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(658, <EventBoxOutcomeModel>{
            "index": 4,
            "item": undefined,
            "family": "CardsF",
            "familyLow": 24,
            "familyHigh": 33,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.098735,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 70,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "3!=u"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(659, <EventBoxOutcomeModel>{
            "index": 5,
            "item": undefined,
            "family": "CardsF",
            "familyLow": 24,
            "familyHigh": 33,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.101556,
            "ranges": [
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 70,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "3!=u"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(660, <EventBoxOutcomeModel>{
            "index": 6,
            "item": "CardsA15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.002612871287128713,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 0,
                    "stop": 1
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(661, <EventBoxOutcomeModel>{
            "index": 7,
            "item": "CardsA15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0031534653465346532,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 0,
                    "stop": 1
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(662, <EventBoxOutcomeModel>{
            "index": 8,
            "item": "CardsA15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0032435643564356436,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 0,
                    "stop": 1
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(663, <EventBoxOutcomeModel>{
            "index": 9,
            "item": "CardsZ15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.013064356435643564,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 6
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(664, <EventBoxOutcomeModel>{
            "index": 10,
            "item": "CardsZ15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.015767326732673267,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 6
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(665, <EventBoxOutcomeModel>{
            "index": 11,
            "item": "CardsZ15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.01621782178217822,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 6
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(666, <EventBoxOutcomeModel>{
            "index": 12,
            "item": "CardsZ9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.013064356435643564,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 6,
                    "stop": 11
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(667, <EventBoxOutcomeModel>{
            "index": 13,
            "item": "CardsZ9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.015767326732673267,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 6,
                    "stop": 11
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(668, <EventBoxOutcomeModel>{
            "index": 14,
            "item": "CardsZ9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.01621782178217822,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 6,
                    "stop": 11
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(669, <EventBoxOutcomeModel>{
            "index": 15,
            "item": "CardsZ16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.013064356435643564,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 11,
                    "stop": 16
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(670, <EventBoxOutcomeModel>{
            "index": 16,
            "item": "CardsZ16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.015767326732673267,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 11,
                    "stop": 16
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(671, <EventBoxOutcomeModel>{
            "index": 17,
            "item": "CardsZ16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.01621782178217822,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 11,
                    "stop": 16
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(672, <EventBoxOutcomeModel>{
            "index": 18,
            "item": "CardsZ10",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.01829009900990099,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 16,
                    "stop": 23
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(673, <EventBoxOutcomeModel>{
            "index": 19,
            "item": "CardsZ10",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.022074257425742577,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 16,
                    "stop": 23
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(674, <EventBoxOutcomeModel>{
            "index": 20,
            "item": "CardsZ10",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.022704950495049506,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 16,
                    "stop": 23
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(675, <EventBoxOutcomeModel>{
            "index": 21,
            "item": "CardsZ13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.01829009900990099,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 23,
                    "stop": 30
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(676, <EventBoxOutcomeModel>{
            "index": 22,
            "item": "CardsZ13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.022074257425742577,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 23,
                    "stop": 30
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(677, <EventBoxOutcomeModel>{
            "index": 23,
            "item": "CardsZ13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.022704950495049506,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 23,
                    "stop": 30
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(678, <EventBoxOutcomeModel>{
            "index": 24,
            "item": "CardsZ17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.026128712871287128,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 40
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(679, <EventBoxOutcomeModel>{
            "index": 25,
            "item": "CardsZ17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.031534653465346535,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 40
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(680, <EventBoxOutcomeModel>{
            "index": 26,
            "item": "CardsZ17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.03243564356435644,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 40
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(681, <EventBoxOutcomeModel>{
            "index": 27,
            "item": "CardsZ11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.03396732673267327,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 40,
                    "stop": 53
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(682, <EventBoxOutcomeModel>{
            "index": 28,
            "item": "CardsZ11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0409950495049505,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 40,
                    "stop": 53
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(683, <EventBoxOutcomeModel>{
            "index": 29,
            "item": "CardsZ11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.04216633663366337,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 40,
                    "stop": 53
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(684, <EventBoxOutcomeModel>{
            "index": 30,
            "item": "CardsZ18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0600960396039604,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 53,
                    "stop": 76
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(685, <EventBoxOutcomeModel>{
            "index": 31,
            "item": "CardsZ18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.07252970297029704,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 53,
                    "stop": 76
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(686, <EventBoxOutcomeModel>{
            "index": 32,
            "item": "CardsZ18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.07460198019801981,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 53,
                    "stop": 76
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(687, <EventBoxOutcomeModel>{
            "index": 33,
            "item": "CardsZ19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.041805940594059406,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 76,
                    "stop": 92
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(688, <EventBoxOutcomeModel>{
            "index": 34,
            "item": "CardsZ19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.05045544554455445,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 76,
                    "stop": 92
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(689, <EventBoxOutcomeModel>{
            "index": 35,
            "item": "CardsZ19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0518970297029703,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 76,
                    "stop": 92
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(690, <EventBoxOutcomeModel>{
            "index": 36,
            "item": "CardsZ20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.023515841584158415,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 92,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(691, <EventBoxOutcomeModel>{
            "index": 37,
            "item": "CardsZ20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.02838118811881188,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 92,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(692, <EventBoxOutcomeModel>{
            "index": 38,
            "item": "CardsZ20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.029192079207920794,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 92,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "9<c.randomInt(1,100)"
            ],
            "states": [
                "!(3!=u)"
            ],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(693, <EventBoxOutcomeModel>{
            "index": 39,
            "item": "CardsA15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.00025841584158415833,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 0,
                    "stop": 1
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(694, <EventBoxOutcomeModel>{
            "index": 40,
            "item": "CardsA15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0003118811881188117,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 0,
                    "stop": 1
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(695, <EventBoxOutcomeModel>{
            "index": 41,
            "item": "CardsA15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.00032079207920792063,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 0,
                    "stop": 1
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(696, <EventBoxOutcomeModel>{
            "index": 42,
            "item": "CardsZ15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0012920792079207915,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 6
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(697, <EventBoxOutcomeModel>{
            "index": 43,
            "item": "CardsZ15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0015594059405940586,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 6
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(698, <EventBoxOutcomeModel>{
            "index": 44,
            "item": "CardsZ15",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0016039603960396032,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 6
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(699, <EventBoxOutcomeModel>{
            "index": 45,
            "item": "CardsZ9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0012920792079207915,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 6,
                    "stop": 11
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(700, <EventBoxOutcomeModel>{
            "index": 46,
            "item": "CardsZ9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0015594059405940586,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 6,
                    "stop": 11
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(701, <EventBoxOutcomeModel>{
            "index": 47,
            "item": "CardsZ9",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0016039603960396032,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 6,
                    "stop": 11
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(702, <EventBoxOutcomeModel>{
            "index": 48,
            "item": "CardsZ16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0012920792079207915,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 11,
                    "stop": 16
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(703, <EventBoxOutcomeModel>{
            "index": 49,
            "item": "CardsZ16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0015594059405940586,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 11,
                    "stop": 16
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(704, <EventBoxOutcomeModel>{
            "index": 50,
            "item": "CardsZ16",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0016039603960396032,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 11,
                    "stop": 16
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(705, <EventBoxOutcomeModel>{
            "index": 51,
            "item": "CardsZ10",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0018089108910891083,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 16,
                    "stop": 23
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(706, <EventBoxOutcomeModel>{
            "index": 52,
            "item": "CardsZ10",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0021831683168316825,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 16,
                    "stop": 23
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(707, <EventBoxOutcomeModel>{
            "index": 53,
            "item": "CardsZ10",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.002245544554455445,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 16,
                    "stop": 23
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(708, <EventBoxOutcomeModel>{
            "index": 54,
            "item": "CardsZ13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0018089108910891083,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 23,
                    "stop": 30
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(709, <EventBoxOutcomeModel>{
            "index": 55,
            "item": "CardsZ13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0021831683168316825,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 23,
                    "stop": 30
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(710, <EventBoxOutcomeModel>{
            "index": 56,
            "item": "CardsZ13",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.002245544554455445,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 23,
                    "stop": 30
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(711, <EventBoxOutcomeModel>{
            "index": 57,
            "item": "CardsZ17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.002584158415841583,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 40
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(712, <EventBoxOutcomeModel>{
            "index": 58,
            "item": "CardsZ17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0031188118811881172,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 40
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(713, <EventBoxOutcomeModel>{
            "index": 59,
            "item": "CardsZ17",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0032079207920792064,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 40
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(714, <EventBoxOutcomeModel>{
            "index": 60,
            "item": "CardsZ11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.003359405940594058,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 40,
                    "stop": 53
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(715, <EventBoxOutcomeModel>{
            "index": 61,
            "item": "CardsZ11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.004054455445544553,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 40,
                    "stop": 53
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(716, <EventBoxOutcomeModel>{
            "index": 62,
            "item": "CardsZ11",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.004170297029702969,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 40,
                    "stop": 53
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(717, <EventBoxOutcomeModel>{
            "index": 63,
            "item": "CardsZ18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.0059435643564356416,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 53,
                    "stop": 76
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(718, <EventBoxOutcomeModel>{
            "index": 64,
            "item": "CardsZ18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.007173267326732671,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 53,
                    "stop": 76
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(719, <EventBoxOutcomeModel>{
            "index": 65,
            "item": "CardsZ18",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.007378217821782176,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 53,
                    "stop": 76
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(720, <EventBoxOutcomeModel>{
            "index": 66,
            "item": "CardsZ19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.004134653465346533,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 76,
                    "stop": 92
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(721, <EventBoxOutcomeModel>{
            "index": 67,
            "item": "CardsZ19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.004990099009900988,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 76,
                    "stop": 92
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(722, <EventBoxOutcomeModel>{
            "index": 68,
            "item": "CardsZ19",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.00513267326732673,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 76,
                    "stop": 92
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(723, <EventBoxOutcomeModel>{
            "index": 69,
            "item": "CardsZ20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(1,2)+1",
            "chance": 0.002325742574257425,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 92,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 1,
                    "stop": 30
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(724, <EventBoxOutcomeModel>{
            "index": 70,
            "item": "CardsZ20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(2,2)+1",
            "chance": 0.0028069306930693055,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 92,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 30,
                    "stop": 65
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        }),
        new EventBoxOutcomeBase(725, <EventBoxOutcomeModel>{
            "index": 71,
            "item": "CardsZ20",
            "family": undefined,
            "familyLow": undefined,
            "familyHigh": undefined,
            "familyExcept": [],
            "itemComputed": undefined,
            "monster": undefined,
            "spawns": false,
            "quantity": undefined,
            "quantityLow": undefined,
            "quantityHigh": undefined,
            "quantityComputed": "t*Math.pow(3,2)+1",
            "chance": 0.0028871287128712864,
            "ranges": [
                {
                    "drawLow": 0,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 92,
                    "stop": undefined
                },
                {
                    "drawLow": 1,
                    "drawHigh": 100,
                    "whole": true,
                    "start": 65,
                    "stop": undefined
                }
            ],
            "picks": [
                "!(9<c.randomInt(1,100))"
            ],
            "states": [],
            "grants": [],
            "box": "CardPack6",
            "trigger": "OpenW5Pack",
            "opensWith": "_customEvent_OpenEventBox"
        })    
]
}
