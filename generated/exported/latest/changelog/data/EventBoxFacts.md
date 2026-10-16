# Event Box Facts — Events

1.22 → 1.23. *added whole, 799 rows.*

| | What | Was | Is now |
| --- | --- | --- | --- |
| **new** | **Quest49:0** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:1** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 5 |
| | Quantity high | -- | 9 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": "<", "value": 500}, {"slot": 25, "compari… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:2** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 5 |
| | Quantity high | -- | 9 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": "<", "value": 500}, {"slot": 25, "compari… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:3** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(500>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:4** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(500>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:5** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:6** | | |
| | Item | -- | FoodG13 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 3 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:7** | | |
| | Item | -- | FoodG13 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 3 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:8** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.15151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:9** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.15151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:10** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.15151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:11** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:12** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:13** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:14** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:15** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:16** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:17** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:18** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:19** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:20** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:21** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:22** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:23** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.027272727272727303 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:24** | | |
| | Item | -- | Quest71 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.027272727272727303 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:25** | | |
| | Item | -- | Quest71 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.027272727272727303 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:26** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:27** | | |
| | Item | -- | Ht |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:28** | | |
| | Item | -- | Ht |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:29** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:30** | | |
| | Item | -- | EquipmentHats63 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:31** | | |
| | Item | -- | EquipmentHats63 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:32** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:33** | | |
| | Item | -- | EquipmentHats46 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:34** | | |
| | Item | -- | EquipmentHats46 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.3, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:35** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:36** | | |
| | Item | -- | EquipmentHats120 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:37** | | |
| | Item | -- | EquipmentHats120 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.4, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:38** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:39** | | |
| | Item | -- | EquipmentHats110 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:40** | | |
| | Item | -- | EquipmentHats110 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:41** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.00020202020202016182 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.6, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:42** | | |
| | Item | -- | EquipmentNametag8 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.00020202020202016182 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.6, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:43** | | |
| | Item | -- | EquipmentNametag8 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.00020202020202016182 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.6, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:44** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0018181818181818154 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.62, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:45** | | |
| | Item | -- | EquipmentHats121 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0018181818181818154 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.62, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:46** | | |
| | Item | -- | EquipmentHats121 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0018181818181818154 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.62, "stop… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:47** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.002020202020202049 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.8, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:48** | | |
| | Item | -- | EquipmentHats139 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.002020202020202049 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.8, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:49** | | |
| | Item | -- | EquipmentHats139 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.002020202020202049 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.8, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:50** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 59, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:51** | | |
| | Item | -- | Gfoodcoupon |
| | Quantity | -- | 2 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 59, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:52** | | |
| | Item | -- | Gfoodcoupon |
| | Quantity | -- | 2 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 59, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:53** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:54** | | |
| | Item | -- | Quest50 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:55** | | |
| | Item | -- | Quest50 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:56** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:57** | | |
| | Family | -- | Pearl |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:58** | | |
| | Family | -- | Pearl |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:59** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 80, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:60** | | |
| | Family | -- | Pearl |
| | Family low | -- | 4 |
| | Family high | -- | 5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 80, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:61** | | |
| | Family | -- | Pearl |
| | Family low | -- | 4 |
| | Family high | -- | 5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 80, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:62** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:63** | | |
| | Family | -- | FoodG |
| | Family low | -- | 1 |
| | Family high | -- | 6 |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:64** | | |
| | Family | -- | FoodG |
| | Family low | -- | 1 |
| | Family high | -- | 6 |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:65** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:66** | | |
| | Item | -- | StoneAeB |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:67** | | |
| | Item | -- | StoneAeB |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:68** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 95, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:69** | | |
| | Family | -- | CardsY |
| | Family low | -- | 11 |
| | Family high | -- | 12 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 95, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:70** | | |
| | Family | -- | CardsY |
| | Family low | -- | 11 |
| | Family high | -- | 12 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 95, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:71** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:72** | | |
| | Item | -- | StoneT1eb |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:73** | | |
| | Item | -- | StoneT1eb |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:74** | | |
| | Item | -- | EquipmentNametag21 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:75** | | |
| | Item | -- | StoneWeb |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest49:76** | | |
| | Item | -- | StoneWeb |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest49 |
| | Trigger | -- | OpenSummerCooler |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest50:0** | | |
| | Monster | -- | crabcakeB |
| | Spawns | -- | True |
| | Chance | -- | 0.5 |
| | Picks | -- | 1) 2==c.randomInt(1,2) |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 73!=a.engine… |
| | Box | -- | Quest50 |
| | Trigger | -- | OpenSummerOyster |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Spawned | -- | {"hp": {"add": 0, "mul": 1, "power": 2.4}, "exp": {"add": 0, "mul": 3… |
| **new** | **Quest50:1** | | |
| | Monster | -- | shovelY |
| | Spawns | -- | True |
| | Chance | -- | 0.5 |
| | Picks | -- | 1) !(2==c.randomInt(1,2)) |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 73!=a.engine… |
| | Box | -- | Quest50 |
| | Trigger | -- | OpenSummerOyster |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Spawned | -- | {"hp": {"add": 0, "mul": 1, "power": 2.4}, "exp": {"add": 0, "mul": 3… |
| **new** | **Quest43:0** | | |
| | Monster | -- | sheepB |
| | Spawns | -- | True |
| | Chance | -- | 0.37 |
| | Picks | -- | 1) 38>c.randomInt(1,100) |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 73!=a.engine… |
| | Box | -- | Quest43 |
| | Trigger | -- | EasterCandyBunny |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Spawned | -- | {"hp": {"add": 0, "mul": 1, "power": 2.4}, "exp": {"add": 0, "mul": 3… |
| **new** | **Quest43:1** | | |
| | Monster | -- | snakeY |
| | Spawns | -- | True |
| | Chance | -- | 0.63 |
| | Picks | -- | 1) !(38>c.randomInt(1,100)) |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 73!=a.engine… |
| | Box | -- | Quest43 |
| | Trigger | -- | EasterCandyBunny |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Spawned | -- | {"hp": {"add": 0, "mul": 1, "power": 2.4}, "exp": {"add": 0, "mul": 3… |
| **new** | **Quest44:0** | | |
| | Item | -- | mushG |
| | Spawns | -- | True |
| | Chance | -- | 0.37 |
| | Ranges 1 | -- | {"drawLow": 0, "drawHigh": 100, "whole": false, "start": 0, "stop": 3… |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest44 |
| | Trigger | -- | EasterGoldEgg |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest44:1** | | |
| | Item | -- | babayaga |
| | Spawns | -- | True |
| | Chance | -- | 0.21 |
| | Ranges 1 | -- | {"drawLow": 0, "drawHigh": 100, "whole": false, "start": 37, "stop": … |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest44 |
| | Trigger | -- | EasterGoldEgg |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest44:2** | | |
| | Item | -- | babaHour |
| | Spawns | -- | True |
| | Chance | -- | 0.12 |
| | Ranges 1 | -- | {"drawLow": 0, "drawHigh": 100, "whole": false, "start": 58, "stop": … |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest44 |
| | Trigger | -- | EasterGoldEgg |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest44:3** | | |
| | Item | -- | poopBig |
| | Spawns | -- | True |
| | Chance | -- | 0.17 |
| | Ranges 1 | -- | {"drawLow": 0, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest44 |
| | Trigger | -- | EasterGoldEgg |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest44:4** | | |
| | Item | -- | mini3a |
| | Spawns | -- | True |
| | Chance | -- | 0.03 |
| | Ranges 1 | -- | {"drawLow": 0, "drawHigh": 100, "whole": false, "start": 87, "stop": … |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest44 |
| | Trigger | -- | EasterGoldEgg |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest44:5** | | |
| | Item | -- | babaMummy |
| | Spawns | -- | True |
| | Chance | -- | 0.1 |
| | Ranges 1 | -- | {"drawLow": 0, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest44 |
| | Trigger | -- | EasterGoldEgg |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest39:0** | | |
| | Monster | -- | slimeR |
| | Spawns | -- | True |
| | Chance | -- | 1 |
| | States | -- | 1) -1==c.getCurrentSceneName().indexOf("Colosseum") · 2) 1!=a.engine.… |
| | Box | -- | Quest39 |
| | Trigger | -- | OpenLoveLetter |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Spawned | -- | {"hp": {"add": 0, "mul": 1, "power": 2.4}, "exp": {"add": 0, "mul": 3… |
| **new** | **Quest40:0** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.18811881188118812 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:1** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 7 |
| | Quantity high | -- | 11 |
| | Chance | -- | 0.18811881188118812 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": "<", "value": 500}, {"slot": 25, "compari… |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:2** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 2 |
| | Quantity high | -- | 4 |
| | Chance | -- | 0.18811881188118812 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(500>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:3** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06930693069306931 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:4** | | |
| | Item | -- | Pearl2 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.06930693069306931 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:5** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.07920792079207921 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 27, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:6** | | |
| | Item | -- | Pearl1 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.07920792079207921 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 27, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:7** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1188118811881188 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 35, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:8** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1188118811881188 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 35, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:9** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.039603960396039604 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 47, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:10** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.039603960396039604 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 47, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:11** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.034653465346534656 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 51, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:12** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.034653465346534656 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 51, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:13** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0069306930693069585 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 54.5, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:14** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0069306930693069585 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 54.5, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:15** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.002970297029702942 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.2, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:16** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.002970297029702942 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.2, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:17** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:18** | | |
| | Item | -- | EquipmentHats51 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:19** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.6, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:20** | | |
| | Item | -- | EquipmentHats128 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.6, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:21** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099009337 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.7, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:22** | | |
| | Item | -- | EquipmentHats129 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099009337 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.7, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:23** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.8, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:24** | | |
| | Item | -- | EquipmentHats47 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.8, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:25** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.9, "stop"… |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:26** | | |
| | Item | -- | EquipmentHats48 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0009900990099010042 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 55.9, "stop"… |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:27** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10891089108910891 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 56, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:28** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10891089108910891 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 56, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:29** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.009900990099009901 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 67, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:30** | | |
| | Item | -- | Pearl6 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.009900990099009901 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 67, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:31** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.12871287128712872 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 68, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:32** | | |
| | Item | -- | Pearl6 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.12871287128712872 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 68, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:33** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.009900990099009901 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 81, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:34** | | |
| | Item | -- | Quest71 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.009900990099009901 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 81, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:35** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10891089108910891 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:36** | | |
| | Family | -- | FoodEvent |
| | Family low | -- | 5 |
| | Family high | -- | 8 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10891089108910891 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:37** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.019801980198019802 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 93, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:38** | | |
| | Item | -- | CardsY4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.019801980198019802 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 93, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:39** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0297029702970297 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 95, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:40** | | |
| | Item | -- | CardsY15 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0297029702970297 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 95, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:41** | | |
| | Item | -- | EquipmentNametag32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.039603960396039604 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) 500==a.engine.getGameAttribute("OptionsListAccount")[25] |
| | Account tests 1 | -- | {"slot": 25, "comparison": "==", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest40:42** | | |
| | Item | -- | CardsY5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.039603960396039604 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 102, "whole": false, "start": 98, "stop": … |
| | States | -- | 1) !(500==a.engine.getGameAttribute("OptionsListAccount")[25]) |
| | Account tests 1 | -- | {"slot": 25, "comparison": "!=", "value": 500} |
| | Box | -- | Quest40 |
| | Trigger | -- | OpenChocoBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest70:0** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": -… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:1** | | |
| | Item | -- | Quest50 |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": -… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:2** | | |
| | Item | -- | Quest50 |
| | Quantity | -- | 1 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": -… |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:3** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.4444444444444444 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 4… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:4** | | |
| | Item | -- | PremiumGem |
| | Quantity | -- | 2 |
| | Chance | -- | 0.4444444444444444 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 4… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:5** | | |
| | Item | -- | PremiumGem |
| | Quantity | -- | 2 |
| | Chance | -- | 0.4444444444444444 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 4… |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:6** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.1717171717171717 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:7** | | |
| | Item | -- | Quest71 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.1717171717171717 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:8** | | |
| | Item | -- | Quest71 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.1717171717171717 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:9** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.09090909090909091 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 62, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:10** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09090909090909091 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 62, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:11** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09090909090909091 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 62, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:12** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.0707070707070707 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:13** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0707070707070707 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:14** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0707070707070707 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:15** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 78, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:16** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 78, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:17** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 78, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:18** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:19** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:20** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:21** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 86, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:22** | | |
| | Item | -- | Pearl5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 86, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:23** | | |
| | Item | -- | Pearl5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 86, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:24** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:25** | | |
| | Item | -- | StoneWeb |
| | Quantity | -- | 1 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:26** | | |
| | Item | -- | StoneWeb |
| | Quantity | -- | 1 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:27** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 91.5, "stop"… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:28** | | |
| | Item | -- | StoneT1eb |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 91.5, "stop"… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:29** | | |
| | Item | -- | StoneT1eb |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 91.5, "stop"… |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:30** | | |
| | Family | -- | CardsY |
| | Family high | -- | 9 |
| | Quantity | -- | 5 |
| | Chance | -- | 0.05555555555555555 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 94.5, "stop"… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) .5>c.asNumber(a.engine.… |
| | Account tests 1 | -- | {"slot": 67, "comparison": "<", "value": 0.5} |
| | Account settings 1 | -- | {"slot": 67, "value": 2} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:31** | | |
| | Item | -- | StoneAeB |
| | Quantity | -- | 1 |
| | Chance | -- | 0.05555555555555555 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 94.5, "stop"… |
| | States | -- | 1) "On"==""+p._customBlock_eventStatus() · 2) !(.5>c.asNumber(a.engin… |
| | Account tests 1 | -- | {"slot": 67, "comparison": ">=", "value": 0.5} |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest70:32** | | |
| | Item | -- | StoneAeB |
| | Quantity | -- | 1 |
| | Chance | -- | 0.05555555555555555 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 94.5, "stop"… |
| | States | -- | 1) !("On"==""+p._customBlock_eventStatus()) |
| | Box | -- | Quest70 |
| | Trigger | -- | iOSbox |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:0** | | |
| | Family | -- | CardsY |
| | Family high | -- | 2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.16161616161616163 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 1… |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:1** | | |
| | Item | -- | CardsY14 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 17, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:2** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.20202020202020202 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 23, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:3** | | |
| | Item | -- | StoneHelm1b |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1111111111111111 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 43, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:4** | | |
| | Item | -- | StoneT1e |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1111111111111111 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:5** | | |
| | Item | -- | FoodEvent1 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:6** | | |
| | Item | -- | FoodEvent2 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:7** | | |
| | Item | -- | FoodEvent3 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 77, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:8** | | |
| | Item | -- | FoodEvent4 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 83, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest64:9** | | |
| | Item | -- | PremiumGem |
| | Quantity | -- | 5 |
| | Chance | -- | 0.1111111111111111 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 89, "stop": … |
| | Box | -- | Quest64 |
| | Trigger | -- | Xmas2021 |
| | Opens with | -- | _customEvent_OpenEventBox |
| **new** | **Quest75:0** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:1** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": ">", "value": 600}, {"slot": 25, "compari… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:2** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": ">", "value": 600}, {"slot": 25, "compari… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:3** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 4 |
| | Quantity high | -- | 6 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:4** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 4 |
| | Quantity high | -- | 6 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:5** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 7 |
| | Quantity high | -- | 9 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:6** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 7 |
| | Quantity high | -- | 9 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:7** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:8** | | |
| | Family | -- | Pearl |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:9** | | |
| | Family | -- | Pearl |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:10** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.15151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:11** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.15151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:12** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.15151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:13** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:14** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:15** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:16** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:17** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:18** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:19** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:20** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:21** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:22** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:23** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:24** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:25** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09595959595959595 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:26** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09595959595959595 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:27** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09595959595959595 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:28** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:29** | | |
| | Item | -- | Pearl5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:30** | | |
| | Item | -- | Pearl5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:31** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:32** | | |
| | Item | -- | ResetCompleted |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:33** | | |
| | Item | -- | ResetCompleted |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:34** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:35** | | |
| | Item | -- | ResetCompletedS |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:36** | | |
| | Item | -- | ResetCompletedS |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.1, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:37** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:38** | | |
| | Item | -- | ResetBox |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:39** | | |
| | Item | -- | ResetBox |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.2, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:40** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:41** | | |
| | Item | -- | ClassSwap |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:42** | | |
| | Item | -- | ClassSwap |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.3, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:43** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:44** | | |
| | Item | -- | EquipmentHats56 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:45** | | |
| | Item | -- | EquipmentHats56 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.4, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:46** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:47** | | |
| | Item | -- | EquipmentHats32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:48** | | |
| | Item | -- | EquipmentHats32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:49** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.6, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:50** | | |
| | Item | -- | EquipmentHats38 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.6, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:51** | | |
| | Item | -- | EquipmentHats38 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.6, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:52** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.013131313131313103 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.7, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:53** | | |
| | Item | -- | FoodEvent2 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.013131313131313103 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.7, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:54** | | |
| | Item | -- | FoodEvent2 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.013131313131313103 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.7, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:55** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:56** | | |
| | Item | -- | FoodEvent4 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:57** | | |
| | Item | -- | FoodEvent4 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 71, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:58** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 73, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:59** | | |
| | Family | -- | FoodG |
| | Family low | -- | 1 |
| | Family high | -- | 5 |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 73, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:60** | | |
| | Family | -- | FoodG |
| | Family low | -- | 1 |
| | Family high | -- | 5 |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 73, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:61** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:62** | | |
| | Family | -- | CardsY |
| | Family high | -- | 5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:63** | | |
| | Family | -- | CardsY |
| | Family high | -- | 5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:64** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 97, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:65** | | |
| | Item | -- | CardsY16 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 97, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:66** | | |
| | Item | -- | CardsY16 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 97, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:67** | | |
| | Item | -- | EquipmentNametag5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:68** | | |
| | Item | -- | CardsY17 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest75:69** | | |
| | Item | -- | CardsY17 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.015151515151515152 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 98.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest75 |
| | Trigger | -- | OpenSpringBox |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:0** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:1** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 2 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": ">", "value": 600}, {"slot": 25, "compari… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:2** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 2 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": ">", "value": 600}, {"slot": 25, "compari… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:3** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:4** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 3 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:5** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 8 |
| | Quantity high | -- | 10 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:6** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 8 |
| | Quantity high | -- | 10 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(600<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 600}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:7** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:8** | | |
| | Family | -- | Pearl |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:9** | | |
| | Family | -- | Pearl |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 25 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:10** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 25, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:11** | | |
| | Item | -- | Gfoodcoupon |
| | Quantity | -- | 5 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 25, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:12** | | |
| | Item | -- | Gfoodcoupon |
| | Quantity | -- | 5 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 25, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:13** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1414141414141414 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 31, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:14** | | |
| | Item | -- | Timecandy1 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.1414141414141414 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 31, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:15** | | |
| | Item | -- | Timecandy1 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.1414141414141414 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 31, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:16** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:17** | | |
| | Item | -- | Timecandy2 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:18** | | |
| | Item | -- | Timecandy2 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:19** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:20** | | |
| | Item | -- | Timecandy3 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:21** | | |
| | Item | -- | Timecandy3 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 50, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:22** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:23** | | |
| | Item | -- | Timecandy4 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:24** | | |
| | Item | -- | Timecandy4 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.010101010101010102 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:25** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:26** | | |
| | Item | -- | Timecandy5 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:27** | | |
| | Item | -- | Timecandy5 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 2 |
| | Chance | -- | 0.005050505050505051 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:28** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09595959595959595 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:29** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09595959595959595 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:30** | | |
| | Item | -- | Pearl4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.09595959595959595 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:31** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:32** | | |
| | Item | -- | Pearl5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:33** | | |
| | Item | -- | Pearl5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.04040404040404041 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:34** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:35** | | |
| | Item | -- | ResetCompleted |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:36** | | |
| | Item | -- | ResetCompleted |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:37** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:38** | | |
| | Item | -- | ResetCompletedS |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:39** | | |
| | Item | -- | ResetCompletedS |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.1, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:40** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:41** | | |
| | Item | -- | ResetBox |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:42** | | |
| | Item | -- | ResetBox |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.2, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:43** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:44** | | |
| | Item | -- | ClassSwap |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:45** | | |
| | Item | -- | ClassSwap |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010962 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.3, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:46** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0007070707070706382 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:47** | | |
| | Item | -- | EquipmentHats31 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0007070707070706382 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:48** | | |
| | Item | -- | EquipmentHats31 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0007070707070706382 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.4, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:49** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0007070707070707817 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.47, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:50** | | |
| | Item | -- | EquipmentHats32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0007070707070707817 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.47, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:51** | | |
| | Item | -- | EquipmentHats32 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0007070707070707817 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.47, "stop… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:52** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.54, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:53** | | |
| | Item | -- | EquipmentHats85 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.54, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:54** | | |
| | Item | -- | EquipmentHats85 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.54, "stop… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:55** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0030303030303030017 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.64, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:56** | | |
| | Item computed | -- | "EquipmentHats"+Math.round(86+c.randomInt(0,2)) |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0030303030303030017 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.64, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:57** | | |
| | Item computed | -- | "EquipmentHats"+Math.round(86+c.randomInt(0,2)) |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0030303030303030017 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.64, "stop… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:58** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.14202020202020205 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.94, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:59** | | |
| | Item | -- | ExpBalloon1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.14202020202020205 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.94, "stop… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:60** | | |
| | Item | -- | ExpBalloon1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.14202020202020205 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 69.94, "stop… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:61** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 84, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:62** | | |
| | Item | -- | ExpBalloon2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 84, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:63** | | |
| | Item | -- | ExpBalloon2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 84, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:64** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:65** | | |
| | Item | -- | ExpBalloon3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:66** | | |
| | Item | -- | ExpBalloon3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 90, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:67** | | |
| | Item | -- | EquipmentNametag9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.08080808080808081 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:68** | | |
| | Item | -- | CardsY18 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.08080808080808081 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest79:69** | | |
| | Item | -- | CardsY18 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.08080808080808081 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest79 |
| | Trigger | -- | OpenSummerCooler2 |
| | Opens with | -- | _customEvent_OpenEventBox |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:0** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:1** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 3 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": ">", "value": 500}, {"slot": 25, "compari… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:2** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 3 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) 500<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25]… |
| | Account tests | -- | [{"slot": 25, "comparison": ">", "value": 500}, {"slot": 25, "compari… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:3** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 15 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(500<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:4** | | |
| | Item | -- | PremiumGem |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 15 |
| | Chance | -- | 0.1919191919191919 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 2… |
| | States | -- | 1) !(500<c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[2… |
| | Account tests | -- | [{"slot": 25, "comparison": "<=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:5** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:6** | | |
| | Item | -- | FoodG13 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:7** | | |
| | Item | -- | FoodG13 |
| | Quantity low | -- | 1 |
| | Quantity high | -- | 5 |
| | Chance | -- | 0.10101010101010101 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 20, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:8** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:9** | | |
| | Item | -- | Timecandy6 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:10** | | |
| | Item | -- | Timecandy6 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:11** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1505050505050505 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:12** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1505050505050505 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:13** | | |
| | Item | -- | Timecandy1 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.1505050505050505 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 30.1, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:14** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:15** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:16** | | |
| | Item | -- | Timecandy2 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 45, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:17** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.03535353535353535 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 51, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:18** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.03535353535353535 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 51, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:19** | | |
| | Item | -- | Timecandy3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.03535353535353535 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 51, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:20** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0070707070707071 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:21** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0070707070707071 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:22** | | |
| | Item | -- | Timecandy4 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0070707070707071 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 54.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:23** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0030303030303030017 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:24** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0030303030303030017 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:25** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0030303030303030017 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.2, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:26** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.026262626262626276 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:27** | | |
| | Family | -- | ExpBalloon |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.026262626262626276 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:28** | | |
| | Family | -- | ExpBalloon |
| | Family low | -- | 1 |
| | Family high | -- | 3 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.026262626262626276 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 55.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:29** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:30** | | |
| | Item | -- | EquipmentHats135 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.1, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:31** | | |
| | Item | -- | EquipmentHats135 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.1, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:32** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:33** | | |
| | Item | -- | EquipmentHats108 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:34** | | |
| | Item | -- | EquipmentHats108 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.2, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:35** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:36** | | |
| | Item | -- | EquipmentHats133 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.3, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:37** | | |
| | Item | -- | EquipmentHats133 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.3, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:38** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:39** | | |
| | Item | -- | EquipmentHats134 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.4, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:40** | | |
| | Item | -- | EquipmentHats134 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.4, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:41** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:42** | | |
| | Item | -- | EquipmentHats117 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:43** | | |
| | Item | -- | EquipmentHats117 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:44** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.6, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:45** | | |
| | Item | -- | EquipmentHats115 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.6, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:46** | | |
| | Item | -- | EquipmentHats115 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.6, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:47** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.7, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:48** | | |
| | Item | -- | EquipmentHats116 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.7, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:49** | | |
| | Item | -- | EquipmentHats116 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101009526 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.7, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:50** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.8, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:51** | | |
| | Item | -- | EquipmentHats109 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.8, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:52** | | |
| | Item | -- | EquipmentHats109 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.8, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:53** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.9, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:54** | | |
| | Item | -- | EquipmentHats80 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.9, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:55** | | |
| | Item | -- | EquipmentHats80 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0010101010101010244 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 58.9, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:56** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 59, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:57** | | |
| | Item | -- | Gfoodcoupon |
| | Quantity | -- | 2 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 59, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:58** | | |
| | Item | -- | Gfoodcoupon |
| | Quantity | -- | 2 |
| | Chance | -- | 0.06060606060606061 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 59, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:59** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:60** | | |
| | Item | -- | FoodEvent4 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:61** | | |
| | Item | -- | FoodEvent4 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:62** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:63** | | |
| | Item | -- | FoodEvent2 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:64** | | |
| | Item | -- | FoodEvent2 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 70, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:65** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 75, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:66** | | |
| | Item | -- | Pearl1 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 75, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:67** | | |
| | Item | -- | Pearl1 |
| | Quantity | -- | 10 |
| | Chance | -- | 0.050505050505050504 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 75, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:68** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 80, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:69** | | |
| | Family | -- | Pearl |
| | Family low | -- | 4 |
| | Family high | -- | 5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 80, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:70** | | |
| | Family | -- | Pearl |
| | Family low | -- | 4 |
| | Family high | -- | 5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.020202020202020204 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 80, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:71** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:72** | | |
| | Item | -- | CardsY19 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:73** | | |
| | Item | -- | CardsY19 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.030303030303030304 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 82, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:74** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0707070707070707 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 85, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:75** | | |
| | Item | -- | CardsY24 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0707070707070707 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 85, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:76** | | |
| | Item | -- | CardsY24 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.0707070707070707 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 85, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:77** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.045454545454545456 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:78** | | |
| | Family | -- | CardsY |
| | Family low | -- | 6 |
| | Family high | -- | 9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.045454545454545456 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:79** | | |
| | Family | -- | CardsY |
| | Family low | -- | 6 |
| | Family high | -- | 9 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.045454545454545456 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 92, "stop": … |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:80** | | |
| | Item | -- | EquipmentNametag35 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.03535353535353535 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 96.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Account settings 1 | -- | {"slot": 25, "value": 1001} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:81** | | |
| | Item | -- | CardsY24 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.03535353535353535 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 96.5, "stop"… |
| | States | -- | 1) 500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25… |
| | Account tests | -- | [{"slot": 25, "comparison": ">=", "value": 500}, {"slot": 25, "compar… |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest85:82** | | |
| | Item | -- | CardsY24 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.03535353535353535 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 96.5, "stop"… |
| | States | -- | 1) !(500<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[… |
| | Account tests 1 | -- | {"slot": 25, "comparison": "<", "value": 500} |
| | Box | -- | Quest85 |
| | Trigger | -- | 3rdYearAnni |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| | Counter | -- | {"slot": 25, "beforeRoll": true} |
| **new** | **Quest91:0** | | |
| | Item | -- | Quest89 |
| | Quantity | -- | 2 |
| | Chance | -- | 0.1717171717171717 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 1, "stop": 1… |
| | Box | -- | Quest91 |
| | Trigger | -- | OpenGiftmasGold24 |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| **new** | **Quest91:1** | | |
| | Item | -- | Quest89 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.47474747474747475 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 18, "stop": … |
| | Box | -- | Quest91 |
| | Trigger | -- | OpenGiftmasGold24 |
| | Opens with | -- | _customEvent_OpenEventBox2 |
| **new** | **Quest91:2** | | |
| | Item | -- | Timecandy5 |
| | Quantity | -- | 1 |
| | Chance | -- | 0.08080808080808081 |
| | Ranges 1 | -- | {"drawLow": 1, "drawHigh": 100, "whole": false, "start": 65, "stop": … |
| | Box | -- | Quest91 |
| | Trigger | -- | OpenGiftmasGold24 |
| | Opens with | -- | _customEvent_OpenEventBox2 |

…and 399 more, not listed.
