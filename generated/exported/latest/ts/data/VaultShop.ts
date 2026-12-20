import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { MineheadGlimboTradeModel } from '../model/mineheadGlimboTradeModel';
import { RulePriceModel } from '../model/rulePriceModel';
import { VaultMostUpgradeModel } from '../model/vaultMostUpgradeModel';
import { VaultShopRowModel } from '../model/vaultShopRowModel';

export class VaultShopRowBase { constructor(public index: number, public data: VaultShopRowModel) { } }



export const initVaultShop = () => {
    return [    
        new VaultShopRowBase(0, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bigger_Damage"),
            "baseCost": 8,
            "costScaling": 1.025,
            "maxLevel": 500,
            "value": 1,
            "unlockRequirement": 0,
            "description": new GameText("+{_Damage._Monsters_hate_this_upgrade!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": [
                [
                    1,
                    25
                ],
                [
                    1,
                    50
                ],
                [
                    1,
                    100
                ]
            ],
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "i=w._customBlock_TotalStats(\"\"+h.string(i.h[s][0]))*(1+(k._customBlock_GetTalentNumber(1,95)+(k._customBlock_GetTalentNumber(1,455)+k._customBlock_GetTalentNumber(1,20))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W6)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A6)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M6))))/100),t.h.DamageDealtSTATtype=i,i=[],(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\")).h.DamageDealtLIST=i,a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST.push(Math.pow((w._customBlock_TotalStats(\"Weapon_Power\")*(1+(k._customBlock_GetTalentNumber(1,97)+(k._customBlock_GetTalentNumber(1,277)+(k._customBlock_GetTalentNumber(1,457)+m._customBlock_Holes(\"CosmoBonusQTY\",2,4))))/100)+k._customBlock_GetTalentNumber(1,5))/3,2)+(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype)+p._customBlock_GoldFoodBonuses(\"BaseDamage\")+Math.min(150,2*w._customBlock_TotalStats(\"Weapon_Power\")+c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype)))+(q._customBlock_ArcadeBonus(0)+(m._customBlock_Summoning(\"OwlBonuses\",1,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",0,0)+m._customBlock_Summoning(\"VaultUpgBonus\",20,0)*m._customBlock_Summoning(\"VaultKillzTotal\",5,0))))),a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0]=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])+(k._customBlock_StampBonusOfTypeX(\"BaseDmg\")+v._customBlock_EtcBonuses(\"16\")+w._customBlock_ArbitraryCode(\"StatueBonusGiven0\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.basedmg)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.bdmgHP)*k._customBlock_getLOG(Math.max(w._customBlock_PlayerHPmax()-250,1))+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.bdmgSPD)*(k._customBlock_Log2(Math.max(w._customBlock_PlayerSpeedBonus()-.1,0))/.25)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.bdmgMP)*k._customBlock_getLOG(Math.max(w._customBlock_PlayerMPmax()-150,1))+(v._customBlock_CardBonusREAL(4)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",4,0)+(w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"fallEvent2\")+m._customBlock_Stuff2(\"ResFund_BonTOT\",4,0)))))))),4e3<c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])&&(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0]=4e3+Math.max(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])-4e3,.91),0),15e3<c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])&&(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0]=15e3+Math.max(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])-15e3,.84),0))),a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DDoTdn=0,t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=new l,t.h.DDoTmap=i,e=0"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 0
            },
            "index": 0,
            "raisedMax": 535,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 10965726321.493359
        }),
        new VaultShopRowBase(1, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Natural_Talent"),
            "baseCost": 14,
            "costScaling": 1.15,
            "maxLevel": 200,
            "value": 1,
            "unlockRequirement": 7,
            "description": new GameText("+{_Talent_Points._Go_spend_them!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("These_talent_points_are_just_for_the_1st_Tab.")
            ],
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.TalentDL2.push(Math.floor(3*(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])-1)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDL[0])+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDLbonus[0])+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Tab1Pts)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.TalPts1)+(k._customBlock_StampBonusOfTypeX(\"Talent1\")+(5*q._customBlock_AchieveStatus(54)+(q._customBlock_FlurboShop(1)+(q._customBlock_ArcadeBonus(16)+(6*q._customBlock_AchieveStatus(216)+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",10,-1)+(m._customBlock_Summoning(\"VaultUpgBonus\",1,0)+(m._customBlock_Companions(20)+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[436])))))))))))))-c.asNumber(e[0])))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 1
            },
            "index": 1,
            "raisedMax": 235,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.9547349927354157e+17
        }),
        new VaultShopRowBase(2, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Monster_Tax"),
            "baseCost": 10,
            "costScaling": 1.05,
            "maxLevel": 500,
            "value": 2,
            "unlockRequirement": 13,
            "description": new GameText("+{%_Coins_dropped_by_Monsters."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Total_Coin_Bonus_from@all@sources;~x"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)"
            ],
            "trade": {
                "index": 0,
                "item": "Coral3",
                "costGrowth": 1.06,
                "vaultUpgrade": 2,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 2
            },
            "index": 2,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(3, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Wicked_Smart"),
            "baseCost": 15,
            "costScaling": 1.2,
            "maxLevel": 500,
            "value": 2,
            "unlockRequirement": 42,
            "description": new GameText("+{%_Class_EXP_Gain."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Leveling_up_gives_you_Talent_Pts!"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "i=m._customBlock_Windwalker(\"CompassBonus\",51,0)+(m._customBlock_Holes(\"B_UPG\",47,0)+(w._customBlock_ExpMulti(999)+(m._customBlock_Summoning(\"GrimoireUpgBonus\",24,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",3,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",35,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[345]))+m._customBlock_Holes(\"B_UPG\",83,40))))))"
            ],
            "trade": {
                "index": 1,
                "item": "Pearl6",
                "costGrowth": 1.005,
                "vaultUpgrade": 3,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 3
            },
            "index": 3,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(4, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bullseye"),
            "baseCost": 25,
            "costScaling": 1.15,
            "maxLevel": 500,
            "value": 1,
            "unlockRequirement": 49,
            "description": new GameText("+{_Accuracy._Useful_when_you_start_missing!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("As_a_Beginner_you..._wait,_why_are_you_a_beginner?_Go_get_a_class!"),
                new GameText("As_a_Warrior,_you_get_most_of_your_Accuracy_from_the_WIS_stat!"),
                new GameText("As_an_Archer,_you_get_most_of_your_Accuracy_from_the_STR_stat!"),
                new GameText("As_a_Mage,_you_get_most_of_your_Accuracy_from_the_AGI_stat!")
            ],
            "reads": [
                "(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=2+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.baseACC)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.acc)+(v._customBlock_CardBonusREAL(23)+v._customBlock_EtcBonuses(\"28\")+p._customBlock_GoldFoodBonuses(\"BaseAcc\"))+(k._customBlock_StampBonusOfTypeX(\"BaseAcc\")+m._customBlock_Summoning(\"VaultUpgBonus\",4,0)))+c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.TotalStatsDN),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP.h[e])"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 4
            },
            "index": 4,
            "raisedMax": 535,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.095102029516736e+36
        }),
        new VaultShopRowBase(5, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Steel_Guard"),
            "baseCost": 40,
            "costScaling": 1.3,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 80,
            "description": new GameText("+{_Defence._Useful_when_monsters_start_hurting!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(-1!=q._customBlock_Dungon()?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.TotalStatsDN)+q._customBlock_DungeonStat(\"DEF\")):1==m._customBlock_Summoning(\"GrimoireWraith\",0,0)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=m._customBlock_Summoning(\"Grimoire_DEF\",0,0)):1==m._customBlock_Windwalker(\"CompassTempest\",0,0)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=m._customBlock_Windwalker(\"Compass_DEF\",0,0)):1==m._customBlock_ArcaneType(\"TesseractArcanist\",0,0)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=m._customBlock_ArcaneType(\"Arcane_DEF\",0,0)):(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=Math.floor(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.def)+v._customBlock_CardBonusREAL(26)+Math.min(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0]),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.DefPct))+(k._customBlock_StampBonusOfTypeX(\"BaseDef\")+v._customBlock_EtcBonuses(\"50\")+q._customBlock_ArcadeBonus(1)+w._customBlock_ArbitraryCode(\"StatueBonusGiven7\"))+(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.TotalStatsDN)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.DefPct)+m._customBlock_Summoning(\"VaultUpgBonus\",46,0)+(v._customBlock_CardBonusREAL(15)+m._customBlock_Companions(21)+3*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6a2\")))/100)+(p._customBlock_MealBonus(\"Def\")+k._customBlock_GetTalentNumber(2,122))))*(1+(q._customBlock_Shrine(1)+p._customBlock_GetBribeBonus(\"22\"))/100)*Math.max(.05,1-(q._customBlock_prayersReal(15,1)+q._customBlock_prayersReal(16,1))/100)*(1+(p._customBlock_GoldFoodBonuses(\"Defence\")+k._customBlock_GetTalentNumber(1,9)+(v._customBlock_EtcBonuses(\"7\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.DefPct)+(w._customBlock_GetBuffBonuses(124,1)+(q._customBlock_CardSetBonuses(0,\"4\")+(q._customBlock_FlurboShop(6)+(p._customBlock_chipBonuses(\"def\")+m._customBlock_GetSetBonus(\"AMAROK_SET\",\"Bonus\",0,0))))))))/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+m._customBlock_Summoning(\"VotingBonusz\",3,0))/100)+(m._customBlock_Summoning(\"RooBonuses\",1,0)+m._customBlock_Summoning(\"VaultUpgBonus\",5,0))),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP.h[e])"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 5
            },
            "index": 5,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.3720818293599826e+18
        }),
        new VaultShopRowBase(6, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Evolving_Talent"),
            "baseCost": 90,
            "costScaling": 1.18,
            "maxLevel": 200,
            "value": 1,
            "unlockRequirement": 75,
            "description": new GameText("+{_Talent_Points_for_Warrior,_Archer,_and_Mage!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("These_talent_points_are_just_for_the_2nd_Tab.")
            ],
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.TalentDL2.push(Math.floor(3*(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])-6)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDL[1])+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDLbonus[1])+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Tab2Pts)+(k._customBlock_GetTalentNumber(1,119)+(k._customBlock_GetTalentNumber(1,299)+(k._customBlock_GetTalentNumber(1,494)+(k._customBlock_StampBonusOfTypeX(\"Talent2\")+(k._customBlock_GetTalentNumber(1,44)+(2*q._customBlock_AchieveStatus(76)+3*q._customBlock_AchieveStatus(78)+(q._customBlock_FlurboShop(1)+(8*q._customBlock_AchieveStatus(230)+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",11,-1)+(m._customBlock_Summoning(\"VaultUpgBonus\",6,0)+m._customBlock_Companions(20)))))))))))))-c.asNumber(e[1])))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 6
            },
            "index": 6,
            "raisedMax": 235,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.3804888029542734e+20
        }),
        new VaultShopRowBase(7, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Massive_Whirl"),
            "baseCost": 777,
            "costScaling": 1.1,
            "maxLevel": 1,
            "value": 2,
            "unlockRequirement": 95,
            "description": new GameText("Whirl_is_2x_as_big_and_can_hit_+{_more_monsters!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "11==c.asNumber(this.actor.getAnimation())?(q._customBlock_PlaySound(\"aFireballCast\"),this._CritStatus=0,0==this._Owner&&this.actor.setXVelocity(15*Math.pow(-1,c.randomInt(1,2))),c.runLater(1900,(function(t){0==e._CritStatus&&(e._CritStatus=1,e.actor.fadeTo(0,.3,u.linear),c.runLater(200,(function(t){c.recycleActor(e.actor)}),e.actor))}),this.actor),c.runLater(20,(function(t){10<e.actor.getCurrentFrame()&&(e.actor.growTo(3,3,.1,u.linear),c.runLater(600,(function(t){c.recycleActor(e.actor)}),e.actor))}),this.actor)):13==c.asNumber(this.actor.getAnimation())?(q._customBlock_PlaySound(\"aSwordSwing2\"),this.actor.growTo(2,2,.01,u.linear),2==m._customBlock_Summoning(\"VaultUpgBonus\",7,0)&&this.actor.growTo(4,4,.01,u.linear),this._MultiArrow=k._customBlock_GetTalentNumber(2,91)+m._customBlock_Summoning(\"VaultUpgBonus\",7,0),this._DummyDistance=0,1==this._Owner&&c.runLater(240,(function(t){t=0;for(var i=a.engine.getGameAttribute(\"MapMonstersList\").length;t<i;){var s=t++;if(!(e._DummyDistance<e._MultiArrow))break;if(1==a.engine.getGameAttribute(\"MonsterAlive\")[s+1]){a.engine.gameAttributes.h.DummyNumber2=0,a.engine.gameAttributes.h.DummyNumber4=96,2==m._customBlock_Summoning(\"VaultUpgBonus\",7,0)&&(a.engine.gameAttributes.h.DummyNumber4=192);var r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]);n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerNode==n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[s].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterNODE&&k._customBlock_DistanceEqn(e.actor.getXCenter()+a.engine.getGameAttribute(\"DummyNumber2\"),1,a.engine.getGameAttribute(\"MapMonstersList\")[s].getXCenter(),1)<a.engine.getGameAttribute(\"DummyNumber4\")&&0<c.asNumber(a.engine.getGameAttribute(\"MonsterHP\")[0|n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[s].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterID])&&(e._DummyDistance+=1,a.engine.gameAttributes.h.DummyList2=[],a.engine.getGameAttribute(\"DummyList2\").push(k._customBlock_GetTalentNumber(1,91)/100),r=a.engine,s=\"\"+k._customBlock_CreateDmgPixel(1,a.engine.getGameAttribute(\"MapMonstersList\")[s],a.engine.getGameAttribute(\"DummyList2\")),r.gameAttributes.h.DummyText2=s)}}}),this.actor),c.runLater(700,(function(t){c.recycleActor(e.actor)}),this.actor)):14==c.asNumber(this.actor.getAnimation())?(q._customBlock_PlaySound(\"aBowstring\"),1==this._Owner?(this._MultiArrow=a.engine.getGameAttribute(\"DummyNumber\"),this._MPcode=a.engine.getGameAttribute(\"DummyNumber\")):this._MultiArrow=this._MPcode,c.runLater(780,(function(t){a.engine.gameAttributes.h.WeaponType=15,a.engine.gameAttributes.h.DummyNumber=e._MultiArrow,a.engine.gameAttributes.h.DummyNumber5=e._MultiArrow,1==e._Owner&&(a.engine.gameAttributes.h.DummyText2=\"32423\",c.createRecycledActor(c.getActorType(7),e.actor.getXCenter()-11+10*e._MultiArrow,e.actor.getYCenter()-12,0)),a.engine.gameAttributes.h.DummyText2=\"none\"}),this.actor),c.runLater(1170,(function(t){e.actor.fadeTo(0,.25,u.linear),c.runLater(250,(function(t){c.recycleActor(e.actor)}),e.actor)}),this.actor)):17==c.asNumber(this.actor.getAnimation())&&(this.actor.growTo(2,2,.01,u.linear),c.runLater(1290,(function(t){e.actor.fadeTo(0,.2,u.linear),c.runLater(1500,(function(t){c.recycleActor(e.actor)}),e.actor)}),this.actor),1==this._Owner&&c.runLater(800,(function(e){e=a.engine.getGameAttribute(\"OtherPlayers\");var t=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]);\"5\"==e.h[t].getAnimation()&&(e=a.engine.getGameAttribute(\"OtherPlayers\"),t=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),null!=n.__cast(e.h[t].behaviors.getBehavior(\"ActorEvents_20\"),z)._TargetEnemy&&(e=a.engine.getGameAttribute(\"OtherPlayers\"),t=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),p._customBlock_DoActionOnActor(\"Mining\",n.__cast(e.h[t].behaviors.getBehavior(\"ActorEvents_20\"),z)._TargetEnemy,k._customBlock_GetTalentNumber(1,100),0,\"BigPick\")))}),this.actor))",
                "11==c.asNumber(this.actor.getAnimation())?(q._customBlock_PlaySound(\"aFireballCast\"),this._CritStatus=0,0==this._Owner&&this.actor.setXVelocity(15*Math.pow(-1,c.randomInt(1,2))),c.runLater(1900,(function(t){0==e._CritStatus&&(e._CritStatus=1,e.actor.fadeTo(0,.3,u.linear),c.runLater(200,(function(t){c.recycleActor(e.actor)}),e.actor))}),this.actor),c.runLater(20,(function(t){10<e.actor.getCurrentFrame()&&(e.actor.growTo(3,3,.1,u.linear),c.runLater(600,(function(t){c.recycleActor(e.actor)}),e.actor))}),this.actor)):13==c.asNumber(this.actor.getAnimation())?(q._customBlock_PlaySound(\"aSwordSwing2\"),this.actor.growTo(2,2,.01,u.linear),2==m._customBlock_Summoning(\"VaultUpgBonus\",7,0)&&this.actor.growTo(4,4,.01,u.linear),this._MultiArrow=k._customBlock_GetTalentNumber(2,91)+m._customBlock_Summoning(\"VaultUpgBonus\",7,0),this._DummyDistance=0,1==this._Owner&&c.runLater(240,(function(t){t=0;for(var i=a.engine.getGameAttribute(\"MapMonstersList\").length;t<i;){var s=t++;if(!(e._DummyDistance<e._MultiArrow))break;if(1==a.engine.getGameAttribute(\"MonsterAlive\")[s+1]){a.engine.gameAttributes.h.DummyNumber2=0,a.engine.gameAttributes.h.DummyNumber4=96,2==m._customBlock_Summoning(\"VaultUpgBonus\",7,0)&&(a.engine.gameAttributes.h.DummyNumber4=192);var r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]);n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerNode==n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[s].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterNODE&&k._customBlock_DistanceEqn(e.actor.getXCenter()+a.engine.getGameAttribute(\"DummyNumber2\"),1,a.engine.getGameAttribute(\"MapMonstersList\")[s].getXCenter(),1)<a.engine.getGameAttribute(\"DummyNumber4\")&&0<c.asNumber(a.engine.getGameAttribute(\"MonsterHP\")[0|n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[s].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterID])&&(e._DummyDistance+=1,a.engine.gameAttributes.h.DummyList2=[],a.engine.getGameAttribute(\"DummyList2\").push(k._customBlock_GetTalentNumber(1,91)/100),r=a.engine,s=\"\"+k._customBlock_CreateDmgPixel(1,a.engine.getGameAttribute(\"MapMonstersList\")[s],a.engine.getGameAttribute(\"DummyList2\")),r.gameAttributes.h.DummyText2=s)}}}),this.actor),c.runLater(700,(function(t){c.recycleActor(e.actor)}),this.actor)):14==c.asNumber(this.actor.getAnimation())?(q._customBlock_PlaySound(\"aBowstring\"),1==this._Owner?(this._MultiArrow=a.engine.getGameAttribute(\"DummyNumber\"),this._MPcode=a.engine.getGameAttribute(\"DummyNumber\")):this._MultiArrow=this._MPcode,c.runLater(780,(function(t){a.engine.gameAttributes.h.WeaponType=15,a.engine.gameAttributes.h.DummyNumber=e._MultiArrow,a.engine.gameAttributes.h.DummyNumber5=e._MultiArrow,1==e._Owner&&(a.engine.gameAttributes.h.DummyText2=\"32423\",c.createRecycledActor(c.getActorType(7),e.actor.getXCenter()-11+10*e._MultiArrow,e.actor.getYCenter()-12,0)),a.engine.gameAttributes.h.DummyText2=\"none\"}),this.actor),c.runLater(1170,(function(t){e.actor.fadeTo(0,.25,u.linear),c.runLater(250,(function(t){c.recycleActor(e.actor)}),e.actor)}),this.actor)):17==c.asNumber(this.actor.getAnimation())&&(this.actor.growTo(2,2,.01,u.linear),c.runLater(1290,(function(t){e.actor.fadeTo(0,.2,u.linear),c.runLater(1500,(function(t){c.recycleActor(e.actor)}),e.actor)}),this.actor),1==this._Owner&&c.runLater(800,(function(e){e=a.engine.getGameAttribute(\"OtherPlayers\");var t=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]);\"5\"==e.h[t].getAnimation()&&(e=a.engine.getGameAttribute(\"OtherPlayers\"),t=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),null!=n.__cast(e.h[t].behaviors.getBehavior(\"ActorEvents_20\"),z)._TargetEnemy&&(e=a.engine.getGameAttribute(\"OtherPlayers\"),t=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),p._customBlock_DoActionOnActor(\"Mining\",n.__cast(e.h[t].behaviors.getBehavior(\"ActorEvents_20\"),z)._TargetEnemy,k._customBlock_GetTalentNumber(1,100),0,\"BigPick\")))}),this.actor))",
                "a.engine.gameAttributes.h.DummyNumber2=0,a.engine.gameAttributes.h.DummyNumber4=96,2==m._customBlock_Summoning(\"VaultUpgBonus\",7,0)&&(a.engine.gameAttributes.h.DummyNumber4=192)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 7,
            "raisedMax": 1,
            "traded": false,
            "boosted": false,
            "bundled": false,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 777
        }),
        new VaultShopRowBase(8, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Rapid_Arrows"),
            "baseCost": 777,
            "costScaling": 1.1,
            "maxLevel": 1,
            "value": 1,
            "unlockRequirement": 97,
            "description": new GameText("Piercing_Arrow_fires_double_arrows!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.gameAttributes.h.WeaponType=14,d=a.engine,r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),b=2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1,d.gameAttributes.h.DummyNumber=b,g=c.getActorType(7),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),o=r.h[_].getX(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),b=o+(24*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1)+35),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),c.createRecycledActor(g,b,r.h[_].getY()- -6,1),g=c.getLastCreatedActor(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),g.growTo(150*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1)/100,1.5,.01,u.linear),1==m._customBlock_Summoning(\"VaultUpgBonus\",8,0)&&(a.engine.gameAttributes.h.WeaponType=14,d=a.engine,r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),b=2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1,d.gameAttributes.h.DummyNumber=b,g=c.getActorType(7),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),o=r.h[_].getX(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),b=o+(11*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1)+35),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),c.createRecycledActor(g,b,r.h[_].getY()- -21,1),g=c.getLastCreatedActor(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),g.growTo(150*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1)/100,1.5,.01,u.linear))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 8,
            "raisedMax": 1,
            "traded": false,
            "boosted": false,
            "bundled": false,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 777
        }),
        new VaultShopRowBase(9, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Dual_Fireballs"),
            "baseCost": 777,
            "costScaling": 1.1,
            "maxLevel": 1,
            "value": 1,
            "unlockRequirement": 99,
            "description": new GameText("Fireball_casts_in_both_directions_at_the_same_time!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.gameAttributes.h.WeaponType=11,t=c.getActorType(7),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),i=r.h[_].getX()+37,r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),s=i+12*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),c.createRecycledActor(t,s,r.h[_].getY()- -5,1),t=c.getLastCreatedActor(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),t.growTo(200*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1)/100,2,.01,u.linear),t=c.getLastCreatedActor(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),t.setXVelocity(15*(2*n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection-1)),1==m._customBlock_Summoning(\"VaultUpgBonus\",9,0)&&(a.engine.gameAttributes.h.WeaponType=11,t=c.getActorType(7),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),i=r.h[_].getX()+37,r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),s=i+12*(2*(1-n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection)-1),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),c.createRecycledActor(t,s,r.h[_].getY()- -5,1),t=c.getLastCreatedActor(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),t.growTo(200*(2*(1-n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection)-1)/100,2,.01,u.linear),t=c.getLastCreatedActor(),r=a.engine.getGameAttribute(\"OtherPlayers\"),_=\"\"+h.string(a.engine.getGameAttribute(\"UserInfo\")[0]),t.setXVelocity(15*(2*(1-n.__cast(r.h[_].behaviors.getBehavior(\"ActorEvents_20\"),z)._PlayerDirection)-1)))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 9,
            "raisedMax": 1,
            "traded": false,
            "boosted": false,
            "bundled": false,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 777
        }),
        new VaultShopRowBase(10, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Weapon_Craft"),
            "baseCost": 170,
            "costScaling": 7.5,
            "maxLevel": 5,
            "value": 10,
            "unlockRequirement": 115,
            "description": new GameText("All_crafted_weapons_give_+{%_more_damage."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Go_craft_a_new_weapon_at_the_Anvil_in_Codex"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("You_can_actually_craft_from_ANYWHERE!_Open_your_Codex,_go_to_Quik_Ref_tab,_then_click_Anvil!_Boom!")
            ],
            "reads": [
                "a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST.push(1+(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype),.7)+(m._customBlock_Summoning(\"VaultUpgBonus\",27,0)*m._customBlock_Summoning(\"VaultKillzTotal\",6,0)+m._customBlock_Summoning(\"VaultUpgBonus\",15,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])+(.4*m._customBlock_Summoning(\"VaultUpgBonus\",10,0)+p._customBlock_GetBribeBonus(\"30\"))+p._customBlock_GetBribeBonus(\"20\")+(k._customBlock_StampBonusOfTypeX(\"PctDmg\")+m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven22\")+k._customBlock_GetTalentNumber(1,113))+(k._customBlock_getLOG(w._customBlock_PlayerHPmax())*k._customBlock_GetTalentNumber(1,86)+(k._customBlock_getLOG(w._customBlock_PlayerMPmax())*k._customBlock_GetTalentNumber(1,446)+(m._customBlock_Summoning(\"OwlBonuses\",2,0)+(m._customBlock_Summoning(\"RooBonuses\",4,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",80,0)+m._customBlock_Spelunk(\"ShopUpgBonus\",64,0)))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 10,
            "raisedMax": 15,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 377972447506324.8
        }),
        new VaultShopRowBase(11, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Carry_Capacity"),
            "baseCost": 200,
            "costScaling": 1.35,
            "maxLevel": 100,
            "value": 5,
            "unlockRequirement": 130,
            "description": new GameText("Can_carry_+{_more_resources_per_slot!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Craft_Bags_at_the_anvil_to_boost_this_way_more!"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Seriously,_craft_the_Max_Carry_Bags_at_the_anvil_whenever_you_can!_Being_able_to_carry_1000s_of_items_in_each_slot_is_baller!")
            ],
            "reads": [
                "m._customBlock_Summoning(\"VaultUpgBonus\",11,0)+1e3*(c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bon_w)+(c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bon_x)+c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bon_y)))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 11,
            "raisedMax": 110,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.8991996480443203e+17
        }),
        new VaultShopRowBase(12, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Baby_on_Board"),
            "baseCost": 250,
            "costScaling": 1.08,
            "maxLevel": 50,
            "value": 2,
            "unlockRequirement": 180,
            "description": new GameText("+{%_Class_EXP_Gain_for_your_Lowest_LV_Player"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Create_more_characters_at_the_Main_Menu!_Open_MENU\\SWAP_PLAYERS\\_PLAYER_MENU_in_the_top_left_corner!_Ez_Pz!")
            ],
            "reads": [
                "Math.round(i+1)==a.engine.getGameAttribute(\"GetPlayersUsernames\").length&&(t=a.engine.getGameAttribute(\"DNSM\"),i=3*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][0][2])+m._customBlock_Summoning(\"VaultUpgBonus\",12,0),t.h.ExpGainLUK2=i,1==m._customBlock_GamingStatType(\"SuperBitType\",19,0)&&(a.engine.getGameAttribute(\"DNSM\").h.ExpGainLUK3=50))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 12
            },
            "index": 12,
            "raisedMax": 85,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2787442.015035885
        }),
        new VaultShopRowBase(13, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Major_Discount"),
            "baseCost": 300,
            "costScaling": 1.3,
            "maxLevel": 80,
            "value": 4,
            "unlockRequirement": 240,
            "description": new GameText("All_upgrades_in_the_Vault_are_$%_cheaper"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "33>t?Math.max(.001,1/(1+m._customBlock_Summoning(\"VaultUpgBonus\",13,0)/100)*(1/(1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[437])/100)))*Math.max(.1,1-m._customBlock_Companions(99)/100)*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",38,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",47,0))/100)*(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][1])+c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)]))):Math.max(.01,1/(1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[437])/100))*Math.max(.1,1-m._customBlock_Companions(99)/100)*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",38,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",47,0))/100)*Math.pow(1.1,Math.max(0,t-61))*(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][1])+c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])))",
                "(this._DN4=Math.round(s+c.asNumber(this._GenINFO[160])),1<=c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[32])&&32>this._DN4&&32!=this._DN4&&1!=this._DN4&&6!=this._DN4&&7!=this._DN4&&8!=this._DN4&&9!=this._DN4&&13!=this._DN4?(e.setFont(c.getFont(101)),e.drawString(\"A\",166,Math.round(59+66*s))):1<=c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[61])&&61>this._DN4&&(34==this._DN4||35==this._DN4||37==this._DN4||38==this._DN4||39==this._DN4||41==this._DN4||45==this._DN4||46==this._DN4||47==this._DN4||48==this._DN4||50==this._DN4||54==this._DN4||55==this._DN4||56==this._DN4||58==this._DN4||59==this._DN4||60==this._DN4)?(e.setFont(c.getFont(101)),e.drawString(\"B\",166,Math.round(59+66*s))):1<=c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[89])&&62<=this._DN4&&89>this._DN4&&64!=this._DN4&&70!=this._DN4&&73!=this._DN4&&74!=this._DN4&&76!=this._DN4&&79!=this._DN4&&85!=this._DN4&&86!=this._DN4&&88!=this._DN4&&(e.setFont(c.getFont(101)),e.drawString(\"g\",166,Math.round(59+66*s))),this._DL2=a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[Math.round(s+c.asNumber(this._GenINFO[160]))],e.setFont(c.getFont(472)),this._DT1=\"\"+h.string(this._DL2[0]),17==Math.round(s+c.asNumber(this._GenINFO[160]))?this._DT1=y.replace(this._DT1,\"$\",\"_-_\"+k._customBlock_NotateNumber(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]),\"Big\")+\"_ores_mined\"):35==Math.round(s+c.asNumber(this._GenINFO[160]))?this._DT1=y.replace(this._DT1,\"$\",\"_-_\"+k._customBlock_NotateNumber(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[345]),\"Big\")+\"_fish_caught\"):41==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT1=y.replace(this._DT1,\"$\",\"_-_\"+k._customBlock_NotateNumber(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[346]),\"Big\")+\"_bugs_caught\")),e.drawString(this._DT1,225,Math.round(67+66*s)),e.setFont(c.getFont(109)),this._DT1=\"\"+h.string(this._DL2[9]),this._DT1=y.replace(this._DT1,\"^\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340])))),this._DT1=y.replace(this._DT1,\"$\",\"\"+Math.round(1e4*(1-1/(1+m._customBlock_Summoning(\"VaultUpgBonus\",13,0)/100)))/100),1e9>m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)?(this._DT1=y.replace(this._DT1,\"{\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0))),this._DT1=y.replace(this._DT1,\"}\",y.replace(\"\"+k._customBlock_NotateNumber(1+m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)/100,\"MultiplierInfo\"),\"#\",\"\"))):(this._DT1=y.replace(this._DT1,\"{\",\"\"+k._customBlock_NotateNumber(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0),\"Big\")),this._DT1=y.replace(this._DT1,\"}\",\"\"+k._customBlock_NotateNumber(1+m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)/100,\"Big\"))),\"_\"==this._DL2[10])"
            ],
            "trade": {
                "index": 2,
                "item": "Refinery3",
                "costGrowth": 1.2,
                "vaultUpgrade": 13,
                "vaultRaiseBoosted": false
            },
            "mostListed": {
                "upgrade": 13
            },
            "index": 13,
            "raisedMax": undefined,
            "traded": true,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(14, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bored_to_Death"),
            "baseCost": 300,
            "costScaling": 4.5,
            "maxLevel": 10,
            "value": 5,
            "unlockRequirement": 280,
            "description": new GameText("+{%_Coins_from_Monsters_per_POW_10_Bean_Kills."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("$%_Coins"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("POW_10_means_Power_of_10._So_you_get_more_bonus_at_100,_1000,_and_so_on!_ALSO,_this_counts_kills_from_ALL_your_players!")
            ],
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 14,
            "raisedMax": 20,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1055805114401941.6
        }),
        new VaultShopRowBase(15, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Knockout!"),
            "baseCost": 1000,
            "costScaling": 6,
            "maxLevel": 5,
            "value": 1,
            "unlockRequirement": 330,
            "description": new GameText("+{%_Total_Damage_per_Knockout!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Current_Target:&____Total:+$%_DMG"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("A_Knockout,_or_KO,_is_when_you_kill_the_target_monster_in_a_single_hit_using_your_bare_hands,_no_weapon_equipped!")
            ],
            "reads": [
                "a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST.push(1+(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype),.7)+(m._customBlock_Summoning(\"VaultUpgBonus\",27,0)*m._customBlock_Summoning(\"VaultKillzTotal\",6,0)+m._customBlock_Summoning(\"VaultUpgBonus\",15,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])+(.4*m._customBlock_Summoning(\"VaultUpgBonus\",10,0)+p._customBlock_GetBribeBonus(\"30\"))+p._customBlock_GetBribeBonus(\"20\")+(k._customBlock_StampBonusOfTypeX(\"PctDmg\")+m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven22\")+k._customBlock_GetTalentNumber(1,113))+(k._customBlock_getLOG(w._customBlock_PlayerHPmax())*k._customBlock_GetTalentNumber(1,86)+(k._customBlock_getLOG(w._customBlock_PlayerMPmax())*k._customBlock_GetTalentNumber(1,446)+(m._customBlock_Summoning(\"OwlBonuses\",2,0)+(m._customBlock_Summoning(\"RooBonuses\",4,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",80,0)+m._customBlock_Spelunk(\"ShopUpgBonus\",64,0)))))))))/100)",
                "1<=m._customBlock_Summoning(\"VaultUpgBonus\",15,0)&&c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])<a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[104].length&&a.engine.getGameAttribute(\"DummyNumber4\")<a.engine.getGameAttribute(\"MapMonstersList\").length&&a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[104][0|c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])]==n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[0|a.engine.getGameAttribute(\"DummyNumber4\")].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterType&&a.engine.getGameAttribute(\"dummyDamageDealt\")>=n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[0|a.engine.getGameAttribute(\"DummyNumber4\")].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterHPtot&&-10<=a.engine.getGameAttribute(\"dummyDamageDealt\")-n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[0|a.engine.getGameAttribute(\"DummyNumber4\")].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterHPtot+c.asNumber(a.engine.getGameAttribute(\"MonsterHP\")[0|n.__cast(a.engine.getGameAttribute(\"MapMonstersList\")[0|a.engine.getGameAttribute(\"DummyNumber4\")].behaviors.getBehavior(\"ActorEvents_1\"),C)._MonsterID])&&(a.engine.getGameAttribute(\"OptionsListAccount\")[338]=Math.round(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])+1),0==a.engine.getGameAttribute(\"MenuType2\")&&(a.engine.gameAttributes.h.DummyText=\"etcPixelDropLol\",a.engine.gameAttributes.h.dummyDamageDealt=0,a.engine.gameAttributes.h.dummyDisplayPopup=\"knockout_achieved\",a.engine.gameAttributes.h.dummyDisplayEXPTYPE=\"Null\",c.createRecycledActor(c.getActorType(34),8,457,2),a.engine.gameAttributes.h.dummyDisplayEXPTYPE=\"Null\",a.engine.gameAttributes.h.DummyText=\"etcPixelDropLol\",c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])<a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[104].length&&(a.engine.gameAttributes.h.dummyDamageDealt=0,_=a.engine,r=a.engine.getGameAttribute(\"MonsterDefinitionsGET\"),l=\"\"+h.string(a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[104][0|c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])]),_.gameAttributes.h.dummyDisplayPopup=\"next_target;\"+(\"\"+h.string(r.h[l].h.Name)).toLowerCase(),a.engine.gameAttributes.h.dummyDisplayEXPTYPE=\"Null\",c.createRecycledActor(c.getActorType(34),8,457,2),a.engine.gameAttributes.h.dummyDisplayEXPTYPE=\"Null\")))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 15,
            "raisedMax": 15,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 95334707472535
        }),
        new VaultShopRowBase(16, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Stamp_Bonanza"),
            "baseCost": 500,
            "costScaling": 1.2,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 370,
            "description": new GameText("}x_higher_bonuses_from_Sword,_Heart,"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Target,_and_Shield_Stamps"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "-1!=e.indexOf(\"Eff\")&&(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_TOTAL_bonus_of_type_X)*Math.max(k._customBlock_GetTalentNumber(1,625),1),t.h.Stamp_TOTAL_bonus_of_type_X=i),2==q._customBlock_MainframeBonus(7)&&2>c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_bonuses_DRI)&&(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=2*c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_TOTAL_bonus_of_type_X),t.h.Stamp_TOTAL_bonus_of_type_X=i),\"BaseDmg\"!=e&&\"BaseHP\"!=e&&\"BaseAcc\"!=e&&\"BaseDef\"!=e||(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_TOTAL_bonus_of_type_X)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",16,0)/100),t.h.Stamp_TOTAL_bonus_of_type_X=i),2>c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_bonuses_DRI)&&(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_TOTAL_bonus_of_type_X)*(1+m._customBlock_Ninja(\"PristineBon\",17,0)/100),t.h.Stamp_TOTAL_bonus_of_type_X=i),t=a.engine.getGameAttribute(\"DNSM\").h.StampBonuses_Map_Of_Val,i=a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.Stamp_TOTAL_bonus_of_type_X,t.h[e]=i"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 16,
            "raisedMax": 110,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1548616952742.5994
        }),
        new VaultShopRowBase(17, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Mining_Payday$"),
            "baseCost": 650,
            "costScaling": 1.28,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 410,
            "description": new GameText("Boosts_Coins_based_on_total_ores_mined_(Total:+^%)"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Go_do_the_mining_on_your_2nd_player!"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("This_bonus_INCREASES_for_every_ore_you_mine!_It_also_counts_ores_mined_from_any_player,_so_go_make_a_2nd_player!")
            ],
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 17,
            "raisedMax": 110,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1675452177980458.8
        }),
        new VaultShopRowBase(18, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Drops_for_Days"),
            "baseCost": 700,
            "costScaling": 1.17,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 450,
            "description": new GameText("+{%_Drop_Rate,_also_known_by_the"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("IdleOn_community_as_DR"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "i=Math.min(1.5*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"mini5a\"),10)+(Math.min(4*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"caveC\")+6*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"caveD\"),100)+(Math.min(2*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"anni4Event1\"),20)+Math.min(3*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"luckEvent1\"),25)))+(p._customBlock_GoldFoodBonuses(\"DropRatez\")+(6*q._customBlock_AchieveStatus(377)+4*q._customBlock_AchieveStatus(381)+(m._customBlock_Summoning(\"OwlBonuses\",4,0)+(m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",9,0)+(m._customBlock_Summoning(\"VotingBonusz\",27,0)+(m._customBlock_Holes(\"B_UPG\",46,0)+(m._customBlock_FarmingStuffs(\"CropSCbonus\",7,0)+(m._customBlock_Summoning(\"GrimoireUpgBonus\",44,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",18,0)+(m._customBlock_Holes(\"MeasurementBonusTOTAL\",15,0)+(m._customBlock_Companions(22)+m._customBlock_Companions(158)+(m._customBlock_Holes(\"B_UPG\",82,20)+(m._customBlock_Holes(\"MonumentROGbonuses\",2,6)+(m._customBlock_Thingies(\"EmperorBon\",11,0)+(m._customBlock_GetSetBonus(\"EFAUNT_SET\",\"Bonus\",0,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",59,0)+(m._customBlock_Thingies(\"FriendBonusStatz\",3,0)+(m._customBlock_Thingies(\"LegendPTS_bonus\",1,0)+(m._customBlock_Spelunk(\"ShopUpgBonus\",50,0)+(m._customBlock_Companions(111)+k._customBlock_GetTalentNumber(1,239)*(m._customBlock_RoyalG(\"TotalStatz\",0,0)/1)))))))))))))))))))))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 18
            },
            "index": 18,
            "raisedMax": 85,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2860187569.820296
        }),
        new VaultShopRowBase(19, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Happy_Doggy"),
            "baseCost": 800,
            "costScaling": 1.25,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 480,
            "description": new GameText("+{%_Dog"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Happiness"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("He_a_happy_boi!")
            ],
            "reads": [],
            "trade": undefined,
            "mostListed": {
                "upgrade": 19
            },
            "index": 19,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 4.501888101012919e+16
        }),
        new VaultShopRowBase(20, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Slice_N_Dice"),
            "baseCost": 900,
            "costScaling": 1.1,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 550,
            "description": new GameText("+{_Base_Damage_per_POW_10_Carrot_Kills."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("$_Dmg"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("POW_10_means_Power_of_10._So_you_get_more_bonus_at_100,_1000,_and_so_on!_ALSO,_this_counts_kills_from_ALL_your_players!")
            ],
            "reads": [
                "i=w._customBlock_TotalStats(\"\"+h.string(i.h[s][0]))*(1+(k._customBlock_GetTalentNumber(1,95)+(k._customBlock_GetTalentNumber(1,455)+k._customBlock_GetTalentNumber(1,20))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W6)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A6)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M6))))/100),t.h.DamageDealtSTATtype=i,i=[],(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\")).h.DamageDealtLIST=i,a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST.push(Math.pow((w._customBlock_TotalStats(\"Weapon_Power\")*(1+(k._customBlock_GetTalentNumber(1,97)+(k._customBlock_GetTalentNumber(1,277)+(k._customBlock_GetTalentNumber(1,457)+m._customBlock_Holes(\"CosmoBonusQTY\",2,4))))/100)+k._customBlock_GetTalentNumber(1,5))/3,2)+(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype)+p._customBlock_GoldFoodBonuses(\"BaseDamage\")+Math.min(150,2*w._customBlock_TotalStats(\"Weapon_Power\")+c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype)))+(q._customBlock_ArcadeBonus(0)+(m._customBlock_Summoning(\"OwlBonuses\",1,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",0,0)+m._customBlock_Summoning(\"VaultUpgBonus\",20,0)*m._customBlock_Summoning(\"VaultKillzTotal\",5,0))))),a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0]=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])+(k._customBlock_StampBonusOfTypeX(\"BaseDmg\")+v._customBlock_EtcBonuses(\"16\")+w._customBlock_ArbitraryCode(\"StatueBonusGiven0\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.basedmg)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.bdmgHP)*k._customBlock_getLOG(Math.max(w._customBlock_PlayerHPmax()-250,1))+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.bdmgSPD)*(k._customBlock_Log2(Math.max(w._customBlock_PlayerSpeedBonus()-.1,0))/.25)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.bdmgMP)*k._customBlock_getLOG(Math.max(w._customBlock_PlayerMPmax()-150,1))+(v._customBlock_CardBonusREAL(4)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",4,0)+(w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"fallEvent2\")+m._customBlock_Stuff2(\"ResFund_BonTOT\",4,0)))))))),4e3<c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])&&(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0]=4e3+Math.max(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])-4e3,.91),0),15e3<c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])&&(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0]=15e3+Math.max(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST[0])-15e3,.84),0))),a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DDoTdn=0,t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=new l,t.h.DDoTmap=i,e=0"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 20,
            "raisedMax": 110,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    20
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 357073264.9262334
        }),
        new VaultShopRowBase(21, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Go_Go_Secret_Owl"),
            "baseCost": 400,
            "costScaling": 1.1,
            "maxLevel": 100,
            "value": 5,
            "unlockRequirement": 600,
            "description": new GameText("+{%_Feathers/sec_for_Orion_the_Horned_Owl"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Orion_the_Owl_can_be_found_in_the_SECRET_portal_on_the_Bored_Beans_map!_Ok,_it's_not_really_a_secret,_but_like_whatever...")
            ],
            "reads": [
                "(1+9*m._customBlock_Summoning(\"OwlMegafeather\",0,0))*(1+m._customBlock_Holes2(\"Fountain_BonTOT\",0,18)/100)*(1+p._customBlock_OreMunch(\"UpgBonus\",4,2)/100)*(1+4*q._customBlock_Breeding(\"PetArenaCrucBonus\",\"0\",1,0))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",21,0)/100)*(1+m._customBlock_Summoning2(\"MeritocBonusz\",12,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",8,0)/100)*(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[254])+(5*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[259])+(2*m._customBlock_Summoning(\"OwlMegafeather\",4,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[257])+4*m._customBlock_Summoning(\"OwlMegafeather\",4,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[261]))))*(1+5*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[256])/100)*Math.pow(3+2*m._customBlock_Summoning(\"OwlMegafeather\",6,0),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[258]))*(1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[264])*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[260])/100)"
            ],
            "trade": {
                "index": 3,
                "item": "Refinery4",
                "costGrowth": 1.1,
                "vaultUpgrade": 21,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 21
            },
            "index": 21,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    21
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(22, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Boss_Decimation"),
            "baseCost": 1150,
            "costScaling": 1.12,
            "maxLevel": 25,
            "value": 1,
            "unlockRequirement": 630,
            "description": new GameText("+{%_Boss_Damage"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "-1!=(\"\"+h.string(_.h[o].h.SpecialType)).indexOf(\"a\")&&(-1==q._customBlock_Dungon()?(_=a.engine,o=a.engine.getGameAttribute(\"dummyDamageDealt\")*c.asNumber(k._customBlock_DamageMultipliers(\"Boss\")[0])*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.BossDamage)+(k._customBlock_StampBonusOfTypeX(\"BossDmg\")+m._customBlock_Summoning(\"VaultUpgBonus\",22,0)))/100),_.gameAttributes.h.dummyDamageDealt=o):(_=a.engine,o=a.engine.getGameAttribute(\"dummyDamageDealt\")*(1+q._customBlock_DungeonStat(\"BossDMG\")/100),_.gameAttributes.h.dummyDamageDealt=o))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 22
            },
            "index": 22,
            "raisedMax": 60,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    22
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 8973220.42898556
        }),
        new VaultShopRowBase(23, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sleepy_Time"),
            "baseCost": 1200,
            "costScaling": 1.55,
            "maxLevel": 20,
            "value": 1,
            "unlockRequirement": 680,
            "description": new GameText("+{%_AFK_Gains_for_Fighting_and_Skilling"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "i=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AFKgainzzALL)+(q._customBlock_ArcadeBonus(6)+(m._customBlock_Windwalker(\"CompassBonus\",57,0)+m._customBlock_GetSetBonus(\"VOID_SET\",\"Bonus\",0,0))+(q._customBlock_FlurboShop(7)+(30*m._customBlock_Divinity(\"Bonus_MAJOR\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+(m._customBlock_Divinity(\"Bonus_Minor\",-1,5)+(m._customBlock_Companions(6)+m._customBlock_Companions(25)+q._customBlock_Shrine(8)+(k._customBlock_TalentCalc(650)+(m._customBlock_Summoning(\"WinBonus\",11,0)+(p._customBlock_GoldFoodBonuses(\"AllAFK\")+(1.5*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6d3\")+(m._customBlock_Summoning(\"RooBonuses\",5,0)+(m._customBlock_Summoning(\"VotingBonusz\",6,0)+(20*m._customBlock_Summoning(\"EventShopOwned\",5,0)+m._customBlock_Summoning(\"VaultUpgBonus\",23,0)))))))))))))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 23,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    23
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1144185676.4108284
        }),
        new VaultShopRowBase(24, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Production_Revolution"),
            "baseCost": 1300,
            "costScaling": 1.15,
            "maxLevel": 100,
            "value": 5,
            "unlockRequirement": 750,
            "description": new GameText("+{%_faster_Anvil_Production"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Click_the_PRODUCE_tab_at_the_anvil,_it_will_flash_if_you_haven't_found_it_yet!")
            ],
            "reads": [
                "(1+(k._customBlock_StampBonusOfTypeX(\"AnvilPAspd\")+2*c.asNumber(a.engine.getGameAttribute(\"AnvilPAstats\")[4]))/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.ProdSpd)+(w._customBlock_ArbitraryCode(\"StatueBonusGiven11\")+m._customBlock_Summoning(\"VaultUpgBonus\",24,0)))/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.AnvilACTIVE)/100)*p._customBlock_AnvilProduceStats(\"ProdSpdBonusFromAGI\")"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 24
            },
            "index": 24,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    24
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1488135911143.4185
        }),
        new VaultShopRowBase(25, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Statue_Bonanza"),
            "baseCost": 1500,
            "costScaling": 1.28,
            "maxLevel": 50,
            "value": 2,
            "unlockRequirement": 810,
            "description": new GameText("}x_higher_bonuses_from_Power,_Speed,"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Mining,_and_Lumberbob_Statues"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "0!=Math.round(c.asNumber(e.substring(16,e.length)))&&1!=Math.round(c.asNumber(e.substring(16,e.length)))&&2!=Math.round(c.asNumber(e.substring(16,e.length)))&&6!=Math.round(c.asNumber(e.substring(16,e.length)))||(r=a.engine.getGameAttribute(\"DNSM\"),_=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.statuearbDN)*Math.max(1+m._customBlock_Summoning(\"VaultUpgBonus\",25,0)/100,1),r.h.statuearbDN=_)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 25,
            "raisedMax": 60,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    25
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 15041464277.152557
        }),
        new VaultShopRowBase(26, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Beeg_Forge"),
            "baseCost": 1600,
            "costScaling": 1.15,
            "maxLevel": 100,
            "value": 5,
            "unlockRequirement": 860,
            "description": new GameText("+{%_higher_Forge_Capacity"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "0==e?a.engine.getGameAttribute(\"FurnaceLevels\")[0]:1==e?2e9<m._customBlock_Holes(\"CosmoBonusQTY\",2,1)*(20+(w._customBlock_ArbitraryCode5Inputs(\"add\",10,10,Math.round(c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[1])),0,0)+m._customBlock_Stuff2(\"ResFund_BonTOT\",0,5)))*(1+(q._customBlock_ArcadeBonus(26)+30*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Godshard\"))/100)*(1+k._customBlock_StampBonusOfTypeX(\"ForgeCap\")/100)*(1+(p._customBlock_GetBribeBonus(\"35\")+m._customBlock_Summoning(\"VaultUpgBonus\",26,0))/100)*(1+(50*q._customBlock_AchieveStatus(281)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,1\",1))/100)?2e9:m._customBlock_Holes(\"CosmoBonusQTY\",2,1)*(20+(w._customBlock_ArbitraryCode5Inputs(\"add\",10,10,Math.round(c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[1])),0,0)+m._customBlock_Stuff2(\"ResFund_BonTOT\",0,5)))*(1+(q._customBlock_ArcadeBonus(26)+30*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Godshard\"))/100)*(1+k._customBlock_StampBonusOfTypeX(\"ForgeCap\")/100)*(1+(p._customBlock_GetBribeBonus(\"35\")+m._customBlock_Summoning(\"VaultUpgBonus\",26,0))/100)*(1+(50*q._customBlock_AchieveStatus(281)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,1\",1))/100):2==e?(100+(5*c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[2])+(30*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Godshard\")+m._customBlock_Stuff2(\"ResFund_BonTOT\",0,4))))*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",11,0)/100):3==e?c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[3]):4==e?c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[4]):5==e?2*c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[5]):1",
                "0==e?a.engine.getGameAttribute(\"FurnaceLevels\")[0]:1==e?2e9<m._customBlock_Holes(\"CosmoBonusQTY\",2,1)*(20+(w._customBlock_ArbitraryCode5Inputs(\"add\",10,10,Math.round(c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[1])),0,0)+m._customBlock_Stuff2(\"ResFund_BonTOT\",0,5)))*(1+(q._customBlock_ArcadeBonus(26)+30*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Godshard\"))/100)*(1+k._customBlock_StampBonusOfTypeX(\"ForgeCap\")/100)*(1+(p._customBlock_GetBribeBonus(\"35\")+m._customBlock_Summoning(\"VaultUpgBonus\",26,0))/100)*(1+(50*q._customBlock_AchieveStatus(281)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,1\",1))/100)?2e9:m._customBlock_Holes(\"CosmoBonusQTY\",2,1)*(20+(w._customBlock_ArbitraryCode5Inputs(\"add\",10,10,Math.round(c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[1])),0,0)+m._customBlock_Stuff2(\"ResFund_BonTOT\",0,5)))*(1+(q._customBlock_ArcadeBonus(26)+30*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Godshard\"))/100)*(1+k._customBlock_StampBonusOfTypeX(\"ForgeCap\")/100)*(1+(p._customBlock_GetBribeBonus(\"35\")+m._customBlock_Summoning(\"VaultUpgBonus\",26,0))/100)*(1+(50*q._customBlock_AchieveStatus(281)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,1\",1))/100):2==e?(100+(5*c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[2])+(30*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Godshard\")+m._customBlock_Stuff2(\"ResFund_BonTOT\",0,4))))*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",11,0)/100):3==e?c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[3]):4==e?c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[4]):5==e?2*c.asNumber(a.engine.getGameAttribute(\"FurnaceLevels\")[5]):1"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 26,
            "raisedMax": 110,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    26
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 53915761778.659645
        }),
        new VaultShopRowBase(27, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Stick_Snapping"),
            "baseCost": 1800,
            "costScaling": 1.13,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 900,
            "description": new GameText("+{%_Total_Damage_per_POW_10_Branch_Kills."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("$%_DMG"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("POW_10_means_Power_of_10._So_you_get_more_bonus_at_100,_1000,_and_so_on!_ALSO,_this_counts_kills_from_ALL_your_players!")
            ],
            "reads": [
                "a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST.push(1+(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype),.7)+(m._customBlock_Summoning(\"VaultUpgBonus\",27,0)*m._customBlock_Summoning(\"VaultKillzTotal\",6,0)+m._customBlock_Summoning(\"VaultUpgBonus\",15,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])+(.4*m._customBlock_Summoning(\"VaultUpgBonus\",10,0)+p._customBlock_GetBribeBonus(\"30\"))+p._customBlock_GetBribeBonus(\"20\")+(k._customBlock_StampBonusOfTypeX(\"PctDmg\")+m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven22\")+k._customBlock_GetTalentNumber(1,113))+(k._customBlock_getLOG(w._customBlock_PlayerHPmax())*k._customBlock_GetTalentNumber(1,86)+(k._customBlock_getLOG(w._customBlock_PlayerMPmax())*k._customBlock_GetTalentNumber(1,446)+(m._customBlock_Summoning(\"OwlBonuses\",2,0)+(m._customBlock_Summoning(\"RooBonuses\",4,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",80,0)+m._customBlock_Spelunk(\"ShopUpgBonus\",64,0)))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 27,
            "raisedMax": 60,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    27
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 21777219.66562813
        }),
        new VaultShopRowBase(28, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Liquid_Knowledge"),
            "baseCost": 2000,
            "costScaling": 1.06,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 930,
            "description": new GameText("+{%_Alchemy_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "999==e?m._customBlock_Summoning(\"WinBonus\",23,0):(a.engine.getGameAttribute(\"DNSM\").h.AllSkillxpz=0,1==e?w._customBlock_SkillStats(\"MiningEXPmulti\"):2==e?w._customBlock_SkillStats(\"SmithingEXPmulti\"):3==e?w._customBlock_SkillStats(\"ChoppinEXPmulti\"):4==e?w._customBlock_SkillStats(\"FishingEXPmulti\"):5==e?1+w._customBlock_SkillStats(\"AllSkillxpz\")/100+(p._customBlock_cauldronp2wbonuses(\"CauldronBonus\",3,1,\"0\")+(k._customBlock_StampBonusOfTypeX(\"AlchExp\")+(k._customBlock_GetTalentNumber(1,75)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.AlchEXP)+w._customBlock_ArbitraryCode(\"StatueBonusGiven12\"))+v._customBlock_EtcBonuses(\"98\")))+(k._customBlock_GetTalentNumber(1,492)+(k._customBlock_TalentCalc(493)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,4\",0)))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.ChopAlchEXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.AlchemyACTIVE)+m._customBlock_Summoning(\"VaultUpgBonus\",28,0))))/100:6==e?w._customBlock_SkillStats(\"CatchingEXPmulti\"):7==e?w._customBlock_SkillStats(\"TrappingEXPmulti\"):8==e?w._customBlock_SkillStats(\"ConstructionEXPmulti\"):9==e?w._customBlock_SkillStats(\"WorshipEXPmulti\"):10==e?w._customBlock_SkillStats(\"CookingEXPmulti\"):11==e?w._customBlock_SkillStats(\"BreedingEXPmulti\"):12==e?w._customBlock_SkillStats(\"LaboratoryEXPmulti\"):14==e?w._customBlock_SkillStats(\"DivinityEXPmulti\"):19==e?m._customBlock_Spelunk(\"SpelunkingExpMulti\",0,0):1)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 28
            },
            "index": 28,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    28
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 92006085.15944795
        }),
        new VaultShopRowBase(29, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bug_Knowledge"),
            "baseCost": 2100,
            "costScaling": 1.06,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 950,
            "description": new GameText("+{%_Catching_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "\"CatchingMaxOre\"==e?8:\"CatchingSpeed\"==e?(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),r=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][3]),3>c.asNumber(t.h[r].h.Speed)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,s=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),r=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][3]),i=Math.max(5.7+Math.pow(4-c.asNumber(s.h[r].h.Speed),2.2)-(.9*Math.pow(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6]),.5)/(Math.pow(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6]),.5)+250)+.6*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6])/(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6])+40)),.57)*(2/(1+(p._customBlock_TotalFoodBonuses(\"CatchingSpeedBoosts\")+(v._customBlock_CardBonusREAL(75)+(k._customBlock_GetTalentNumber(1,637)+(Math.min(5,5*q._customBlock_AchieveStatus(113))+(v._customBlock_EtcBonuses(\"61\")+Math.round(q._customBlock_MainframeBonus(112)/20))))))/100))):(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,s=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),r=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][3]),i=Math.max(5.7-(.2*Math.pow(c.asNumber(s.h[r].h.Speed),1.3)+(.9*Math.pow(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6]),.5)/(Math.pow(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6]),.5)+250)+.6*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6])/(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[6])+40))),.57)*(2/(1+(p._customBlock_TotalFoodBonuses(\"CatchingSpeedBoosts\")+(v._customBlock_CardBonusREAL(75)+(k._customBlock_GetTalentNumber(1,637)+(v._customBlock_EtcBonuses(\"61\")+Math.round(q._customBlock_MainframeBonus(112)/20)))))/100))),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP.h[e]):\"CatchingEXPmulti\"==e?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,i=Math.max(.1,w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(k._customBlock_GetTalentNumber(1,265)+(k._customBlock_GetTalentNumber(1,297)+(v._customBlock_CardBonusREAL(40)+(k._customBlock_StampBonusOfTypeX(\"CatchExp\")+k._customBlock_GetTalentNumber(1,75)+(q._customBlock_ArcadeBonus(9)+(q._customBlock_AchieveStatus(107)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,5\",0)+(m._customBlock_Summoning(\"VotingBonusz\",10,0)+m._customBlock_Summoning(\"VaultUpgBonus\",29,0)))))))))/100+(w._customBlock_SkillStats(\"AllSkillxpz\")+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CalcTalentMAP.h[42][5]))/100)),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP.h[e]):\"CatchingOreValue\"==e?(t=a.engine.getGameAttribute(\"MonsterDefinitionsGET\"),r=a.engine.getGameAttribute(\"AFKtarget\"),\"CATCHING\"==t.h[r].h.AFKtype?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,i=w._customBlock_SkillStats(\"CatchingEfficiency\"),s=a.engine.getGameAttribute(\"MonsterDefinitionsGET\"),r=a.engine.getGameAttribute(\"AFKtarget\"),i=Math.floor(Math.max(Math.pow(i/(10*c.asNumber(s.h[r].h.Defence)),.25+w._customBlock_ArbitraryCode(\"CatchProwess\")),1)),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP.h[e]):1):\"CatchingMinigame\"==e?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,i=1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.Minigame)+q._customBlock_prayersReal(10,0))/100,t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP.h[e]):\"CatchingNestTime\"==e?5:1"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 29
            },
            "index": 29,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    29
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 96350927.26395589
        }),
        new VaultShopRowBase(30, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fish_Knowledge"),
            "baseCost": 2200,
            "costScaling": 1.06,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 980,
            "description": new GameText("+{%_Fishing_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.SkillageDN=0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[4])<c.asNumber(a.engine.getGameAttribute(\"Lv0\")[1])?(t=a.engine.getGameAttribute(\"DNSM\"),i=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SkillageDN)+2*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.MinFishEXP)):(t=a.engine.getGameAttribute(\"DNSM\"),i=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SkillageDN)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.MinFishEXP)),t.h.SkillageDN=i,t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,i=Math.max(.1,w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(p._customBlock_FishingToolkit(\"EXP\")+(k._customBlock_GetTalentNumber(1,117)+(k._customBlock_GetTalentNumber(1,104)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SkillageDN)+(v._customBlock_CardBonusREAL(31)+(k._customBlock_StampBonusOfTypeX(\"FishExp\")+(k._customBlock_GetTalentNumber(1,75)+(q._customBlock_ArcadeBonus(4)+(q._customBlock_AchieveStatus(117)+(v._customBlock_EtcBonuses(\"49\")+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,3\",0)+(25*p._customBlock_GetBribeBonus(\"29\")+(m._customBlock_Summoning(\"RooBonuses\",2,0)+(m._customBlock_Summoning(\"VotingBonusz\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",30,0)))))))))))))))/100+(w._customBlock_SkillStats(\"AllSkillxpz\")+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CalcTalentMAP.h[42][3]))/100)),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP.h[e]"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 30
            },
            "index": 30,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    30
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 100695769.36846381
        }),
        new VaultShopRowBase(31, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Dirty_Money"),
            "baseCost": 3000,
            "costScaling": 1.1,
            "maxLevel": 25,
            "value": 2,
            "unlockRequirement": 1000,
            "description": new GameText("+{%_Coins_from_Monsters_per_POW_10_Poop_Kills"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("$%_Coins"),
            "mastery": 32,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Can't_find_poops?__The_sewer_entrance_is_literally_where_you_started_the_game!")
            ],
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 31,
            "raisedMax": 35,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    31
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 820522.6902854645
        }),
        new VaultShopRowBase(32, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Vault_Mastery"),
            "baseCost": 10000,
            "costScaling": 1.65,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 1050,
            "description": new GameText("}x_higher_bonuses_from_all_the_Vault_Upgrades"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("above_with_the_Blue_Highlight!!!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")?32==t||1==t||6==t||7==t||8==t||9==t||13==t||999==t||999==t||33==t||36==t||40==t||42==t||43==t||44==t||49==t||51==t||52==t||53==t||57==t||61==t||89==t||64==t||70==t||73==t||74==t||76==t||79==t||85==t||86==t||88==t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5]):0==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-50)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-100))))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):60==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[60][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-50)+(2*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-100)+(3*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-200)+(5*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-300)+(7*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-400)+10*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-450))))))))*(1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])/25)/5)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):32>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):61>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):89>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",89,0)/100):0:0",
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")?32==t||1==t||6==t||7==t||8==t||9==t||13==t||999==t||999==t||33==t||36==t||40==t||42==t||43==t||44==t||49==t||51==t||52==t||53==t||57==t||61==t||89==t||64==t||70==t||73==t||74==t||76==t||79==t||85==t||86==t||88==t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5]):0==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-50)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-100))))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):60==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[60][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-50)+(2*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-100)+(3*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-200)+(5*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-300)+(7*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-400)+10*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-450))))))))*(1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])/25)/5)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):32>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):61>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):89>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",89,0)/100):0:0"
            ],
            "trade": {
                "index": 4,
                "item": "w7B1b",
                "costGrowth": 1.4,
                "vaultUpgrade": 32,
                "vaultRaiseBoosted": false
            },
            "mostListed": undefined,
            "index": 32,
            "raisedMax": undefined,
            "traded": true,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    32
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(33, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Storage Slots"),
            "baseCost": 5000,
            "costScaling": 4,
            "maxLevel": 24,
            "value": 1,
            "unlockRequirement": 1100,
            "description": new GameText("+{_more_slots_in_your_Storage_Chest!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Great_for_moving_items_between_players!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "Math.round(12*m._customBlock_Summoning(\"EventShopOwned\",10,0)+16*m._customBlock_Summoning(\"EventShopOwned\",11,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",33,0)+(22*m._customBlock_Thingies(\"Have_bon_x\",0,0)+27*m._customBlock_Thingies(\"Have_bon_y\",0,0))))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 33,
            "raisedMax": 34,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    33
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 4.951270080442077e+23
        }),
        new VaultShopRowBase(34, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Recipe_for_Profit"),
            "baseCost": 8000,
            "costScaling": 1.35,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 1140,
            "description": new GameText("+{%_Coins_per_recipe_unlocked_from_Taskboard!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Total_bonus:+$%_Coins"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Talk_to_Grasslands_Gary_in_World_1_town,_then_UNLOCKS_in_the_top_right._Spend_trophies_from_completing_tasks_to_get_new_Anvil_Recipes!")
            ],
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 34
            },
            "index": 34,
            "raisedMax": 85,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    34
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2765508909448522
        }),
        new VaultShopRowBase(35, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Schoolin'_the_Fish$"),
            "baseCost": 15000,
            "costScaling": 1.5,
            "maxLevel": 20,
            "value": 1,
            "unlockRequirement": 1210,
            "description": new GameText("+{%_Class_EXP_per_POW_10_fish_caught."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Total_Bonus:+$%_Class_EXP"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("You_don't_know_how_to_fish?_World_2_my_friend,_left_of_town_can't_miss_it!")
            ],
            "reads": [
                "i=m._customBlock_Windwalker(\"CompassBonus\",51,0)+(m._customBlock_Holes(\"B_UPG\",47,0)+(w._customBlock_ExpMulti(999)+(m._customBlock_Summoning(\"GrimoireUpgBonus\",24,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",3,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",35,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[345]))+m._customBlock_Holes(\"B_UPG\",83,40))))))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 35,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    35
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 5762856775.185099
        }),
        new VaultShopRowBase(36, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Straight_to_Storage"),
            "baseCost": 3000000,
            "costScaling": 1.85,
            "maxLevel": 1,
            "value": 1,
            "unlockRequirement": 1260,
            "description": new GameText("You_can_now_deposit_resources_from_AFK_straight_to"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("storage._Other_items_will_still_drop_on_the_ground."),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "10>c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])&&(e.setFont(c.getFont(295)),e.drawString(\"u\",13,187+22*Math.round(Math.max(Math.min(this._GainsDisplayList.length,15)-4,0)))),1<=m._customBlock_Summoning(\"VaultUpgBonus\",36,0)&&0==this._SpliceHappened&&(e.setFont(c.getFont(295)),1==p._customBlock_IsXYmouseWithinBounds(this.actor.getX()-8,this.actor.getX()+97,this.actor.getY()+(168+22*Math.round(this._NumOfItems)),this.actor.getY()+(242+22*Math.round(this._NumOfItems)))&&c.isMouseDown()?this._DummyText=\"w\":this._DummyText=\"v\",e.drawString(this._DummyText,13,189+22*Math.round(Math.max(Math.min(this._GainsDisplayList.length,15)-4,0)))),1==this._MouseDown&&(e.setFont(c.getFont(295)),e.drawString(\"!\",177,this._MouseDownY)),1==this._RerollStatus&&c.setYForImage(this._RerollImg,17+7*v._customBlock_SinTime(1.4)),1==this._SpliceStatus&&(1==this._RerollStatus?c.setYForImage(this._SpliceImg,77+7*v._customBlock_Trigg(\"sin\",-.15,1.4)):c.setYForImage(this._SpliceImg,17+7*v._customBlock_SinTime(1.4))),1.2<this._AwayGainFoodMulti&&(e.setFont(c.getFont(75)),this._DummyText=\"\"+Math.round(100*this._AwayGainFoodMulti)/100,2>this._DummyText.length?this._DummyText+=\".00\":3>this._DummyText.length&&(this._DummyText+=\"0\"),e.drawString(this._DummyText+\"x\",411,108)),0<c.asNumber(a.engine.getGameAttribute(\"CurrenciesOwned\").h.AFKdoubles)&&0<this._DoubleAvailable&&1==this._EnableDOUBLER&&(e.setFont(c.getFont(80)),e.drawString(\"\"+Math.round(c.asNumber(a.engine.getGameAttribute(\"CurrenciesOwned\").h.AFKdoubles)),55,Math.round(205+22*Math.max(Math.min(this._GainsDisplayList.length,15)-4,0)))),e.setFont(c.getFont(109)),t=0,i=0|Math.min(this._GainsDisplayList.length,15)",
                "(1<=m._customBlock_Summoning(\"VaultUpgBonus\",36,0)&&0==this._SpliceHappened)",
                "(1<=m._customBlock_Summoning(\"VaultUpgBonus\",36,0)&&0==this._SpliceHappened)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 36,
            "raisedMax": 1,
            "traded": false,
            "boosted": false,
            "bundled": false,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    36
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 3000000
        }),
        new VaultShopRowBase(37, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bubble_Money"),
            "baseCost": 36000,
            "costScaling": 1.7,
            "maxLevel": 10,
            "value": 1,
            "unlockRequirement": 1320,
            "description": new GameText("+{%_Coins_from_Mobs_for_each_time_you_upgrade"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("an_Alchemy_Bubble._Total_Bonus:+$%_Coins"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("This_bonus_only_counts_the_first_100_Levels_of_each_bubble._Sorry_endgamers,_those_big_ahh_bubbles_you_got_dont_count!")
            ],
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 37,
            "raisedMax": 20,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    37
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2091145121.914705
        }),
        new VaultShopRowBase(38, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Drip_Drip_Drip"),
            "baseCost": 55000,
            "costScaling": 1.35,
            "maxLevel": 20,
            "value": 5,
            "unlockRequirement": 1400,
            "description": new GameText("+{%_faster_Liquid_Generation_for_Alchemy."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("This_is_one_of_the_costs_to_upgrade_bubbles!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[106])>t?c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[123])>t?1.9500000000000002*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100):1.5*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100):(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100)",
                "c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[106])>t?c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[123])>t?1.9500000000000002*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100):1.5*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100):(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100)",
                "c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[106])>t?c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[123])>t?1.9500000000000002*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100):1.5*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100):(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN2)+(k._customBlock_StampBonusOfTypeX(\"LiquidSpd\")+(q._customBlock_SaltLick(5)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",20,0)+m._customBlock_Summoning(\"VaultUpgBonus\",38,0)))))/100)*(1-7.5*(q._customBlock_MainframeBonus(6)-1)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",12,0)/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 38,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    38
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1277793949.1186342
        }),
        new VaultShopRowBase(39, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Active_Learning"),
            "baseCost": 85000,
            "costScaling": 1.1,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 1470,
            "description": new GameText("}x_more_Class_EXP_gained_from_defeating_monsters"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("while_the_game_is_open."),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "t=a.engine.getGameAttribute(\"dummyDamageDealt\")*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[40])+(v._customBlock_CardBonusREAL(20)+m._customBlock_Summoning(\"VaultUpgBonus\",39,0)))/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.ExpActive)+q._customBlock_Shrine(6))/100)*(1+c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[8].behaviors.getBehavior(\"ActorEvents_481\"),ma)._GenINFO[77])/100)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 39
            },
            "index": 39,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    39
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 329657842258.5163
        }),
        new VaultShopRowBase(40, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Stunning_Talent"),
            "baseCost": 120000,
            "costScaling": 1.14,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 1540,
            "description": new GameText("+{_Talent_Points_for_your_Subclass._Talk_to"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Specius_in_World_2_Map_3_to_get_your_subclass!!!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.TalentDL2.push(Math.floor(3*(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])-29)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDL[1])+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDLbonus[2])+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Tab3Pts)+(k._customBlock_StampBonusOfTypeX(\"Talent3\")+(5*q._customBlock_AchieveStatus(166)+10*q._customBlock_AchieveStatus(170)+(q._customBlock_FlurboShop(1)+(8*q._customBlock_AchieveStatus(219)+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",12,-1)+(m._customBlock_Summoning(\"VaultUpgBonus\",40,0)+m._customBlock_Companions(20)))))))))-c.asNumber(e[2])))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 40
            },
            "index": 40,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    40
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 41273091537442.61
        }),
        new VaultShopRowBase(41, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bug_Power_En_Masse$"),
            "baseCost": 170000,
            "costScaling": 1.5,
            "maxLevel": 20,
            "value": 1,
            "unlockRequirement": 1620,
            "description": new GameText("+{%_Total_Damage_per_POW_10_bugs_caught."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Total_Bonus:+$%_DMG"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "q._customBlock_WorkbenchStuff(\"AdditionExtraDMG\",0,0)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"7dmg\"])/100)*(1+m._customBlock_RiftStuff(\"eclipseSkulls\",0)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",34,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"Dream\")[6])/10)*(1+m._customBlock_Ninja(\"PristineBon\",0,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",79,0)/100)*(1+m._customBlock_Holes2(\"Cglunko_upgBon\",19,0)/100)*(1+(w._customBlock_GetBuffBonuses(108,2)+m._customBlock_Thingies(\"FriendBonusStatz\",0,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.PctDmg)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Divinity\")[25])-10)*q._customBlock_getbonus2(1,507,-1)+Math.floor(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])-200)/50)*q._customBlock_getbonus2(1,50,-1))))/100)*(1+(m._customBlock_Summoning(\"GrimoireUpgBonus\",35,0)+m._customBlock_GetSetBonus(\"LUSTRE_SET\",\"Bonus\",0,0)+q._customBlock_Shrine(0)+m._customBlock_Holes(\"MonumentROGbonuses\",0,6)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"12c\"])+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"21c\"])+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"23c\"]))+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[20]))+(m._customBlock_Sailing(\"ArtifactBonus\",25,0)+(m._customBlock_AtomCollider(\"AtomBonuses\",9,0)+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",5,-1)+(m._customBlock_GamingStatType(\"MSA_Bonus\",0,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[178])*m._customBlock_Dreamstuff(\"AllShimmerBonuses\",0)+(m._customBlock_FarmingStuffs(\"CropSCbonus\",0,0)+m._customBlock_Summoning(\"VaultUpgBonus\",41,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[346])))))))))/100)*(1+(m._customBlock_RiftStuff(\"RiftSkillETC\",0)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.pctDmg1)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.pctDmg2)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.pctDmg3)+(m._customBlock_Sailing(\"ArtifactBonus\",2,0)+(m._customBlock_Sailing(\"ArtifactBonus\",8,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W5)*Math.floor(Math.max(w._customBlock_TotalStats(\"STR\"),w._customBlock_TotalStats(\"LUK\"))/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A5)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M5)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)+(q._customBlock_WorkbenchStuff(\"ConstMasteryBonus\",1,0)+(m._customBlock_Summoning(\"TomeBonus\",0,0)+(m._customBlock_Windwalker(\"CompassBonus\",48,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",41,0)+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[419]))))))))))))/100)*(1+(k._customBlock_GetTalentNumber(1,6)+(q._customBlock_SaltLick(9)+(v._customBlock_EtcBonuses(\"45\")+q._customBlock_prayersReal(15,0)))+(q._customBlock_MainframeBonus(0)+(q._customBlock_MainframeBonus(11)+q._customBlock_MainframeBonus(110))+(m._customBlock_Sailing(\"ArtifactBonus\",27,0)+(m._customBlock_Sailing(\"ArtifactBonus\",29,0)+(m._customBlock_Holes(\"B_UPG\",84,100)+(q._customBlock_ArcadeBonus(46)+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[435])))))))/100)*(1+(m._customBlock_Companions(10)+m._customBlock_Companions(156)+(v._customBlock_CardBonusREAL(42)+q._customBlock_CardSetBonuses(0,\"5\")))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 41,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    41
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 65205375137.379166
        }),
        new VaultShopRowBase(42, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Vial_Overtune"),
            "baseCost": 245000,
            "costScaling": 25,
            "maxLevel": 3,
            "value": 10,
            "unlockRequirement": 1700,
            "description": new GameText("All_vials_give_}x_higher_bonuses."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Find_vials_in_the_3rd_tab_at_the_top_of_ALCHEMY!")
            ],
            "reads": [
                "e=a.engine.getGameAttribute(\"DNSM\"),s=a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i],e.h.CauldStatDL1=s,34<c.asNumber(a.engine.getGameAttribute(\"Rift\")[0])?(e=a.engine.getGameAttribute(\"DNSM\"),s=2*c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[8].behaviors.getBehavior(\"ActorEvents_481\"),ma)._GenINFO[108]),e.h.CauldStatDNzz=s):a.engine.getGameAttribute(\"DNSM\").h.CauldStatDNzz=0,e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDNzz)+m._customBlock_Summoning(\"VaultUpgBonus\",42,0),e.h.CauldStatDNzz=s,2==q._customBlock_MainframeBonus(10)?2*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDNzz)/100)*(1+m._customBlock_Summoning2(\"MeritocBonusz\",20,0)/100)*w._customBlock_ArbitraryCode5Inputs(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDL1[3]),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDL1[1]),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDL1[2]),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i]),0,0):(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDNzz)/100)*(1+m._customBlock_Summoning2(\"MeritocBonusz\",20,0)/100)*w._customBlock_ArbitraryCode5Inputs(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDL1[3]),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDL1[1]),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDL1[2]),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i]),0,0)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 42,
            "raisedMax": 13,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    42
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.5212344523105356e+22
        }),
        new VaultShopRowBase(43, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Active_Murdering"),
            "baseCost": 400000,
            "costScaling": 1.35,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 1780,
            "description": new GameText("Killing_monsters_open_portals_}x_faster_while"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("the_game_is_open."),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(1+m._customBlock_Summoning(\"VaultUpgBonus\",43,0)/100)*(w._customBlock_ArbitraryCode(\"KillPerKill\")+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MultiKillPlay)/100)"
            ],
            "trade": {
                "index": 5,
                "item": "Critter7A",
                "costGrowth": 1.06,
                "vaultUpgrade": 43,
                "vaultRaiseBoosted": false
            },
            "mostListed": {
                "upgrade": 43
            },
            "index": 43,
            "raisedMax": undefined,
            "traded": true,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    43
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(44, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Card_Retirement"),
            "baseCost": 50000000,
            "costScaling": 1,
            "maxLevel": 1,
            "value": 1,
            "unlockRequirement": 1850,
            "description": new GameText("Cards_that_give_Card_Drop_Rate_bonuses_become"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("PASSIVE,_so_you_never_need_to_equip_them_again!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("These_are_the_first_of_MANY_cards_you_will_turn_passive!_You'll_find_more_ways_in_the_RIFT_in_World_4!")
            ],
            "reads": [
                ".1<m._customBlock_Summoning(\"VaultUpgBonus\",44,0)&&(i=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,N=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[12]),i.h[N]=0)",
                "-1!=(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])).indexOf(\"Choppin\")&&.1<m._customBlock_RiftStuff(\"RiftSkillBonus,2\",2)?(R=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,N=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),b=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),A=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,y=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),A=b+c.asNumber(A.h[y]),R.h[N]=A):-1!=(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])).indexOf(\"Fishing\")&&.1<m._customBlock_RiftStuff(\"RiftSkillBonus,3\",2)?(R=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,i=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),s=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),N=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,b=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),G=s+c.asNumber(N.h[b]),R.h[i]=G):-1!=(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])).indexOf(\"Catching\")&&.1<m._customBlock_RiftStuff(\"RiftSkillBonus,5\",2)?(R=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,G=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),s=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),b=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,i=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),b=s+c.asNumber(b.h[i]),R.h[G]=b):(-1!=(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])).indexOf(\"Trapping\")||\"+{%_Shiny_Critter_Chance\"==a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])&&.1<m._customBlock_RiftStuff(\"RiftSkillBonus,6\",2)?(R=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,G=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),r=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),i=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,b=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),r+=c.asNumber(i.h[b]),R.h[G]=r):(\"+{%_Charge_Rate\"==a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]||\"+{_Starting_Pts_in_Worship\"==a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]||\"+{%_Max_Charge\"==a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])&&.1<m._customBlock_RiftStuff(\"RiftSkillBonus,8\",2)?(b=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,G=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),r=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),i=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,N=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),r+=c.asNumber(i.h[N]),b.h[G]=r):-1!=(\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3])).indexOf(\"Spelunking\")&&.1<m._customBlock_RiftStuff(\"RiftSkillBonus,18\",2)?(r=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,R=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),d=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),_=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,G=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),d+=c.asNumber(_.h[G]),r.h[R]=d):\"+{%_Card_Drop_Chance\"==a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]&&.1<m._customBlock_Summoning(\"VaultUpgBonus\",44,0)&&(r=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,_=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),d=w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"\"+d)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[4]),R=a.engine.getGameAttribute(\"DNSM\").h.CardBonusS,G=\"\"+h.string(a.engine.getGameAttribute(\"DNSM\").h.CardBonusSdl[3]),d+=c.asNumber(R.h[G]),r.h[_]=d)",
                "this._GenINFO.push(0),this._GenINFO.push(0),this._GenINFO.push(-1),this._GenINFO.push(0),this._GenINFO.push(-1),this._GenINFO.push(-1),this._GenINFO.push(2+c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[66])),this._GenINFO.push(0),this._GenINFO.push(0),this._GenINFO.push(-1),this._GenINFO.push(-1),this._GenINFO.push(0),this._GenINFO.push(new l),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,0\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[24]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[25]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[33]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[34]),g.h[d]=1),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,2\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[27]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[28]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[36]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[37]),g.h[d]=1),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,3\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[30]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[31]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[39]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[45]),g.h[d]=1),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,5\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[32]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[40]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[41]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[75]),g.h[d]=1),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,6\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[53]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[57]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[58]),g.h[d]=1),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,8\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[54]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[55]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[52]),g.h[d]=1),.1<m._customBlock_RiftStuff(\"RiftSkillBonus,18\",2)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[97]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[98]),g.h[d]=1,g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[99]),g.h[d]=1),.1<m._customBlock_Summoning(\"VaultUpgBonus\",44,0)&&(g=this._GenINFO[128],d=\"\"+h.string(a.engine.getGameAttribute(\"CustomMaps\").h.IDforCardBonus.h[12]),g.h[d]=0)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 44,
            "raisedMax": 1,
            "traded": false,
            "boosted": false,
            "bundled": false,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    44
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 50000000
        }),
        new VaultShopRowBase(45, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Go_Go_Secret_Kangaroo_Mouse"),
            "baseCost": 580000,
            "costScaling": 1.1,
            "maxLevel": 250,
            "value": 10,
            "unlockRequirement": 1920,
            "description": new GameText("+{%_Bluefish_for_Poppy_the_Kangaroo_Mouse!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Poppy_the_Kangaroo_Mouse_is_over_at_the_SECRET_oasis,_buy_the_Map_from_the_bottom_of_the_World_2_town_shop_to_go_find_them!!!")
            ],
            "reads": [
                "(1+Math.min(5,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[275])))*Math.max(1,1+.5*(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[275])-5)*m._customBlock_Summoning(\"RooMegafeather\",5,0))*m._customBlock_Summoning(\"RooRESETbon\",0,0)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",45,0)/100)*(1+3*q._customBlock_Breeding(\"PetArenaCrucBonus\",\"0\",7,0))*(1+m._customBlock_Holes(\"GambitBonuses\",8,0)/100)*(1+p._customBlock_OreMunch(\"UpgBonus\",4,2)/100)*(1+p._customBlock_JellyOperation(\"RoG_BonusQTY\",20,0)/100)*(1+m._customBlock_Holes2(\"Fountain_BonTOT\",1,18)/100)*(1+m._customBlock_Summoning2(\"MeritocBonusz\",12,0)/100)*(1+4*m._customBlock_Summoning(\"EventShopOwned\",52,0))*(10*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[268])+(100*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[297])+1e3*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[304]))+(50*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[273])+200*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[278])))*m._customBlock_Summoning(\"RooShinyMulti\",-1,0)*(1+8*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[299])/100)"
            ],
            "trade": {
                "index": 6,
                "item": "Refinery5",
                "costGrowth": 1.1,
                "vaultUpgrade": 45,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 45
            },
            "index": 45,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    45
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(46, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("All_Armoured_Up"),
            "baseCost": 700000,
            "costScaling": 1.15,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 2000,
            "description": new GameText("All_equipment_gives_}x_more_DEF_stat."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("You'll_need_this_to_not_die_from_monsters!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(-1!=q._customBlock_Dungon()?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.TotalStatsDN)+q._customBlock_DungeonStat(\"DEF\")):1==m._customBlock_Summoning(\"GrimoireWraith\",0,0)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=m._customBlock_Summoning(\"Grimoire_DEF\",0,0)):1==m._customBlock_Windwalker(\"CompassTempest\",0,0)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=m._customBlock_Windwalker(\"Compass_DEF\",0,0)):1==m._customBlock_ArcaneType(\"TesseractArcanist\",0,0)?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=m._customBlock_ArcaneType(\"Arcane_DEF\",0,0)):(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP,i=Math.floor(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h.def)+v._customBlock_CardBonusREAL(26)+Math.min(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0]),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.DefPct))+(k._customBlock_StampBonusOfTypeX(\"BaseDef\")+v._customBlock_EtcBonuses(\"50\")+q._customBlock_ArcadeBonus(1)+w._customBlock_ArbitraryCode(\"StatueBonusGiven7\"))+(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.TotalStatsDN)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.DefPct)+m._customBlock_Summoning(\"VaultUpgBonus\",46,0)+(v._customBlock_CardBonusREAL(15)+m._customBlock_Companions(21)+3*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6a2\")))/100)+(p._customBlock_MealBonus(\"Def\")+k._customBlock_GetTalentNumber(2,122))))*(1+(q._customBlock_Shrine(1)+p._customBlock_GetBribeBonus(\"22\"))/100)*Math.max(.05,1-(q._customBlock_prayersReal(15,1)+q._customBlock_prayersReal(16,1))/100)*(1+(p._customBlock_GoldFoodBonuses(\"Defence\")+k._customBlock_GetTalentNumber(1,9)+(v._customBlock_EtcBonuses(\"7\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h.DefPct)+(w._customBlock_GetBuffBonuses(124,1)+(q._customBlock_CardSetBonuses(0,\"4\")+(q._customBlock_FlurboShop(6)+(p._customBlock_chipBonuses(\"def\")+m._customBlock_GetSetBonus(\"AMAROK_SET\",\"Bonus\",0,0))))))))/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+m._customBlock_Summoning(\"VotingBonusz\",3,0))/100)+(m._customBlock_Summoning(\"RooBonuses\",1,0)+m._customBlock_Summoning(\"VaultUpgBonus\",5,0))),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatMAP.h[e])"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 46
            },
            "index": 46,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    46
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 729951859055002.6
        }),
        new VaultShopRowBase(47, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Daily_Mailbox"),
            "baseCost": 1100000,
            "costScaling": 2.5,
            "maxLevel": 10,
            "value": 1,
            "unlockRequirement": 2080,
            "description": new GameText("Get_{_Post_Office_boxes_every_day_you_open"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("up_IdleOn_and_play_it!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(200==a.engine.getGameAttribute(\"CurrentMap\")&&(c.setValueForScene(a.engine.getGameAttribute(\"SceneEvents_n\"),\"_TRIGGEREDtext\",\"b\"),c.shoutToScene(\"_customEvent_W5stuff\")),a.engine.getGameAttribute(\"OptionsListAccount\")[347]=Math.round(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[347])+m._customBlock_Summoning(\"VaultUpgBonus\",47,0)),a.engine.getGameAttribute(\"OptionsListAccount\")[348]=0,1==m._customBlock_Ninja(\"EmporiumBonus\",16,0)||1==a.engine.getGameAttribute(\"BundlesReceived\").h.bun_s)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 47,
            "raisedMax": 20,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    47
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 66697389001508.016
        }),
        new VaultShopRowBase(48, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Buildie_Sheepie"),
            "baseCost": 1500000,
            "costScaling": 1.65,
            "maxLevel": 20,
            "value": 2,
            "unlockRequirement": 2160,
            "description": new GameText("+{%_Construction_SPD_per_POW_10_Sheepie_Kills."),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("$%_Build_SPD"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("Construction_is_a_World_3_feature._Sheepies_are_also_World_3._Just_tellin'_ya_incase_you're_still_in_World_2!")
            ],
            "reads": [
                "e=a.engine.getGameAttribute(\"PlayerDATABASE\"),i=\"\"+h.string(a.engine.getGameAttribute(\"GetPlayersUsernames\")[0|t]),s=3*Math.pow(c.asNumber(e.h[i].h.Lv0[8])/2+.7,1.6),e=a.engine.getGameAttribute(\"PlayerDATABASE\"),i=\"\"+h.string(a.engine.getGameAttribute(\"GetPlayersUsernames\")[0|t]),r=1+c.asNumber(e.h[i].h.Lv0[8])*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Construction)/100,_=k._customBlock_StampBonusOfTypeX(\"BuildProd\"),e=a.engine.getGameAttribute(\"PlayerDATABASE\"),i=\"\"+h.string(a.engine.getGameAttribute(\"GetPlayersUsernames\")[0|t]),o=1+(_+.25*c.asNumber(e.h[i].h.PostOfficeInfo[17][0])+(q._customBlock_GuildBonuses(5)+(v._customBlock_EtcBonuses(\"30\")+(Math.min(5,5*q._customBlock_AchieveStatus(153))+(q._customBlock_WorkbenchStuff(\"ConstMasteryBonus\",2,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Contspd)+q._customBlock_ArcadeBonus(44)+(m._customBlock_Summoning(\"VotingBonusz\",18,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0)+m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",1,0)))))))))/100,_=(1+m._customBlock_Summoning(\"WinBonus\",13,0)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",25,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6turtle\"])/100),u=\"\"+h.string(a.engine.getGameAttribute(\"CustomLists\").h.TalentDescriptions[131][1][2])",
                "D.contains(this._DL1,\"\"+Math.round(s+c.asNumber(this._GenINFO[160])))&&(1e8>m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)?this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0))+\"______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*m._customBlock_Summoning(\"VaultKillzTotal\",4+this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0))):this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)/1e6)+\"million______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*m._customBlock_Summoning(\"VaultKillzTotal\",4+this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)))),c.asNumber(this._GenINFO[160]),15==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+Math.round(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),34==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+Math.round(m._customBlock_Summoning(\"VaultKillzTotal\",8,0)*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),35==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[345]))))),37==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",9,0)*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),41==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[346]))))),48==Math.round(s+c.asNumber(this._GenINFO[160]))&&(1e8>m._customBlock_Summoning(\"VaultKillzTotal\",10,0)?this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",10,0))+\"______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0))):this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",10,0)/1e6)+\"million___Total:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0)))),70==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0)))),e.drawString(this._DT2,223,Math.round(102+66*s))",
                "D.contains(this._DL1,\"\"+Math.round(s+c.asNumber(this._GenINFO[160])))&&(1e8>m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)?this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0))+\"______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*m._customBlock_Summoning(\"VaultKillzTotal\",4+this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0))):this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)/1e6)+\"million______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*m._customBlock_Summoning(\"VaultKillzTotal\",4+this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)))),c.asNumber(this._GenINFO[160]),15==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+Math.round(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),34==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+Math.round(m._customBlock_Summoning(\"VaultKillzTotal\",8,0)*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),35==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[345]))))),37==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",9,0)*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),41==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[346]))))),48==Math.round(s+c.asNumber(this._GenINFO[160]))&&(1e8>m._customBlock_Summoning(\"VaultKillzTotal\",10,0)?this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",10,0))+\"______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0))):this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",10,0)/1e6)+\"million___Total:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0)))),70==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0)))),e.drawString(this._DT2,223,Math.round(102+66*s))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 48,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    48
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 7721542210834.367
        }),
        new VaultShopRowBase(49, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Quest_KAPOW!"),
            "baseCost": 2200000,
            "costScaling": 1.08,
            "maxLevel": 200,
            "value": 1,
            "unlockRequirement": 2240,
            "description": new GameText("Raises_the_max_LV_of_the_star_talent_to_{"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("You'll_see_this_star_talent_on_Page_1."),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("This_star_talent_tracks_how_many_different_quests_you've_done_on_ANY_player._No_need_to_do_the_same_quest_twice!!!")
            ],
            "reads": [
                "a.engine.getGameAttribute(\"SkillLevelsMAX\")[10]=100+(k._customBlock_GetTalentNumber(1,81)+(k._customBlock_GetTalentNumber(2,143)+q._customBlock_getbonus2(1,51,-1))),5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[11])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[11]=100+(k._customBlock_GetTalentNumber(1,293)+(k._customBlock_GetTalentNumber(2,368)+q._customBlock_getbonus2(1,52,-1)))),5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[12])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[12]=100+(k._customBlock_GetTalentNumber(1,488)+(k._customBlock_GetTalentNumber(2,533)+q._customBlock_getbonus2(1,53,-1)))),10<c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[75]=100+k._customBlock_GetTalentNumber(1,38)),5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[23])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[23]=100+(k._customBlock_GetTalentNumber(2,38)+q._customBlock_getbonus2(1,54,-1))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[87])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[87]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,114),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[87])),a.engine.getGameAttribute(\"SkillLevelsMAX\")[86]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,129),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[86]))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[266])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[266]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,294),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[266])),a.engine.getGameAttribute(\"SkillLevelsMAX\")[267]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,309),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[267]))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[446])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[446]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,474),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[2][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[446])),a.engine.getGameAttribute(\"SkillLevelsMAX\")[447]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,489),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[2][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[447]))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[79])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[79]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,39),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[3][0])),100)),-.5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[625])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[625]=Math.floor(Math.max(1,c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[3][5])+p._customBlock_MealBonus(\"TPpete\")))),0<m._customBlock_Summoning(\"VaultUpgBonus\",49,0)&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[658]=m._customBlock_Summoning(\"VaultUpgBonus\",49,0))",
                "a.engine.getGameAttribute(\"SkillLevelsMAX\")[10]=100+(k._customBlock_GetTalentNumber(1,81)+(k._customBlock_GetTalentNumber(2,143)+q._customBlock_getbonus2(1,51,-1))),5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[11])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[11]=100+(k._customBlock_GetTalentNumber(1,293)+(k._customBlock_GetTalentNumber(2,368)+q._customBlock_getbonus2(1,52,-1)))),5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[12])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[12]=100+(k._customBlock_GetTalentNumber(1,488)+(k._customBlock_GetTalentNumber(2,533)+q._customBlock_getbonus2(1,53,-1)))),10<c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[75]=100+k._customBlock_GetTalentNumber(1,38)),5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[23])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[23]=100+(k._customBlock_GetTalentNumber(2,38)+q._customBlock_getbonus2(1,54,-1))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[87])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[87]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,114),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[87])),a.engine.getGameAttribute(\"SkillLevelsMAX\")[86]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,129),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[86]))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[266])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[266]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,294),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[266])),a.engine.getGameAttribute(\"SkillLevelsMAX\")[267]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,309),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[267]))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[446])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[446]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,474),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[2][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[446])),a.engine.getGameAttribute(\"SkillLevelsMAX\")[447]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,489),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[2][1])),c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[447]))),1<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[79])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[79]=Math.max(100+Math.min(k._customBlock_GetTalentNumber(1,39),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[3][0])),100)),-.5<c.asNumber(a.engine.getGameAttribute(\"SkillLevelsMAX\")[625])&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[625]=Math.floor(Math.max(1,c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[3][5])+p._customBlock_MealBonus(\"TPpete\")))),0<m._customBlock_Summoning(\"VaultUpgBonus\",49,0)&&(a.engine.getGameAttribute(\"SkillLevelsMAX\")[658]=m._customBlock_Summoning(\"VaultUpgBonus\",49,0))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 49
            },
            "index": 49,
            "raisedMax": 235,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    49
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1967700294208723.8
        }),
        new VaultShopRowBase(50, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Critters_'n_Souls"),
            "baseCost": 3500000,
            "costScaling": 1.06,
            "maxLevel": 300,
            "value": 1,
            "unlockRequirement": 2320,
            "description": new GameText("+{%_more_Critters_and_Souls_from_all_sources!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": [
                new GameText("These_will_become_a_LOT_easier_to_collect_after_building_the_Automation_Arm_in_Construction!_A_LOT_less_running_around!")
            ],
            "reads": [
                "\"ExpRewards\"==e?Math.floor(15*Math.pow(q._customBlock_WorshipStuff(\"TrialType\",a.engine.getGameAttribute(\"CurrentMap\"))+1,2)*w._customBlock_skillstats2(\"WorshipEXPmulti\")*Math.pow(q._customBlock_WorshipStuff(\"WaveMultiplier\",0),.9)):\"SoulRewards\"==e?Math.floor(5*(1+q._customBlock_WorshipStuff(\"EfficiencyBonusQTY\",0)/100)*q._customBlock_WorshipStuff(\"WaveMultiplier\",0)*(1+(p._customBlock_TotalFoodBonuses(\"WorshipSoulBoosts\")+(m._customBlock_GetSetBonus(\"DEMENTIA_SET\",\"Bonus\",0,0)+m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",3,0)))/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(24)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)):\"WaveMultiplier\"==e?0==a.engine.getGameAttribute(\"TotemInfo\")[0][0|q._customBlock_WorshipStuff(\"TrialType\",a.engine.getGameAttribute(\"CurrentMap\"))]?0:Math.pow((5+c.asNumber(a.engine.getGameAttribute(\"TotemInfo\")[0][0|q._customBlock_WorshipStuff(\"TrialType\",a.engine.getGameAttribute(\"CurrentMap\"))]))/10,2.6):\"EfficiencyBonusQTY\"==e?w._customBlock_skillstats2(\"WorshipEfficiency\")>=c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.WorshipBASEinfos[0|q._customBlock_WorshipStuff(\"TrialType\",a.engine.getGameAttribute(\"CurrentMap\"))][7])?Math.floor(100*Math.pow(w._customBlock_skillstats2(\"WorshipEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.WorshipBASEinfos[0|q._customBlock_WorshipStuff(\"TrialType\",a.engine.getGameAttribute(\"CurrentMap\"))][7])),.25)):0:\"SkullPts\"==e?4==t?8:3==t?5:2==t?3:1==t?2:1:\"SkullCurrency\"==e?6<=t?Math.floor((250*Math.pow(Math.round(t-6),1.5)+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/1))*(1+q._customBlock_SaltLick(6)/100)):5==t?Math.floor((150+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/1))*(1+q._customBlock_SaltLick(6)/100)):4==t?Math.floor((70+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/1))*(1+q._customBlock_SaltLick(6)/100)):3==t?Math.floor((25+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/2))*(1+q._customBlock_SaltLick(6)/100)):2==t?Math.round((10+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/3))*(1+q._customBlock_SaltLick(6)/100)):1==t?Math.round((5+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/4))*(1+q._customBlock_SaltLick(6)/100)):Math.round((2+Math.floor(c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[8])/5))*(1+q._customBlock_SaltLick(6)/100)):\"SkullTypeHP\"==e?500<t?4:100<t?3:20<t?2:4<t?1:0:\"TowerCritDmg\"==e?1.5:\"PrayerCost\"==e?6>c.asNumber(a.engine.getGameAttribute(\"PrayersUnlocked\")[0|t])?Math.round(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.PrayerInfo[0|t][6])*(1+(4+t/25)*c.asNumber(a.engine.getGameAttribute(\"PrayersUnlocked\")[0|t]))):9==t?Math.round(Math.min(2e9,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.PrayerInfo[0|t][6])*(1+(2+t/20)*c.asNumber(a.engine.getGameAttribute(\"PrayersUnlocked\")[0|t]))*Math.pow(1.3,c.asNumber(a.engine.getGameAttribute(\"PrayersUnlocked\")[0|t])-5))):Math.round(Math.min(2e9,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.PrayerInfo[0|t][6])*(1+(1+t/20)*c.asNumber(a.engine.getGameAttribute(\"PrayersUnlocked\")[0|t]))*Math.pow(1.12,c.asNumber(a.engine.getGameAttribute(\"PrayersUnlocked\")[0|t])-5))):69420",
                "\"CurrentMapADJ\"==e?-1==n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[78]?a.engine.getGameAttribute(\"CurrentMap\"):c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[78])][0]):\"TotalQTY\"==e?1e6<(1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0)?(1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0):Math.floor((1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0)):\"TotalEXP\"==e?(q._customBlock_TrappingStuffs(\"BaseQTY\",1)+.01)*(q._customBlock_TrappingStuffs(\"TrapEXPBonus\",0)+.01)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|q._customBlock_TrappingStuffs(\"MapNumToListNum\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))][5])*w._customBlock_skillstats2(\"TrappingEXPmulti\"):\"TotalRareChance\"==e?Math.max(.001,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|q._customBlock_TrappingStuffs(\"MapNumToListNum\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))][6])*Math.max(q._customBlock_TrappingStuffs(\"TrapRareBonus\",0),1)*(1+(k._customBlock_StampBonusOfTypeX(\"ShinyChance\")+2*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[1][2][5]))/100)*Math.max(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CritShiny),1)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Shiny1)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Shiny2))/100)*Math.pow(Math.max(1,k._customBlock_GetTalentNumber(1,313)),1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[7])/10))):\"RareBonusOnOpen\"==e?p._customBlock_TotalFoodBonuses(\"TrappingSpeedBoosts\")+(v._customBlock_CardBonusREAL(53)+(q._customBlock_TrappingStuffs(\"TrapMGbonus\",2)+q._customBlock_TrappingStuffs(\"TrapMGbonus\",5)+q._customBlock_ArcadeBonus(13))):\"RareBonusOnOpenMULTI\"==e?(1+m._customBlock_Summoning2(\"MeritocBonusz\",4,0)/100)*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",13,0)/100):\"NumOfTrapsPlaceable\"==e?-33==t?.5<c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])?Math.min(1,Math.ceil(c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])/1e3)):0:.5<c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])?(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),e=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][4]),1+c.asNumber(t.h[e].h.ID)):(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),e=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][4]),c.asNumber(t.h[e].h.ID)):\"TrapMGbonus\"==e?c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[99])>=25*(t+1)?c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[59][0|t]):0:1",
                "\"CurrentMapADJ\"==e?-1==n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[78]?a.engine.getGameAttribute(\"CurrentMap\"):c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[78])][0]):\"TotalQTY\"==e?1e6<(1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0)?(1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0):Math.floor((1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0)):\"TotalEXP\"==e?(q._customBlock_TrappingStuffs(\"BaseQTY\",1)+.01)*(q._customBlock_TrappingStuffs(\"TrapEXPBonus\",0)+.01)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|q._customBlock_TrappingStuffs(\"MapNumToListNum\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))][5])*w._customBlock_skillstats2(\"TrappingEXPmulti\"):\"TotalRareChance\"==e?Math.max(.001,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|q._customBlock_TrappingStuffs(\"MapNumToListNum\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))][6])*Math.max(q._customBlock_TrappingStuffs(\"TrapRareBonus\",0),1)*(1+(k._customBlock_StampBonusOfTypeX(\"ShinyChance\")+2*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[1][2][5]))/100)*Math.max(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CritShiny),1)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Shiny1)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Shiny2))/100)*Math.pow(Math.max(1,k._customBlock_GetTalentNumber(1,313)),1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[7])/10))):\"RareBonusOnOpen\"==e?p._customBlock_TotalFoodBonuses(\"TrappingSpeedBoosts\")+(v._customBlock_CardBonusREAL(53)+(q._customBlock_TrappingStuffs(\"TrapMGbonus\",2)+q._customBlock_TrappingStuffs(\"TrapMGbonus\",5)+q._customBlock_ArcadeBonus(13))):\"RareBonusOnOpenMULTI\"==e?(1+m._customBlock_Summoning2(\"MeritocBonusz\",4,0)/100)*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",13,0)/100):\"NumOfTrapsPlaceable\"==e?-33==t?.5<c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])?Math.min(1,Math.ceil(c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])/1e3)):0:.5<c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])?(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),e=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][4]),1+c.asNumber(t.h[e].h.ID)):(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),e=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][4]),c.asNumber(t.h[e].h.ID)):\"TrapMGbonus\"==e?c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[99])>=25*(t+1)?c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[59][0|t]):0:1",
                "\"CurrentMapADJ\"==e?-1==n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[78]?a.engine.getGameAttribute(\"CurrentMap\"):c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[7].behaviors.getBehavior(\"ActorEvents_340\"),ka)._GenINFO[78])][0]):\"TotalQTY\"==e?1e6<(1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0)?(1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0):Math.floor((1+p._customBlock_MealBonus(\"Critter\")/100)*(1+k._customBlock_TalentCalc(57)/100)*(1+q._customBlock_ArcadeBonus(23)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",50,0)/100)*q._customBlock_TrappingStuffs(\"BaseQTY\",1)*(1+q._customBlock_TrappingStuffs(\"EfficiencyBonusQTY\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))/100)*q._customBlock_TrappingStuffs(\"TrapQtyBonus\",0)):\"TotalEXP\"==e?(q._customBlock_TrappingStuffs(\"BaseQTY\",1)+.01)*(q._customBlock_TrappingStuffs(\"TrapEXPBonus\",0)+.01)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|q._customBlock_TrappingStuffs(\"MapNumToListNum\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))][5])*w._customBlock_skillstats2(\"TrappingEXPmulti\"):\"TotalRareChance\"==e?Math.max(.001,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TrappingInfo[0|q._customBlock_TrappingStuffs(\"MapNumToListNum\",q._customBlock_TrappingStuffs(\"CurrentMapADJ\",a.engine.getGameAttribute(\"CurrentMap\")))][6])*Math.max(q._customBlock_TrappingStuffs(\"TrapRareBonus\",0),1)*(1+(k._customBlock_StampBonusOfTypeX(\"ShinyChance\")+2*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[1][2][5]))/100)*Math.max(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CritShiny),1)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Shiny1)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.Shiny2))/100)*Math.pow(Math.max(1,k._customBlock_GetTalentNumber(1,313)),1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[7])/10))):\"RareBonusOnOpen\"==e?p._customBlock_TotalFoodBonuses(\"TrappingSpeedBoosts\")+(v._customBlock_CardBonusREAL(53)+(q._customBlock_TrappingStuffs(\"TrapMGbonus\",2)+q._customBlock_TrappingStuffs(\"TrapMGbonus\",5)+q._customBlock_ArcadeBonus(13))):\"RareBonusOnOpenMULTI\"==e?(1+m._customBlock_Summoning2(\"MeritocBonusz\",4,0)/100)*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",13,0)/100):\"NumOfTrapsPlaceable\"==e?-33==t?.5<c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])?Math.min(1,Math.ceil(c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])/1e3)):0:.5<c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[1][11])?(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),e=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][4]),1+c.asNumber(t.h[e].h.ID)):(t=a.engine.getGameAttribute(\"ItemDefinitionsGET\"),e=\"\"+h.string(a.engine.getGameAttribute(\"EquipmentOrder\")[1][4]),c.asNumber(t.h[e].h.ID)):\"TrapMGbonus\"==e?c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[99])>=25*(t+1)?c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[59][0|t]):0:1"
            ],
            "trade": {
                "index": 7,
                "item": "Coral4",
                "costGrowth": 1.06,
                "vaultUpgrade": 50,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 50
            },
            "index": 50,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    50
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(51, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Slight_Do-Over"),
            "baseCost": 5500000,
            "costScaling": 2.1,
            "maxLevel": 20,
            "value": 1,
            "unlockRequirement": 2400,
            "description": new GameText("Hold_down_on_a_Talent_to_refund,_doable_{_times"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("every_day._This_will_refund_the_points!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(0<c.asNumber(this._ScrollCircleINFO[83])&&0<=c.asNumber(this._ScrollCircleINFO[84])&&1<=c.asNumber(a.engine.getGameAttribute(\"SkillLevels\")[0|c.asNumber(this._ScrollCircleINFO[84])])&&(this._ScrollCircleINFO[83]=c.asNumber(this._ScrollCircleINFO[83])-1,0>=c.asNumber(this._ScrollCircleINFO[83])&&1<=m._customBlock_Summoning(\"VaultUpgBonus\",51,0)))",
                "(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[348])<m._customBlock_Summoning(\"VaultUpgBonus\",51,0))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 51,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    51
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.3203369949754828e+16
        }),
        new VaultShopRowBase(52, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Duplicate_Entries"),
            "baseCost": 100000000,
            "costScaling": 1,
            "maxLevel": 1,
            "value": 1,
            "unlockRequirement": 2470,
            "description": new GameText("Whenever_you_get_new_colosseum_tickets,_you_get"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("DOUBLE_the_amount!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "_=c.asNumber(r.h[o])+c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID]),s.h[i]=_,\"TixCol\"==\"\"+h.string(a.engine.getGameAttribute(\"InventoryOrder\")[0|this._ItemDragID])&&1<=m._customBlock_Summoning(\"VaultUpgBonus\",52,0)&&(s=a.engine.getGameAttribute(\"CurrenciesOwned\"),i=\"\"+h.string(a.engine.getGameAttribute(\"DummyMap\").h.lvReqToCraft),r=a.engine.getGameAttribute(\"CurrenciesOwned\"),o=\"\"+h.string(a.engine.getGameAttribute(\"DummyMap\").h.lvReqToCraft),_=c.asNumber(r.h[o])+c.asNumber(a.engine.getGameAttribute(\"ItemQuantity\")[0|this._ItemDragID]),s.h[i]=_)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 52,
            "raisedMax": 1,
            "traded": false,
            "boosted": false,
            "bundled": false,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    52
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 100000000
        }),
        new VaultShopRowBase(53, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Special_Talent"),
            "baseCost": 15000000,
            "costScaling": 1.08,
            "maxLevel": 150,
            "value": 1,
            "unlockRequirement": 2530,
            "description": new GameText("+{_Star_Talent_Points"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.TalentDL2.push(Math.floor(c.asNumber(a.engine.getGameAttribute(\"Lv0\")[0])-1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDL[0])+k._customBlock_GetTalentNumber(1,8)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TalentDLbonus[5])+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[64])+(k._customBlock_GetTalentNumber(1,622)+(k._customBlock_StampBonusOfTypeX(\"TalentS\")+(k._customBlock_GetTalentNumber(1,17)+(Math.floor(q._customBlock_GuildBonuses(11))+(q._customBlock_FlurboShop(1)+(Math.min(5*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w4b2\"),50)+(Math.min(15*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Boss2C\"),100)+Math.min(4*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"fallEvent1\"),100))+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",9,0)+(10*q._customBlock_AchieveStatus(212)+(20*q._customBlock_AchieveStatus(289)+(20*q._customBlock_AchieveStatus(305)+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",14,-1)+(p._customBlock_GetBribeBonus(\"32\")+(100*m._customBlock_RandomEvent(\"FractalIslandBonus\",5,999)+(m._customBlock_Summoning(\"VaultUpgBonus\",53,0)+m._customBlock_Companions(20)))))))))))))))))-c.asNumber(e[5])))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 53
            },
            "index": 53,
            "raisedMax": 185,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    53
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 286022842186677.9
        }),
        new VaultShopRowBase(54, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Kitchen_Dream-mare"),
            "baseCost": 25000000,
            "costScaling": 1.2,
            "maxLevel": 500,
            "value": 6,
            "unlockRequirement": 2600,
            "description": new GameText("}x_meal_cooking_speed"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Go_on_lad,_turn_that_kitchen_around!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.CookinzzDN1=0,c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[120])>t&&(a.engine.getGameAttribute(\"DNSM\").h.CookinzzDN1=2),10*(1+k._customBlock_TalentCalc(59)/100)*Math.max(1,m._customBlock_FarmingStuffs(\"CropSCbonus\",3,0))*Math.max(1,m._customBlock_TalentEnh(146))*(1+m._customBlock_Summoning(\"EventShopOwned\",53,0))*(1+9*m._customBlock_Thingies(\"ClamWorkBonus\",10,0))*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CookinzzDN1))*(1+m._customBlock_Summoning(\"VotingBonusz\",13,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",54,0)/100)*(1+p._customBlock_MealBonus(\"zMealFarm\")*Math.ceil((c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])+1)/50)/100)*Math.max(1,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.MealSpdz))*Math.max(1,m._customBlock_AtomCollider(\"AtomBonuses\",8,0))*(1+m._customBlock_GamingStatType(\"MSA_Bonus\",1,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"Cooking\")[0|t][6])/10)*(1+m._customBlock_Sailing(\"ArtifactBonus\",13,0)/100)*(9*q._customBlock_Breeding(\"PetArenaCrucBonus\",\"0\",5,0)+20*q._customBlock_Breeding(\"PetArenaCrucBonus\",\"0\",12,0)+1)*(1+m._customBlock_Minehead(\"Button_Bonuses\",7,0)/100)*(1+q._customBlock_ArcadeBonus(28)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6turtle\"])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MealCook)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"MealCook\")+Math.max(0,q._customBlock_MainframeBonus(114)))/100)*(1+p._customBlock_MealBonus(\"Mcook\")/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[58])/100)*(1+m._customBlock_Summoning(\"WinBonus\",15,0)/100)*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",4,0)/100)*(1+m._customBlock_Holes(\"MonumentROGbonuses\",0,2)/100)*Math.max(1,m._customBlock_Holes(\"B_UPG\",56,0))*(1+5*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6c1\")/100)*(1+m._customBlock_Holes(\"LampBonuses\",0,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6CookSpd\"])/100)*Math.max(1,q._customBlock_MainframeBonus(100))*(1+Math.min(6*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Boss4A\")+(20*q._customBlock_AchieveStatus(225)+10*q._customBlock_AchieveStatus(224)),100)/100)*(1+p._customBlock_MealBonus(\"KitchenEff\")*Math.floor((c.asNumber(a.engine.getGameAttribute(\"Cooking\")[0|t][6])+(c.asNumber(a.engine.getGameAttribute(\"Cooking\")[0|t][7])+c.asNumber(a.engine.getGameAttribute(\"Cooking\")[0|t][8])))/10)/100)"
            ],
            "trade": {
                "index": 8,
                "item": "Refinery6",
                "costGrowth": 1.1,
                "vaultUpgrade": 54,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 54
            },
            "index": 54,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    54
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(55, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Lab_Knowledge"),
            "baseCost": 40000000,
            "costScaling": 1.1,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 2700,
            "description": new GameText("+{%_Lab_EXP_Gain_for_all_players"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "1>Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\"))?Math.max(.1,Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25)*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+k._customBlock_GetTalentNumber(1,538)+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,11\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0))))))))))))))))))/100)):Math.max(.1,Math.floor(Math.max(Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\")),1))*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+(k._customBlock_GetTalentNumber(1,538)+k._customBlock_GetTalentNumber(1,464))+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,11\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0))))))))))))))))))/100))",
                "1>Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\"))?Math.max(.1,Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25)*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+k._customBlock_GetTalentNumber(1,538)+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,11\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0))))))))))))))))))/100)):Math.max(.1,Math.floor(Math.max(Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\")),1))*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+(k._customBlock_GetTalentNumber(1,538)+k._customBlock_GetTalentNumber(1,464))+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,11\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0))))))))))))))))))/100))",
                "\"LaboratoryEXPmulti_DispA\"==e?(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+(k._customBlock_GetTalentNumber(1,538)+k._customBlock_GetTalentNumber(1,464))+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0)))))))))))))))))/100):\"LaboratoryEXPmulti_DispB\"==e?1>Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\"))?Math.max(.1,Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25)):Math.max(.1,Math.floor(Math.max(Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\")),1))):1"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 55
            },
            "index": 55,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    55
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 154907595425457.78
        }),
        new VaultShopRowBase(56, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Foraging_Forever"),
            "baseCost": 70000000,
            "costScaling": 1.15,
            "maxLevel": 250,
            "value": 1,
            "unlockRequirement": 2850,
            "description": new GameText("+{%_Foraging_Speed_for_all_Mobs,_so_you_can_gather"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("spices_so_much_faster!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "_=e++,\"none\"!=a.engine.getGameAttribute(\"Pets\")[_+(27+4*q._customBlock_Breeding(\"TerritoryID\",\"0\",i,42))|0]&&(r=a.engine.getGameAttribute(\"DNSM\"),_=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.PetszzDN2)+q._customBlock_PetStuff(\"Trekking\",\"0\",_,q._customBlock_Breeding(\"TerritoryID\",\"0\",i,42))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",56,0)/100),r.h.PetszzDN2=_)"
            ],
            "trade": {
                "index": 9,
                "item": "Critter9A",
                "costGrowth": 1.05,
                "vaultUpgrade": 56,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 56
            },
            "index": 56,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    56
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(57, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Teh_TOM"),
            "baseCost": 112000000,
            "costScaling": 1.25,
            "maxLevel": 500,
            "value": 2,
            "unlockRequirement": 3000,
            "description": new GameText("+{_Tome_Score._Maybe_this_will_get_you_into_the"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Top_1%_Score_of_all_IdleOn_players?"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.TomeQTY[80]=this._DummyNumber,a.engine.getGameAttribute(\"DNSM\").h.TomeQTY[81]=Math.min(1500,m._customBlock_Summoning(\"VaultUpgBonus\",57,0)),a.engine.getGameAttribute(\"DNSM\").h.TomeQTY[82]=c.asNumber(a.engine.getGameAttribute(\"Holes\")[11][65])+(c.asNumber(a.engine.getGameAttribute(\"Holes\")[11][66])+(c.asNumber(a.engine.getGameAttribute(\"Holes\")[11][67])+(c.asNumber(a.engine.getGameAttribute(\"Holes\")[11][68])+(c.asNumber(a.engine.getGameAttribute(\"Holes\")[11][69])+c.asNumber(a.engine.getGameAttribute(\"Holes\")[11][70]))))),s=this._DummyNumber=0,r=a.engine.getGameAttribute(\"Holes\")[9].length"
            ],
            "trade": {
                "index": 10,
                "item": "Timecandy5",
                "costGrowth": 1.01,
                "vaultUpgrade": 57,
                "vaultRaiseBoosted": false
            },
            "mostListed": {
                "upgrade": 57
            },
            "index": 57,
            "raisedMax": undefined,
            "traded": true,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    57
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(58, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Pet_Punchies"),
            "baseCost": 175000000,
            "costScaling": 1.13,
            "maxLevel": 250,
            "value": 2,
            "unlockRequirement": 3100,
            "description": new GameText("+{%_Mob_Damage_for_all_Mobs,_so_you_can_win_Mob"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("battles_easier_and_collect_new_spices!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(1+q._customBlock_Breeding(\"PetUpgBONUS\",\"0\",6,0)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",26,0)/100)*(1+10*q._customBlock_Breeding(\"SpecialzOverLVL\",\"0\",0,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",10,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.PetDmg)+(5*q._customBlock_AchieveStatus(222)+p._customBlock_MealBonus(\"PetDmg\")+c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[22].behaviors.getBehavior(\"ActorEvents_548\"),ib)._GenINFO[118]))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[59])+(q._customBlock_ArcadeBonus(30)+m._customBlock_Summoning(\"VaultUpgBonus\",58,0))))/100)"
            ],
            "trade": {
                "index": 11,
                "item": "Refinery7",
                "costGrowth": 1.1,
                "vaultUpgrade": 58,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 58
            },
            "index": 58,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    58
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(59, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Breeding_Knowledge"),
            "baseCost": 300000000,
            "costScaling": 1.1,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 3200,
            "description": new GameText("+{%_Breeding_EXP_Gain."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Also,_rare_eggs_now_have_a_HUGE_exp_multi!"),
            "mastery": 61,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "\"BreedingEXPmulti\"==e?Math.max(.1,w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(q._customBlock_getbonus2(1,372,-1)+q._customBlock_MainframeBonus(105)+(p._customBlock_MealBonus(\"BrExp\")+(2*c.asNumber(a.engine.getGameAttribute(\"Breeding\")[2][0])+(Math.min(5*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w4a2\"),50)+(k._customBlock_StampBonusOfTypeX(\"BreedExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.BreedXP)+(w._customBlock_ArbitraryCode(\"StatueBonusGiven21\")+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,10\",0)+(m._customBlock_Summoning(\"VotingBonusz\",16,0)+m._customBlock_Summoning(\"VaultUpgBonus\",59,0))))))))))/100)):1"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 59
            },
            "index": 59,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    59
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1161803844244994.5
        }),
        new VaultShopRowBase(60, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cooking_Knowledge"),
            "baseCost": 600000000,
            "costScaling": 1.14,
            "maxLevel": 500,
            "value": 2,
            "unlockRequirement": 3300,
            "description": new GameText("+{%_Cooking_EXP_Gain._This_bonus_is_weird,_it"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("actually_goes_up_faster_the_more_you_level_it!"),
            "mastery": 61,
            "extraLevels": [
                [
                    1,
                    25
                ],
                [
                    1,
                    50
                ],
                [
                    2,
                    100
                ],
                [
                    3,
                    200
                ],
                [
                    5,
                    300
                ],
                [
                    7,
                    400
                ],
                [
                    10,
                    450
                ]
            ],
            "everyLevels": [
                25,
                5
            ],
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "(t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.SkillStatsDN),t.h.SkillStatsDN=i,t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.SkillStatsDN)+4,t.h.SkillStatsDN=i,t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.SkillStatsDN)+w._customBlock_TotalStats(\"Cooking_Power\"),t.h.SkillStatsDN=i,t=a.engine.getGameAttribute(\"DummyNumbersStatManager\"),i=c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.SkillStatsDN),t.h.SkillStatsDN=i,\"CookingEfficiency\"==e?(t=a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP,i=w._customBlock_SkillStats(\"AllEfficiencies\")*(1+(k._customBlock_TalentCalc(146)+(k._customBlock_GetTalentNumber(1,85)+v._customBlock_EtcBonuses(\"67\")))/100)*(250+(Math.pow(w._customBlock_TotalStats(\"STR\"),.6)*(1+k._customBlock_GetTalentNumber(1,142)/100)+(k._customBlock_StampBonusOfTypeX(\"CookingEff\")+(v._customBlock_EtcBonuses(\"62\")+10*m._customBlock_RiftStuff(\"RiftSkillBonus,9\",1)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"19a\"])))+w._customBlock_SkillStats(\"AllBaseSkillEff\"))),t.h[e]=i,a.engine.getGameAttribute(\"DNSM\").h.TotStatSkMAP.h[e]):\"CookingEXPmulti\"==e?Math.max(.1,w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Summoning(\"VaultUpgBonus\",60,0)/100)*(Math.min(Math.pow(w._customBlock_SkillStats(\"CookingEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Cooking.h.Defence)),.25+w._customBlock_ArbitraryCode(\"CookingProwess\")),1)+(w._customBlock_SkillStats(\"AllSkillxpz\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CalcTalentMAP.h[42][9])+(p._customBlock_MealBonus(\"CookExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"19b\"])+(v._customBlock_CardBonusREAL(85)+(k._customBlock_TalentCalc(146)+(k._customBlock_GetTalentNumber(1,104)+(w._customBlock_ArbitraryCode(\"StatueBonusGiven20\")+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,9\",0)+m._customBlock_Summoning(\"VotingBonusz\",13,0))))))))))/100)):\"CookingBaseLadlePerDay\"==e?15*Math.floor(Math.max(Math.pow(w._customBlock_SkillStats(\"CookingEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Cooking.h.Defence)),.25+w._customBlock_ArbitraryCode(\"CookingProwess\")),1)):1)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 60
            },
            "index": 60,
            "raisedMax": 535,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    60
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.1915686297024314e+40
        }),
        new VaultShopRowBase(61, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Vault_Mastery_II"),
            "baseCost": 1500000000,
            "costScaling": 2,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 3400,
            "description": new GameText("}x_higher_bonuses_from_all_the_Vault_Upgrades"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("above_with_the_Green_Highlight!!!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1,
            "hints": undefined,
            "reads": [
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")?32==t||1==t||6==t||7==t||8==t||9==t||13==t||999==t||999==t||33==t||36==t||40==t||42==t||43==t||44==t||49==t||51==t||52==t||53==t||57==t||61==t||89==t||64==t||70==t||73==t||74==t||76==t||79==t||85==t||86==t||88==t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5]):0==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-50)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-100))))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):60==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[60][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-50)+(2*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-100)+(3*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-200)+(5*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-300)+(7*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-400)+10*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-450))))))))*(1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])/25)/5)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):32>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):61>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):89>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",89,0)/100):0:0",
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")?32==t||1==t||6==t||7==t||8==t||9==t||13==t||999==t||999==t||33==t||36==t||40==t||42==t||43==t||44==t||49==t||51==t||52==t||53==t||57==t||61==t||89==t||64==t||70==t||73==t||74==t||76==t||79==t||85==t||86==t||88==t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5]):0==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-50)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-100))))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):60==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[60][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-50)+(2*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-100)+(3*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-200)+(5*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-300)+(7*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-400)+10*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-450))))))))*(1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])/25)/5)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):32>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):61>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):89>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",89,0)/100):0:0"
            ],
            "trade": {
                "index": 12,
                "item": "Refinery8",
                "costGrowth": 1.3,
                "vaultUpgrade": 61,
                "vaultRaiseBoosted": false
            },
            "mostListed": undefined,
            "index": 61,
            "raisedMax": undefined,
            "traded": true,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    61
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(62, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Speedy_Sailing"),
            "baseCost": 10000000000,
            "costScaling": 1.33,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 3800,
            "description": new GameText("+{%_Faster_Sailing_speed_for_all_boats!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Faster_trips_mean_more_CHESTS!"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.1,
            "hints": undefined,
            "reads": [
                "r=a.engine.getGameAttribute(\"DNSM\"),_=(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,6)+(4*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5c1\")+(6*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"Boss5A\")+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y1))))/125)*m._customBlock_Sailing(\"DaveyJonesBonus\",i,0)*(1+m._customBlock_Divinity(\"BlesssBonus\",4,0)/100)*(1+m._customBlock_Divinity(\"BlesssBonus\",6,0)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",24,0)/100)*(1+(m._customBlock_Divinity(\"BlesssBonus\",9,0)+(m._customBlock_Sailing(\"ArtifactBonus\",10,0)+(k._customBlock_StampBonusOfTypeX(\"SailSpd\")+(w._customBlock_ArbitraryCode(\"StatueBonusGiven24\")+(p._customBlock_MealBonus(\"Sailing\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.SailSpd)+(17*m._customBlock_RiftStuff(\"RiftSkillBonus,12\",1)+(m._customBlock_GamingStatType(\"MSA_Bonus\",2,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[63])+m._customBlock_Summoning(\"VaultUpgBonus\",62,0))))))))))/125),r.h.SailzDN3=_,6==s?(10+(5+Math.pow(Math.floor((c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5])+1)/7),2))*(c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5])+1))*(1+m._customBlock_CaptBonusCalc(0,c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][0]))/100)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SailzDN3):4==s?(10+(5+Math.pow(Math.floor(c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5])/7),2))*c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5]))*(1+m._customBlock_CaptBonusCalc(0,c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][0]))/100)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SailzDN3):0<=c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][1])&&0==a.engine.getGameAttribute(\"Boats\")[0|i][2]?Math.min((10+(5+Math.pow(Math.floor(c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5])/7),2))*c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5]))*(1+m._customBlock_CaptBonusCalc(0,c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][0]))/100)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SailzDN3),60*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.IslandInfo[0|c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][1])][1])/m._customBlock_Sailing(\"Minimumtraveltime\",0,0)):(10+(5+Math.pow(Math.floor(c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5])/7),2))*c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][5]))*(1+m._customBlock_CaptBonusCalc(0,c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][0]))/100)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SailzDN3)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 62
            },
            "index": 62,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    62
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.749243551270027e+27
        }),
        new VaultShopRowBase(63, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Artifact_Find_Chance"),
            "baseCost": 25000000000,
            "costScaling": 1.2,
            "maxLevel": 250,
            "value": 1,
            "unlockRequirement": 3900,
            "description": new GameText("+{%_higher_chance_of_finding_Artifacts,_which"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("is_the_entire_point_of_Sailing!"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.2100000000000002,
            "hints": undefined,
            "reads": [
                "Math.max(1,(1+(m._customBlock_Sailing(\"ArtifactBonus\",3,0)+(m._customBlock_CaptBonusCalc(3,c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][0]))+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",21,-1)+(20*m._customBlock_RandomEvent(\"FractalIslandBonus\",3,999)+(p._customBlock_GetBribeBonus(\"34\")+(25*Math.min(30,c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[60]))+(q._customBlock_ArcadeBonus(32)+q._customBlock_ArcadeBonus(66)+(m._customBlock_Holes(\"B_UPG\",55,0)+(m._customBlock_FarmingStuffs(\"StickerBonus\",2,99)+(m._customBlock_ResearchStuff(\"Grid_Bonus\",109,0)+m._customBlock_Summoning(\"VaultUpgBonus\",63,0)))))))))))/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[61])/100)*(1+m._customBlock_FarmingStuffs(\"StickerBonus\",2,100)/100)*p._customBlock_MenagerieStuff(\"NightmarinerBon\",0,0)*Math.max(1,Math.min(2,1+2*m._customBlock_Companions(154))+m._customBlock_CompLV2(154))*Math.max(1,m._customBlock_RandomEvent(\"KillroyBonuses\",0,0))*(1+m._customBlock_Minehead(\"Button_Bonuses\",3,0)/100)*(1+m._customBlock_ResearchStuff(\"Grid_Bonus\",106,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6turtle\"])/100)*Math.max(1,Math.pow(1.5,m._customBlock_Stuff2(\"PurpleChestSlugsOwned\",0,0)))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",7,0)/100)*(1+m._customBlock_Summoning(\"WinBonus\",3,0)/100)*(1+p._customBlock_JellyOperation(\"RoG_BonusQTY\",19,0)/100)*m._customBlock_Sailing(\"DaveyJonesBonus\",i,0)*(1+q._customBlock_MainframeBonus(14)/100)*(1+m._customBlock_Thingies(\"LoreEpiBon\",3,0)/100)*(1+m._customBlock_Ninja(\"PristineBon\",2,0)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",20,0)/100)*(1+m._customBlock_Companions(43))*Math.max(1,m._customBlock_Companions(56)/5)*(1+m._customBlock_Holes(\"MonumentROGbonuses\",1,2)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",45,0)/100)*(1+p._customBlock_OreMunch(\"UpgBonus\",0,2)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",5,0)/100)*Math.max(1,Math.pow(1.02,a.engine.getGameAttribute(\"Spelunk\")[6].length)*m._customBlock_GamingStatType(\"SuperBitType\",26,0)))"
            ],
            "trade": {
                "index": 13,
                "item": "Soul8",
                "costGrowth": 1.35,
                "vaultUpgrade": 63,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 63
            },
            "index": 63,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    63
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(64, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Skulltrick"),
            "baseCost": 45000000000,
            "costScaling": 1.33,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 4050,
            "description": new GameText("All_monster_kills_count_for_+{%_more_for"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("opening_Portals_to_the_next_map!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.3310000000000004,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DNSM\").h.KpKDumm=0,100<=a.engine.getGameAttribute(\"CurrentMap\")&&150>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"68\"),r.h.KpKDumm=_):150<=a.engine.getGameAttribute(\"CurrentMap\")&&200>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"69\"),r.h.KpKDumm=_):50<=a.engine.getGameAttribute(\"CurrentMap\")&&100>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"70\"),r.h.KpKDumm=_):200<=a.engine.getGameAttribute(\"CurrentMap\")&&250>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"73\"),r.h.KpKDumm=_):250<=a.engine.getGameAttribute(\"CurrentMap\")&&300>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"90\"),r.h.KpKDumm=_):300<=a.engine.getGameAttribute(\"CurrentMap\")&&350>a.engine.getGameAttribute(\"CurrentMap\")&&(r=a.engine.getGameAttribute(\"DNSM\"),_=m._customBlock_Spelunk(\"BigFishBonuses\",3,0)+v._customBlock_EtcBonuses(\"105\"),r.h.KpKDumm=_),300<=a.engine.getGameAttribute(\"CurrentMap\")?a.engine.getGameAttribute(\"DNSM\").h.KpKDumm2=0:(r=a.engine.getGameAttribute(\"DNSM\"),_=k._customBlock_GetTalentNumber(1,141)*(w._customBlock_TotalStats(\"STR\")/1e3)+(k._customBlock_GetTalentNumber(1,366)*(w._customBlock_TotalStats(\"AGI\")/1e3)+k._customBlock_GetTalentNumber(1,531)*(w._customBlock_TotalStats(\"WIS\")/1e3)),r.h.KpKDumm2=_),1==w._customBlock_RunCodeOfTypeXforThingY(\"OverkillStuffs\",\"3\")?Math.max(1,q._customBlock_MainframeBonus(4))*(1+m._customBlock_Companions(14))*(1+m._customBlock_RoyalG(\"StatueBon\",2,0)/100)*(1+.2*m._customBlock_Companions(168))*(1+m._customBlock_Companions(29))*(1+m._customBlock_Companions(154))*(1+v._customBlock_EtcBonuses(\"96\")/100)*(1+v._customBlock_EtcBonuses(\"103\")/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[28])+m._customBlock_Summoning(\"VotingBonusz\",5,0))/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),7))*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm2)+k._customBlock_GetTalentNumber(1,109)+(q._customBlock_WorkbenchStuff(\"MultiKillTOTAL\",0,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.kpkACTIVE)+(q._customBlock_prayersReal(13,0)+(m._customBlock_Ninja(\"PristineBon\",6,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",56,0)+(m._customBlock_Thingies(\"LegendPTS_bonus\",16,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",5,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",64,0)+m._customBlock_Thingies(\"FriendBonusStatz\",6,0))))))))))/100):Math.max(1,q._customBlock_MainframeBonus(4))*(1+m._customBlock_Companions(14))*(1+m._customBlock_RoyalG(\"StatueBon\",2,0)/100)*(1+.2*m._customBlock_Companions(168))*(1+m._customBlock_Companions(29))*(1+m._customBlock_Companions(154))*(1+v._customBlock_EtcBonuses(\"96\")/100)*(1+v._customBlock_EtcBonuses(\"103\")/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[28])+m._customBlock_Summoning(\"VotingBonusz\",5,0))/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),7))*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm2)+k._customBlock_GetTalentNumber(1,109)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.kpkACTIVE)+(q._customBlock_prayersReal(13,0)+(m._customBlock_Ninja(\"PristineBon\",6,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",56,0)+(m._customBlock_Thingies(\"LegendPTS_bonus\",16,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",5,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",64,0)+m._customBlock_Thingies(\"FriendBonusStatz\",6,0)))))))))/100)",
                "a.engine.getGameAttribute(\"DNSM\").h.KpKDumm=0,100<=a.engine.getGameAttribute(\"CurrentMap\")&&150>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"68\"),r.h.KpKDumm=_):150<=a.engine.getGameAttribute(\"CurrentMap\")&&200>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"69\"),r.h.KpKDumm=_):50<=a.engine.getGameAttribute(\"CurrentMap\")&&100>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"70\"),r.h.KpKDumm=_):200<=a.engine.getGameAttribute(\"CurrentMap\")&&250>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"73\"),r.h.KpKDumm=_):250<=a.engine.getGameAttribute(\"CurrentMap\")&&300>a.engine.getGameAttribute(\"CurrentMap\")?(r=a.engine.getGameAttribute(\"DNSM\"),_=v._customBlock_EtcBonuses(\"90\"),r.h.KpKDumm=_):300<=a.engine.getGameAttribute(\"CurrentMap\")&&350>a.engine.getGameAttribute(\"CurrentMap\")&&(r=a.engine.getGameAttribute(\"DNSM\"),_=m._customBlock_Spelunk(\"BigFishBonuses\",3,0)+v._customBlock_EtcBonuses(\"105\"),r.h.KpKDumm=_),300<=a.engine.getGameAttribute(\"CurrentMap\")?a.engine.getGameAttribute(\"DNSM\").h.KpKDumm2=0:(r=a.engine.getGameAttribute(\"DNSM\"),_=k._customBlock_GetTalentNumber(1,141)*(w._customBlock_TotalStats(\"STR\")/1e3)+(k._customBlock_GetTalentNumber(1,366)*(w._customBlock_TotalStats(\"AGI\")/1e3)+k._customBlock_GetTalentNumber(1,531)*(w._customBlock_TotalStats(\"WIS\")/1e3)),r.h.KpKDumm2=_),1==w._customBlock_RunCodeOfTypeXforThingY(\"OverkillStuffs\",\"3\")?Math.max(1,q._customBlock_MainframeBonus(4))*(1+m._customBlock_Companions(14))*(1+m._customBlock_RoyalG(\"StatueBon\",2,0)/100)*(1+.2*m._customBlock_Companions(168))*(1+m._customBlock_Companions(29))*(1+m._customBlock_Companions(154))*(1+v._customBlock_EtcBonuses(\"96\")/100)*(1+v._customBlock_EtcBonuses(\"103\")/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[28])+m._customBlock_Summoning(\"VotingBonusz\",5,0))/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),7))*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm2)+k._customBlock_GetTalentNumber(1,109)+(q._customBlock_WorkbenchStuff(\"MultiKillTOTAL\",0,0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.kpkACTIVE)+(q._customBlock_prayersReal(13,0)+(m._customBlock_Ninja(\"PristineBon\",6,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",56,0)+(m._customBlock_Thingies(\"LegendPTS_bonus\",16,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",5,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",64,0)+m._customBlock_Thingies(\"FriendBonusStatz\",6,0))))))))))/100):Math.max(1,q._customBlock_MainframeBonus(4))*(1+m._customBlock_Companions(14))*(1+m._customBlock_RoyalG(\"StatueBon\",2,0)/100)*(1+.2*m._customBlock_Companions(168))*(1+m._customBlock_Companions(29))*(1+m._customBlock_Companions(154))*(1+v._customBlock_EtcBonuses(\"96\")/100)*(1+v._customBlock_EtcBonuses(\"103\")/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[28])+m._customBlock_Summoning(\"VotingBonusz\",5,0))/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),7))*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.KpKDumm2)+k._customBlock_GetTalentNumber(1,109)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.kpkACTIVE)+(q._customBlock_prayersReal(13,0)+(m._customBlock_Ninja(\"PristineBon\",6,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",56,0)+(m._customBlock_Thingies(\"LegendPTS_bonus\",16,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",5,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",64,0)+m._customBlock_Thingies(\"FriendBonusStatz\",6,0)))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 64,
            "raisedMax": 110,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    64
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 7.630572741164247e+24
        }),
        new VaultShopRowBase(65, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Go_Go_Bubba_the_Seal"),
            "baseCost": 90000000000,
            "costScaling": 1.23,
            "maxLevel": 500,
            "value": 10,
            "unlockRequirement": 4100,
            "description": new GameText("}x_Meat_Slices_for_Bubba_the_Seal!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.4641000000000004,
            "hints": undefined,
            "reads": [
                "(m._customBlock_Bubbastuff(\"TotUpgBonus\",0,0)+(m._customBlock_Bubbastuff(\"TotUpgBonus\",7,0)+m._customBlock_Bubbastuff(\"TotUpgBonus\",23,0)))*(1+(m._customBlock_Bubbastuff(\"TotUpgBonus\",2,0)+(m._customBlock_Bubbastuff(\"TotUpgBonus\",11,0)+(m._customBlock_Bubbastuff(\"TotUpgBonus\",19,0)+m._customBlock_Bubbastuff(\"TotUpgBonus\",24,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[267])))))/100)*m._customBlock_Bubbastuff(\"HappinessBonus\",0,0)*(1+2*m._customBlock_Summoning(\"EventShopOwned\",58,0))*m._customBlock_Bubbastuff(\"Dice_Multi\",0,0)*m._customBlock_Bubbastuff(\"SmokeMeat_Multi\",0,0)*(1+m._customBlock_Bubbastuff(\"CharismaBonus\",0,0)/100)*(1+2*q._customBlock_Breeding(\"PetArenaCrucBonus\",\"0\",10,0))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",39,0)/100)*(1+p._customBlock_JellyOperation(\"RoG_BonusQTY\",58,0)/100)*(1+p._customBlock_OreMunch(\"UpgBonus\",4,2)/100)*(1+m._customBlock_Bubbastuff(\"MegafleshOwned\",0,0)*m._customBlock_Bubbastuff(\"TotalQTYofLVs\",0,0)/100)*(1+m._customBlock_Bubbastuff(\"GiftPassiveBonus\",0,999)/100)*m._customBlock_Bubbastuff(\"SpareCoins_Multi\",0,0)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",65,0)/100)*(1+m._customBlock_Holes2(\"Fountain_BonTOT\",2,18)/100)"
            ],
            "trade": {
                "index": 14,
                "item": "Quest110",
                "costGrowth": 1.35,
                "vaultUpgrade": 65,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 65
            },
            "index": 65,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    65
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(66, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Ocean_Knowledge"),
            "baseCost": 150000000000,
            "costScaling": 1.33,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 4300,
            "description": new GameText("+{%_Sailing_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.6105100000000006,
            "hints": undefined,
            "reads": [
                "\"SailingExpMulti\"==e?w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(q._customBlock_getbonus2(1,326,-1)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.SailXP)+(10*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][4][4])+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,12\",0)+(q._customBlock_GuildBonuses(14)+m._customBlock_Summoning(\"VaultUpgBonus\",66,0))))))/100):\"SlabboBonus_AllMulti\"==e?(1+m._customBlock_Summoning2(\"MeritocBonusz\",23,0)/100)*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",28,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",74,0)/100):\"SlabboBonus\"==e?4==i?1==m._customBlock_Ninja(\"EmporiumBonus\",17,0)?5*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1e3)/10):0:5==i?1==m._customBlock_Ninja(\"EmporiumBonus\",18,0)?3*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1e3)/10):0:6==i?1==m._customBlock_GamingStatType(\"SuperBitType\",25,0)?3*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1300)/5):0:7==i&&1==m._customBlock_GamingStatType(\"SuperBitType\",34,0)?.1*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1300)/5):0:1"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 66
            },
            "index": 66,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    66
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 3.8416011781625586e+28
        }),
        new VaultShopRowBase(67, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sailing_Loot"),
            "baseCost": 300000000000,
            "costScaling": 1.25,
            "maxLevel": 200,
            "value": 2,
            "unlockRequirement": 4400,
            "description": new GameText("Find_+{%_more_treasure_when_opening_Chests!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("This_loot_is_spent_upgrading_Sailing_Boats."),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.7715610000000008,
            "hints": undefined,
            "reads": [
                "(1+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",21,0)+(m._customBlock_Sailing(\"ArtifactBonus\",5,0)+(25*Math.min(30,c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[60]))+(q._customBlock_ArcadeBonus(33)+m._customBlock_Summoning(\"VaultUpgBonus\",67,0)))))/100)*(1+q._customBlock_getbonus2(1,325,-1)/100)*(1+m._customBlock_Holes(\"LampBonuses\",1,0)/100)*Math.max(1,m._customBlock_Companions(56))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",57,0)/100)*(1+m._customBlock_Holes2(\"Fountain_BonTOT\",0,17)/100)*(1+p._customBlock_MenagerieStuff(\"BoostQTY\",9,0)/100)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 67
            },
            "index": 67,
            "raisedMax": 235,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    67
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.2629623795723041e+35
        }),
        new VaultShopRowBase(68, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Mega_Bits"),
            "baseCost": 550000000000,
            "costScaling": 1.22,
            "maxLevel": 300,
            "value": 5,
            "unlockRequirement": 4500,
            "description": new GameText("Gain_}x_more_Bits!_This_is_the_currency_you"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("use_for_all_upgrades_within_Gaming."),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 1.9487171000000012,
            "hints": undefined,
            "reads": [
                "(1+99*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[411]))*(1+m._customBlock_ResearchStuff(\"Grid_Bonus\",87,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",29,0)/100)*(1+m._customBlock_Sailing(\"ArtifactBonus\",20,0)/100)*Math.max(1,1+m._customBlock_Companions(53))*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"7bits\"])/100)*(1+m._customBlock_Sailing(\"ArtifactBonus\",23,0)/100)*(1+m._customBlock_Holes(\"MonumentROGbonuses\",0,4)/100)*(1+15*m._customBlock_RiftStuff(\"RiftSkillBonus,14\",1)/100)*(1+m._customBlock_GamingStatType(\"MSA_Bonus\",3,0)/100)*(1+p._customBlock_OreMunch(\"UpgBonus\",0,4)/100)*Math.max(1,m._customBlock_GamingStatType(\"SnailStuff\",2,0))*(1+20*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w7b2\")/100)*Math.max(1,m._customBlock_GamingStatType(\"AcornShopBonus\",0,0))*Math.max(1,c.asNumber(a.engine.getGameAttribute(\"Gaming\")[8]))*(1+c.asNumber(a.engine.getGameAttribute(\"GamingSprout\")[28][2])*m._customBlock_GamingStatType(\"ImportItemBonus\",3,0)/100)*Math.max(1,c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[23].behaviors.getBehavior(\"ActorEvents_577\"),Fa)._GenINFO[73])*m._customBlock_GamingStatType(\"LogGameMulti\",0,0)*m._customBlock_GamingStatType(\"RatBitMulti\",0,0))*(1+(p._customBlock_MealBonus(\"GamingBits\")+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.GameBits))/100)*(1+q._customBlock_getbonus2(1,177,-1)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[15])/100)*Math.max(1,Math.min(25,m._customBlock_GamingStatType(\"GamingPOINGmulti\",0,0)))*(1+(q._customBlock_AchieveStatus(296)+q._customBlock_AchieveStatus(307))/20)*(1+m._customBlock_Summoning(\"WinBonus\",16,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",1,1)/100)*(1+m._customBlock_Thingies(\"EmperorBon\",7,0)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",7,0)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",18,0)/100)*(1+m._customBlock_Summoning2(\"MeritocBonusz\",1,0)/100)*(1+m._customBlock_FarmingStuffs(\"StickerBonus\",3,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",68,0)/100)"
            ],
            "trade": {
                "index": 15,
                "item": "w7B11b",
                "costGrowth": 1.25,
                "vaultUpgrade": 68,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 68
            },
            "index": 68,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    68
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(69, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Gamer_Knowledge"),
            "baseCost": 850000000000,
            "costScaling": 1.33,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 4650,
            "description": new GameText("+{%_Gaming_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 2.1435888100000016,
            "hints": undefined,
            "reads": [
                "k._customBlock_StampBonusOfTypeX(\"GamingExp\")+(p._customBlock_MealBonus(\"GamingExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.GameXP)+(q._customBlock_getbonus2(1,176,-1)+(k._customBlock_GetTalentNumber(1,104)+(10*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][4][4])+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,14\",0)+(q._customBlock_GuildBonuses(14)+m._customBlock_Summoning(\"VaultUpgBonus\",69,0))))))))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 69
            },
            "index": 69,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    69
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.897463659859389e+29
        }),
        new VaultShopRowBase(70, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Collection_Cashout"),
            "baseCost": 1200000000000,
            "costScaling": 4,
            "maxLevel": 20,
            "value": 1,
            "unlockRequirement": 4750,
            "description": new GameText("Monsters_drop_+{%_more_coins_for_every_card"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("You've_found._Total_Bonus:+$%_Coins"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 2.357947691000002,
            "hints": undefined,
            "reads": [
                "(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashSTR)*Math.floor(w._customBlock_TotalStats(\"STR\")/250)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashAGI)*Math.floor(w._customBlock_TotalStats(\"AGI\")/250)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.CashWIS)*Math.floor(w._customBlock_TotalStats(\"WIS\")/250)))/100)*(1+Math.min(4,m._customBlock_Companions(24)))*m._customBlock_Stuff2(\"CoinDropMulti\",0,0)*(1+Math.min(4,m._customBlock_Companions(45)))*(1+Math.min(4,m._customBlock_Companions(159)))*(1+.5*m._customBlock_Summoning(\"EventShopOwned\",9,0))*(1+.6*m._customBlock_Summoning(\"EventShopOwned\",20,0))*(1+v._customBlock_EtcBonuses(\"77\")/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",18,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",37,0)/100)*(1+(m._customBlock_ResearchStuff(\"Grid_Bonus\",149,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",169,0))/100)*(1+v._customBlock_EtcBonuses(\"100\")/100)*(1+m._customBlock_GetSetBonus(\"GOLD_SET\",\"Bonus\",0,0)/100)*(1+m._customBlock_Holes(\"GambitBonuses\",7,0)/100)*(1+250*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_y)/100)*(1+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[362]))/100)*(1+(p._customBlock_MealBonus(\"Cash\")+m._customBlock_Sailing(\"ArtifactBonus\",1,0)+(m._customBlock_Summoning(\"RooBonuses\",6,0)+m._customBlock_Summoning(\"VotingBonusz\",34,0)))/100)*(1+(.5*q._customBlock_Breeding(\"PetArenaBonus\",\"0\",5,0)+m._customBlock_Thingies(\"FriendBonusStatz\",5,0)/100+(q._customBlock_Breeding(\"PetArenaBonus\",\"0\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven19\")/100)))*(1+(q._customBlock_MainframeBonus(9)+(m._customBlock_Summoning(\"VaultUpgBonus\",34,0)*m._customBlock_Summoning(\"VaultKillzTotal\",8,0)+m._customBlock_Summoning(\"VaultUpgBonus\",37,0)*m._customBlock_Summoning(\"VaultKillzTotal\",9,0)))/100)*(1+m._customBlock_Ninja(\"PristineBon\",16,0)/100)*(1+q._customBlock_prayersReal(8,0)/100)*(1+(m._customBlock_Divinity(\"Bonus_Minor\",-1,3)+m._customBlock_FarmingStuffs(\"CropSCbonus\",4,0))/100)*(1+(k._customBlock_GetTalentNumber(1,657)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.MonsterCash)+(v._customBlock_EtcBonuses(\"3\")+(v._customBlock_CardBonusREAL(11)+7*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5b1\")+(k._customBlock_GetTalentNumber(1,22)+(q._customBlock_FlurboShop(4)+(q._customBlock_ArcadeBonus(10)+q._customBlock_ArcadeBonus(11))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"13c\"])+(q._customBlock_GuildBonuses(8)*(1+Math.floor(a.engine.getGameAttribute(\"CurrentMap\")/50))+(k._customBlock_TalentCalc(643)+(k._customBlock_TalentCalc(644)+(p._customBlock_GoldFoodBonuses(\"MonsterCash\")+m._customBlock_Summoning(\"VaultUpgBonus\",17,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[340]))+(5*q._customBlock_AchieveStatus(235)+(10*q._customBlock_AchieveStatus(350)+(20*q._customBlock_AchieveStatus(376)+(m._customBlock_Summoning(\"VaultUpgBonus\",2,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",14,0)*m._customBlock_Summoning(\"VaultKillzTotal\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",31,0)*m._customBlock_Summoning(\"VaultKillzTotal\",7,0)+(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[420])+m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0))))))))))))))))))/100)",
                "D.contains(this._DL1,\"\"+Math.round(s+c.asNumber(this._GenINFO[160])))&&(1e8>m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)?this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0))+\"______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*m._customBlock_Summoning(\"VaultKillzTotal\",4+this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0))):this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)/1e6)+\"million______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*m._customBlock_Summoning(\"VaultKillzTotal\",4+this._DL1.indexOf(\"\"+Math.round(s+c.asNumber(this._GenINFO[160]))),0)))),c.asNumber(this._GenINFO[160]),15==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+Math.round(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),34==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+Math.round(m._customBlock_Summoning(\"VaultKillzTotal\",8,0)*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),35==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[345]))))),37==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",9,0)*m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)))),41==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",Math.round(s+c.asNumber(this._GenINFO[160])),0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[346]))))),48==Math.round(s+c.asNumber(this._GenINFO[160]))&&(1e8>m._customBlock_Summoning(\"VaultKillzTotal\",10,0)?this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",10,0))+\"______Total_Bonus:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0))):this._DT2=y.replace(this._DT2,\"$\",\"Current_Kills:\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultKillzTotal\",10,0)/1e6)+\"million___Total:+\"+Math.round(m._customBlock_Summoning(\"VaultUpgBonus\",48,0)*m._customBlock_Summoning(\"VaultKillzTotal\",11,0)))),70==Math.round(s+c.asNumber(this._GenINFO[160]))&&(this._DT2=y.replace(this._DT2,\"$\",\"\"+p._customBlock_CommaNotation(m._customBlock_Summoning(\"VaultUpgBonus\",70,0)*m._customBlock_Stuff2(\"CardsCollected\",0,0)))),e.drawString(this._DT2,223,Math.round(102+66*s))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 70,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    70
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.0874114399027622e+30
        }),
        new VaultShopRowBase(71, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Divinity_Points"),
            "baseCost": 4600000000000,
            "costScaling": 1.33,
            "maxLevel": 100,
            "value": 2,
            "unlockRequirement": 4800,
            "description": new GameText("Gain_+{%_more_Points_in_Divinity,_used_to_"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("unlock_new_Divine_gods_to_link_to!"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 2.5937424601000023,
            "hints": undefined,
            "reads": [
                "(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0,0==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=1:1==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=2:2==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=4:3==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0:4==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=2:5==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0:6==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=8:7==a.engine.getGameAttribute(\"Divinity\")[0|i]&&(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=15),999==s?c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr)*(1+c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[130])/4)*(1+.25*m._customBlock_CompLV2(0))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",46,0)/100)*(1+m._customBlock_Thingies(\"CoralKidUpgBonus\",6,0)/100)*m._customBlock_Divinity(\"DivMultiTOTAL\",0,0)*(1+q._customBlock_getbonus2(1,505,-1)/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",0,6))*(1+m._customBlock_Summoning(\"VotingBonusz\",23,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",1,2)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][0])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][1])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][2])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][3])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])+c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][5]))))))*m._customBlock_Thingies(\"CoralKidUpgBonus\",4,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"22c\"])+(10*q._customBlock_AchieveStatus(298)+10*q._customBlock_AchieveStatus(304)+(15*m._customBlock_RiftStuff(\"RiftSkillBonus,13\",1)+(p._customBlock_GetBribeBonus(\"38\")+m._customBlock_Summoning(\"VaultUpgBonus\",71,0)))))/100):c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr)*(1+c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[130])/4)*(1+.25*m._customBlock_CompLV2(0))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",46,0)/100)*(1+m._customBlock_Thingies(\"CoralKidUpgBonus\",6,0)/100)*(1+q._customBlock_getbonus2(1,505,-1)/100)*m._customBlock_Divinity(\"DivPerHr\",i,0)*m._customBlock_Divinity(\"DivMultiTOTAL\",0,0)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",0,6))*(1+m._customBlock_Summoning(\"VotingBonusz\",23,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",1,2)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][0])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][1])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][2])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][3])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])+c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][5]))))))*m._customBlock_Thingies(\"CoralKidUpgBonus\",4,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"22c\"])+(10*q._customBlock_AchieveStatus(298)+10*q._customBlock_AchieveStatus(304)+(15*m._customBlock_RiftStuff(\"RiftSkillBonus,13\",1)+(p._customBlock_GetBribeBonus(\"38\")+m._customBlock_Summoning(\"VaultUpgBonus\",71,0)))))/100))",
                "(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0,0==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=1:1==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=2:2==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=4:3==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0:4==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=2:5==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0:6==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=8:7==a.engine.getGameAttribute(\"Divinity\")[0|i]&&(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=15),999==s?c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr)*(1+c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[130])/4)*(1+.25*m._customBlock_CompLV2(0))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",46,0)/100)*(1+m._customBlock_Thingies(\"CoralKidUpgBonus\",6,0)/100)*m._customBlock_Divinity(\"DivMultiTOTAL\",0,0)*(1+q._customBlock_getbonus2(1,505,-1)/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",0,6))*(1+m._customBlock_Summoning(\"VotingBonusz\",23,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",1,2)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][0])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][1])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][2])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][3])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])+c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][5]))))))*m._customBlock_Thingies(\"CoralKidUpgBonus\",4,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"22c\"])+(10*q._customBlock_AchieveStatus(298)+10*q._customBlock_AchieveStatus(304)+(15*m._customBlock_RiftStuff(\"RiftSkillBonus,13\",1)+(p._customBlock_GetBribeBonus(\"38\")+m._customBlock_Summoning(\"VaultUpgBonus\",71,0)))))/100):c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr)*(1+c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[130])/4)*(1+.25*m._customBlock_CompLV2(0))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",46,0)/100)*(1+m._customBlock_Thingies(\"CoralKidUpgBonus\",6,0)/100)*(1+q._customBlock_getbonus2(1,505,-1)/100)*m._customBlock_Divinity(\"DivPerHr\",i,0)*m._customBlock_Divinity(\"DivMultiTOTAL\",0,0)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",0,6))*(1+m._customBlock_Summoning(\"VotingBonusz\",23,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",1,2)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][0])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][1])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][2])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][3])+(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][4])+c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][5]))))))*m._customBlock_Thingies(\"CoralKidUpgBonus\",4,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"22c\"])+(10*q._customBlock_AchieveStatus(298)+10*q._customBlock_AchieveStatus(304)+(15*m._customBlock_RiftStuff(\"RiftSkillBonus,13\",1)+(p._customBlock_GetBribeBonus(\"38\")+m._customBlock_Summoning(\"VaultUpgBonus\",71,0)))))/100))"
            ],
            "trade": {
                "index": 16,
                "item": "Critter10A",
                "costGrowth": 1.07,
                "vaultUpgrade": 71,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 71
            },
            "index": 71,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    71
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(72, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Divine_Knowledge"),
            "baseCost": 7500000000000,
            "costScaling": 1.35,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 4900,
            "description": new GameText("+{%_Divinity_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 2.8531167061100025,
            "hints": undefined,
            "reads": [
                "\"DivPerHr_EXP\"==e?(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=0,0==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=1:1==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=2:2==a.engine.getGameAttribute(\"Divinity\")[0|i]||3==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=1:4==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=7:5==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=3:6==a.engine.getGameAttribute(\"Divinity\")[0|i]?a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=8:7==a.engine.getGameAttribute(\"Divinity\")[0|i]&&(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr=10),c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.DivPerHr)*(1+c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[130])/4)*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Thingies(\"CoralKidUpgBonus\",0,0)/100)*(1+m._customBlock_Thingies(\"CoralKidUpgBonus\",8,0)/100)*Math.max(1,1+m._customBlock_Divinity(\"Bonus_MAJOR\",0,6))*(1+q._customBlock_getbonus2(1,506,-1)/100)*(1+m._customBlock_Companions(16))*(1+(10*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Divinity\")[25])-10)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"22c\"])+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",22,0)+(6*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w5a5\")+(k._customBlock_StampBonusOfTypeX(\"DivineExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M3ACTIVE)+(w._customBlock_ArbitraryCode(\"StatueBonusGiven23\")+(p._customBlock_MealBonus(\"DivExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.DivXP)+(k._customBlock_GetTalentNumber(1,464)+(10*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][4][4])+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,13\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[62])+(q._customBlock_GuildBonuses(14)+(q._customBlock_ArcadeBonus(37)+(v._customBlock_EtcBonuses(\"74\")+(m._customBlock_Summoning(\"VotingBonusz\",23,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_Summoning(\"VaultUpgBonus\",72,0)))))))))))))))))))/100)):\"DivMultiTOTAL\"==e?Math.max(1,m._customBlock_Divinity(\"DivMulti\",0,0)*m._customBlock_Divinity(\"DivMulti\",1,0)*m._customBlock_Divinity(\"DivMulti\",2,0)*m._customBlock_Divinity(\"DivMulti\",3,0)*m._customBlock_Divinity(\"DivMulti\",4,0)*m._customBlock_Divinity(\"DivMulti\",5,0)):1"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 72
            },
            "index": 72,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    72
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.4064204112709903e+31
        }),
        new VaultShopRowBase(73, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Smarter_Villagers"),
            "baseCost": 9000000000000,
            "costScaling": 3.15,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 5000,
            "description": new GameText("+{%_EXP_gain_for"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("all_Villagers!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 3.138428376721003,
            "hints": undefined,
            "reads": [
                "2==t&&(e=a.engine.getGameAttribute(\"DNSM\"),s=1+m._customBlock_Holes2(\"Fountain_BonTOT\",0,14)/100,e.h.HoleozDxp=s),Math.max(1,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.HoleozDxp))*(100+m._customBlock_Holes(\"B_UPG\",0,25))*Math.max(1,(1+m._customBlock_Windwalker(\"CompassBonus\",59,0)/100)*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",12,0)/100)*(1+m._customBlock_Ninja(\"PristineBon\",21,0)/100)*(1+2*m._customBlock_Companions(13))*(1+w._customBlock_ArbitraryCode(\"StatueBonusGiven28\")/100)*(1+(m._customBlock_Holes(\"JarCollectibleBonus\",4,0)+(m._customBlock_Holes(\"JarCollectibleBonus\",10,0)+(m._customBlock_Holes(\"JarCollectibleBonus\",12,0)+(m._customBlock_Holes(\"JarCollectibleBonus\",22,0)+(m._customBlock_Holes(\"JarCollectibleBonus\",29,0)+m._customBlock_Holes(\"JarCollectibleBonus\",35,0))))))/100)*(1+25*m._customBlock_Summoning(\"EventShopOwned\",6,0)/100)*(1+m._customBlock_Thingies(\"LoreEpiBon\",1,0)/100)*(1+50*c.asNumber(a.engine.getGameAttribute(\"BundlesReceived\").h.bun_u)/100))*c.asNumber(a.engine.getGameAttribute(\"Holes\")[3][0|t])*(1+c.asNumber(a.engine.getGameAttribute(\"Holes\")[23][0|t]))*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",51,0)/100)*(1+q._customBlock_ArcadeBonus(38)/100)*(1+m._customBlock_Summoning(\"GrimoireUpgBonus\",29,0)/100)*(1+m._customBlock_ArcaneType(\"ArcaneUpgBonus\",32,0)/100)*(1+m._customBlock_Holes(\"CosmoBonusQTY\",1,5)*Math.floor(m._customBlock_Holes(\"LeastOpalsInVillager\",0,0)/5)/100)*(1+(m._customBlock_Holes(\"MonumentROGbonuses\",0,3)+(m._customBlock_Holes(\"MonumentROGbonuses\",1,3)+m._customBlock_Holes(\"MonumentROGbonuses\",2,3)+(m._customBlock_Holes(\"MeasurementBonusTOTAL\",7,0)+(Math.floor(c.asNumber(a.engine.getGameAttribute(\"Holes\")[3][0|t])/10)*m._customBlock_Holes(\"CosmoBonusQTY\",1,0)+(m._customBlock_Holes(\"CosmoBonusQTY\",1,1)*m._customBlock_Holes(\"CosSchBlt\",0,0)+(m._customBlock_Holes(\"CosmoBonusQTY\",1,2)+(m._customBlock_Holes(\"B_UPG\",48,0)+(Math.min(4*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"caveB\"),50)+(m._customBlock_Holes(\"BellBonuss\",1,0)+(m._customBlock_Holes(\"MeasurementBonusTOTAL\",0,0)+(m._customBlock_Summoning(\"WinBonus\",21,0)+m._customBlock_Summoning(\"VaultUpgBonus\",73,0))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 73,
            "raisedMax": 60,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    73
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.0402782030278332e+43
        }),
        new VaultShopRowBase(74, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Super_Slab"),
            "baseCost": 15000000000000,
            "costScaling": 15,
            "maxLevel": 20,
            "value": 1,
            "unlockRequirement": 5100,
            "description": new GameText("All_Slab_bonuses_are_}x_larger._You_can_see"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("these_at_the_top_of_your_Slab_in_W5_town."),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 3.452271214393104,
            "hints": undefined,
            "reads": [
                "\"SailingExpMulti\"==e?w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(q._customBlock_getbonus2(1,326,-1)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.SailXP)+(10*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][4][4])+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,12\",0)+(q._customBlock_GuildBonuses(14)+m._customBlock_Summoning(\"VaultUpgBonus\",66,0))))))/100):\"SlabboBonus_AllMulti\"==e?(1+m._customBlock_Summoning2(\"MeritocBonusz\",23,0)/100)*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",28,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",74,0)/100):\"SlabboBonus\"==e?4==i?1==m._customBlock_Ninja(\"EmporiumBonus\",17,0)?5*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1e3)/10):0:5==i?1==m._customBlock_Ninja(\"EmporiumBonus\",18,0)?3*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1e3)/10):0:6==i?1==m._customBlock_GamingStatType(\"SuperBitType\",25,0)?3*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1300)/5):0:7==i&&1==m._customBlock_GamingStatType(\"SuperBitType\",34,0)?.1*(1+q._customBlock_MainframeBonus(15)/100)*m._customBlock_Sailing(\"SlabboBonus_AllMulti\",0,0)*Math.floor(Math.max(0,a.engine.getGameAttribute(\"Cards\")[1].length-1300)/5):0:1"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 74,
            "raisedMax": 30,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    74
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 7.0926070941466e+47
        }),
        new VaultShopRowBase(75, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Better_Captains"),
            "baseCost": 25000000000000,
            "costScaling": 1.35,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 5200,
            "description": new GameText("You_Sailing_Captains_gain_+{%_more_EXP_from"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("each_trip_they_make!"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 3.7974983358324144,
            "hints": [
                new GameText("Captains_gain_EXP_at_the_end_of_each_sailing_voyage,_based_on_how_far_the_trip_was._Leveling_them_up_increases_their_bonuses,_as_shown_in_the_CREW_tab.")
            ],
            "reads": [
                "m._customBlock_Sailing(\"DaveyJonesBonus\",0,0)*(1+m._customBlock_Summoning(\"VotingBonusz\",24,0)/100)*Math.max(1,4*m._customBlock_Companions(56))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",45,0)/100)*p._customBlock_MenagerieStuff(\"NightmarinerBon\",1,0)*(1+(q._customBlock_getbonus2(1,327,-1)+(20*q._customBlock_AchieveStatus(301)+(3*q._customBlock_AchieveStatus(310)+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",17,-1)+m._customBlock_Summoning(\"VaultUpgBonus\",75,0)))))/100)"
            ],
            "trade": {
                "index": 17,
                "item": "Ladle",
                "costGrowth": 1.25,
                "vaultUpgrade": 75,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 75
            },
            "index": 75,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    75
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(76, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Big_Blessings"),
            "baseCost": 45000000000000,
            "costScaling": 3.5,
            "maxLevel": 30,
            "value": 1,
            "unlockRequirement": 5300,
            "description": new GameText("All_Divinity_Blessings_have_a_+{_higher"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Max_LV!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 4.177248169415656,
            "hints": [
                new GameText("Divinity_Blessings_are_the_passive,_permanent_upgrades_that_each_Divinity_has._You'll_see_them_underneath_the_MINOR_bonus_description_of_each_Divinity.")
            ],
            "reads": [
                "Math.round(100+(m._customBlock_Thingies(\"CoralKidUpgBonus\",1,0)+(m._customBlock_Minehead(\"BonusQTY\",9,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",76,0)+(p._customBlock_JellyOperation(\"RoG_BonusQTY\",49,0)+p._customBlock_JellyOperation(\"RoG_BonusQTY\",63,0))))))"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 76,
            "raisedMax": 40,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    76
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 4.3539612195353755e+35
        }),
        new VaultShopRowBase(77, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Farming_Knowledge"),
            "baseCost": 100000000000000,
            "costScaling": 1.33,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 5700,
            "description": new GameText("+{%_Farming_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 4.594972986357222,
            "hints": undefined,
            "reads": [
                "Math.max(1,m._customBlock_FarmingStuffs(\"BasketUpgQTY\",99,4))*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(m._customBlock_FarmingStuffs(\"BasketUpgQTY\",0,3)+(m._customBlock_GamingStatType(\"MSA_Bonus\",6,0)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,15\",0)+(p._customBlock_MealBonus(\"zFarmExp\")+(q._customBlock_ArcadeBonus(36)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",21,0)+m._customBlock_Summoning(\"VaultUpgBonus\",77,0))))))/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",22,0)/100)*(1+m._customBlock_Summoning(\"WinBonus\",8,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6FarmEXP\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven25\")+(2*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6b2\")+m._customBlock_Ninja(\"PristineBon\",9,0)))+(q._customBlock_MainframeBonus(16)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[66])+(q._customBlock_GuildBonuses(14)+(10*q._customBlock_AchieveStatus(360)+(15*q._customBlock_AchieveStatus(356)+m._customBlock_Summoning(\"VotingBonusz\",29,0)))))))/100)*(1+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",24,-1)+2*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][5][2]))/100)*(1+m._customBlock_FarmingStuffs(\"LandRankUpgBonusTOTAL\",4,0)/100)*(1+q._customBlock_getbonus2(1,206,-1)/100)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 77
            },
            "index": 77,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    77
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 7.307024326714555e+31
        }),
        new VaultShopRowBase(78, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Croppius_Evolvius"),
            "baseCost": 220000000000000,
            "costScaling": 1.23,
            "maxLevel": 250,
            "value": 8,
            "unlockRequirement": 5800,
            "description": new GameText("}x_higher_Evo_Chance_for_all_Farming_crops!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 5.054470284992945,
            "hints": [
                new GameText("Crop_Evo_chance_is_the_chance_that_a_crop_evolves_to_the_next_type._You_want_this_to_happen_so_you_can_collect_more_and_more_crop_types,_for_bigger_bonuses!")
            ],
            "reads": [
                "(1+m._customBlock_FarmingStuffs(\"BasketUpgQTY\",0,4)/100)*(1+m._customBlock_Summoning(\"WinBonus\",10,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",2,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",35,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W10AllCharz)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y6)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6FarmEvo\"])/100)*(1+50*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w7b5\")/100)*(1+p._customBlock_MealBonus(\"zCropEvo\")/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",78,0)/100)*(1+m._customBlock_Holes(\"MonumentROGbonuses\",2,4)/100)*(1+k._customBlock_StampBonusOfTypeX(\"CropEvo\")/100)*(1+m._customBlock_Summoning(\"GrimoireUpgBonus\",14,0)/100)*(1+p._customBlock_MealBonus(\"zCropEvoSumm\")*Math.ceil((c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])+1)/50)/100)*(1+5*q._customBlock_AchieveStatus(355)/100)*Math.max(1,m._customBlock_RandomEvent(\"KillroyBonuses\",1,0))*Math.max(1,m._customBlock_FarmingStuffs(\"BasketUpgQTY\",99,1))*(1+15*m._customBlock_RiftStuff(\"RiftSkillBonus,15\",1)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[65])*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])/100)*Math.max(1,m._customBlock_FarmingStuffs(\"LandRankUpgBonusTOTAL\",0,0))*Math.max(1,q._customBlock_getbonus2(1,205,-1))*(1+(m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",0,0)*c.asNumber(a.engine.getGameAttribute(\"FarmRank\")[0][0])+m._customBlock_Summoning(\"VotingBonusz\",29,0))/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",0,0)/100)*(1+m._customBlock_Minehead(\"Button_Bonuses\",5,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",1,0)/100)*(1+m._customBlock_FarmingStuffs(\"StickerBonus\",4,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",2,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",3,0)/100)*(1+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-50)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",4,0)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-100)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",5,0)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-150)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",6,0)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-200)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",7,0)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-250)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",8,0)))))/100)",
                "m._customBlock_FarmingStuffs(\"CropType\",t,0)==c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SeedInfo[0|c.asNumber(a.engine.getGameAttribute(\"FarmPlot\")[0|t][0])][3])?0:(1+m._customBlock_FarmingStuffs(\"BasketUpgQTY\",0,4)/100)*(1+m._customBlock_Summoning(\"WinBonus\",10,0)/100)*(1+m._customBlock_Holes(\"LampBonuses\",2,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",35,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W10AllCharz)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y6)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6FarmEvo\"])/100)*(1+50*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w7b5\")/100)*(1+p._customBlock_MealBonus(\"zCropEvo\")/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",78,0)/100)*(1+m._customBlock_Holes(\"MonumentROGbonuses\",2,4)/100)*(1+k._customBlock_StampBonusOfTypeX(\"CropEvo\")/100)*(1+m._customBlock_Summoning(\"GrimoireUpgBonus\",14,0)/100)*(1+p._customBlock_MealBonus(\"zCropEvoSumm\")*Math.ceil((c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])+1)/50)/100)*(1+5*q._customBlock_AchieveStatus(355)/100)*Math.max(1,m._customBlock_RandomEvent(\"KillroyBonuses\",1,0))*Math.max(1,m._customBlock_FarmingStuffs(\"BasketUpgQTY\",99,1))*(1+15*m._customBlock_RiftStuff(\"RiftSkillBonus,15\",1)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[65])*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])/100)*Math.max(1,m._customBlock_FarmingStuffs(\"LandRankUpgBonusTOTAL\",0,0))*Math.max(1,q._customBlock_getbonus2(1,205,-1))*(1+(m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",0,0)*c.asNumber(a.engine.getGameAttribute(\"FarmRank\")[0][0|t])+m._customBlock_Summoning(\"VotingBonusz\",29,0))/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",0,0)/100)*(1+m._customBlock_Minehead(\"Button_Bonuses\",5,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",1,0)/100)*(1+m._customBlock_FarmingStuffs(\"StickerBonus\",4,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",2,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",3,0)/100)*(1+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-50)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",4,0)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-100)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",5,0)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-150)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",6,0)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-200)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",7,0)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"Lv0\")[16])-250)*m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",8,0)))))/100)*c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[24].behaviors.getBehavior(\"ActorEvents_623\"),za)._GenINFO[68][0|c.asNumber(a.engine.getGameAttribute(\"FarmPlot\")[0|t][0])])*Math.pow(m._customBlock_FarmingStuffs(\"NextCropChanceDENOM\",c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SeedInfo[0|c.asNumber(a.engine.getGameAttribute(\"FarmPlot\")[0|t][0])][6]),0),c.asNumber(a.engine.getGameAttribute(\"FarmPlot\")[0|t][2]))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 78
            },
            "index": 78,
            "raisedMax": 285,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    78
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.0292112094967715e+41
        }),
        new VaultShopRowBase(79, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Properly_Funded_Research"),
            "baseCost": 450000000000000,
            "costScaling": 40,
            "maxLevel": 10,
            "value": 1,
            "unlockRequirement": 5900,
            "description": new GameText("All_Crop_Depot_bonuses_are_+{%_higher!"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 5.55991731349224,
            "hints": [
                new GameText("The_Crop_Depot_bonuses_can_be_found_by_clicking_on_the_Scientist_Blobulyte._He's_the_one_with_the_giant_pencil,_left_of_the_Farmer's_Market!")
            ],
            "reads": [
                "(1+q._customBlock_MainframeBonus(17)/100)*(1+(m._customBlock_Summoning(\"GrimoireUpgBonus\",22,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",40,0)+m._customBlock_Summoning(\"VaultUpgBonus\",79,0)))/100)"
            ],
            "trade": undefined,
            "mostListed": undefined,
            "index": 79,
            "raisedMax": 20,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    79
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 7.053685079605473e+45
        }),
        new VaultShopRowBase(80, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Raw_Damage"),
            "baseCost": 2000000000000000,
            "costScaling": 1.5,
            "maxLevel": 500,
            "value": 2,
            "unlockRequirement": 6000,
            "description": new GameText("+{%_Damage_for_all_players."),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("This_is_indeed_additive,_don't_get_too_excited."),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 6.115909044841464,
            "hints": undefined,
            "reads": [
                "a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtLIST.push(1+(Math.pow(c.asNumber(a.engine.getGameAttribute(\"DummyNumbersStatManager\").h.DamageDealtSTATtype),.7)+(m._customBlock_Summoning(\"VaultUpgBonus\",27,0)*m._customBlock_Summoning(\"VaultKillzTotal\",6,0)+m._customBlock_Summoning(\"VaultUpgBonus\",15,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[338])+(.4*m._customBlock_Summoning(\"VaultUpgBonus\",10,0)+p._customBlock_GetBribeBonus(\"30\"))+p._customBlock_GetBribeBonus(\"20\")+(k._customBlock_StampBonusOfTypeX(\"PctDmg\")+m._customBlock_FarmingStuffs(\"LankRankUpgBonus\",14,0)+w._customBlock_ArbitraryCode(\"StatueBonusGiven22\")+k._customBlock_GetTalentNumber(1,113))+(k._customBlock_getLOG(w._customBlock_PlayerHPmax())*k._customBlock_GetTalentNumber(1,86)+(k._customBlock_getLOG(w._customBlock_PlayerMPmax())*k._customBlock_GetTalentNumber(1,446)+(m._customBlock_Summoning(\"OwlBonuses\",2,0)+(m._customBlock_Summoning(\"RooBonuses\",4,0)+(m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",4,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",80,0)+m._customBlock_Spelunk(\"ShopUpgBonus\",64,0)))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 80
            },
            "index": 80,
            "raisedMax": 535,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    80
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 3.9568046019625576e+110
        }),
        new VaultShopRowBase(81, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Finders_Keepers"),
            "baseCost": 6500000000000000,
            "costScaling": 1.22,
            "maxLevel": 250,
            "value": 1,
            "unlockRequirement": 6200,
            "description": new GameText("+{%_more_Jade_gained_from_Sneaking!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Use_these_to_upgrade_your_Ninja_Twins!"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 6.727499949325611,
            "hints": undefined,
            "reads": [
                "(1+(m._customBlock_GamingStatType(\"MSA_Bonus\",7,0)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",23,0)+(q._customBlock_ArcadeBonus(35)+m._customBlock_Summoning(\"VaultUpgBonus\",81,0))))/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[75])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.TaskShopDesc[5][3][11])*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][5][3])/100)"
            ],
            "trade": {
                "index": 18,
                "item": "Critter11",
                "costGrowth": 1.2,
                "vaultUpgrade": 81,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 81
            },
            "index": 81,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    81
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(82, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sneaking_Knowledge"),
            "baseCost": 1.5e+16,
            "costScaling": 1.3,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 6400,
            "description": new GameText("+{%_Seanking_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 7.400249944258173,
            "hints": undefined,
            "reads": [
                "-1==i?(s=a.engine.getGameAttribute(\"DNSM\"),r=Math.round(3*c.asNumber(a.engine.getGameAttribute(\"Ninja\")[102][0])+(2-Math.min(2,Math.floor(c.getMouseY()/150))))):(s=a.engine.getGameAttribute(\"DNSM\"),r=a.engine.getGameAttribute(\"Ninja\")[0|t][0]),s.h.NjaDN1=r,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaInfo[11][0|c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN1)])*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Ninja(\"NLbonuses\",2,0)/100)*(1+m._customBlock_Ninja(\"NLbonuses\",19,0)/100)*(1+q._customBlock_ArcadeBonus(52)/100)*(1+m._customBlock_Ninja(\"NinjaBonus\",10,-1)/100)*(1+m._customBlock_Windwalker(\"CompassBonus\",49,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",4,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6SneakEXP\"])+(p._customBlock_MealBonus(\"zSneakExp\")+25*m._customBlock_RiftStuff(\"RiftSkillBonus,16\",0)+m._customBlock_Ninja(\"PristineBon\",7,0))+3*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6a4\")+(q._customBlock_MainframeBonus(16)+(k._customBlock_StampBonusOfTypeX(\"SneakExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[74])+(q._customBlock_GuildBonuses(14)+q._customBlock_getbonus2(1,431,-1)+(10*q._customBlock_AchieveStatus(370)+(m._customBlock_Summoning(\"VotingBonusz\",25,0)+m._customBlock_Summoning(\"VaultUpgBonus\",82,0))))))))/100)*(1+(m._customBlock_Ninja(\"NinjaBonus\",t,13)+m._customBlock_Ninja(\"NinjaBonus\",t,19)+(m._customBlock_Ninja(\"NinjaBonus\",t,3)+m._customBlock_Ninja(\"NinjaBonus\",t,7)))/100)*Math.max(0,1-100*m._customBlock_Ninja(\"NinjaBonus\",t,5))*(1+m._customBlock_Summoning(\"WinBonus\",6,0)/100)*(1+1.5*m._customBlock_Companions(163))*Math.max(1,q._customBlock_getbonus2(2,431,-1))"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 82
            },
            "index": 82,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    82
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 8.924193001088861e+32
        }),
        new VaultShopRowBase(83, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("White_Essentials"),
            "baseCost": 6.5e+16,
            "costScaling": 1.2,
            "maxLevel": 200,
            "value": 1,
            "unlockRequirement": 6500,
            "description": new GameText("Generate_+{%_more_White_Essence_per_hour"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("to_spend_on_Summoning_upgrades!"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 8.14027493868399,
            "hints": [
                new GameText("You_can_find_the_Summoning_Upgrades_by_clicking_on_the_floating_White_Stone._It's_on_the_left_side_of_the_World_6_town_map!")
            ],
            "reads": [
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 83
            },
            "index": 83,
            "raisedMax": 235,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    83
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 1.0718037091381624e+37
        }),
        new VaultShopRowBase(84, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Summoning_Knowledge"),
            "baseCost": 3e+17,
            "costScaling": 1.3,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 6750,
            "description": new GameText("+{%_Summoning_EXP_Gain"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 8.95430243255239,
            "hints": undefined,
            "reads": [
                "\"SummEXPgain\"==e?Math.max(1,q._customBlock_getbonus2(1,596,-1))*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6SummEXP\"])+(3*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"w6b1\")+(p._customBlock_MealBonus(\"zSummonExp\")+(q._customBlock_MainframeBonus(16)+m._customBlock_Summoning(\"VaultUpgBonus\",84,0)))))/100)*(1+q._customBlock_ArcadeBonus(53)/100)*(1+m._customBlock_Companions(121))*(1+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",25,-1)+25*m._customBlock_RiftStuff(\"RiftSkillBonus,17\",0)+(k._customBlock_StampBonusOfTypeX(\"SummonExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[77])+(q._customBlock_GuildBonuses(14)+m._customBlock_Summoning(\"VotingBonusz\",28,0)))))/100):\"SpikePlacementDMG\"==e?(m._customBlock_Summoning(\"SummUpgBonus\",15,0)+m._customBlock_Summoning(\"UnitDMG\",-1,0)*(m._customBlock_Summoning(\"SummUpgBonus\",68,0)/100))*(1+m._customBlock_Summoning(\"SummUpgBonus\",77,0)/100):m._customBlock_Summoning2(e,t,i)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 84
            },
            "index": 84,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    84
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.159654706263487e+34
        }),
        new VaultShopRowBase(85, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bigger_Better_Beans"),
            "baseCost": 2.5e+18,
            "costScaling": 2.5,
            "maxLevel": 50,
            "value": 2,
            "unlockRequirement": 6900,
            "description": new GameText("Get_+{%_more_Magic_Beans_to_spend_at_the"),
            "hasTooltip": true,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Night_Market!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 9.84973267580763,
            "hints": [
                new GameText("Get_Magic_Beans_by_buying_the_'Crop_Transfer_Ticket'_from_W6_Town_Shop,_and_dropping_it_on_Legumulyte_found_in_the_Mama_Troll_map_deep_in_the_Bamboo_Forest_of_World_6!")
            ],
            "reads": [
                "Math.pow(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FarmiBeanDN),.5)*(1+m._customBlock_FarmingStuffs(\"BasketUpgQTY\",0,6)/100)*(1+(25*m._customBlock_Ninja(\"EmporiumBonus\",15,0)+(5*q._customBlock_AchieveStatus(363)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",16,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",17,0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",18,0)+m._customBlock_Summoning(\"VaultUpgBonus\",85,0))))))/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",19,0)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",20,0)/100)"
            ],
            "trade": {
                "index": 19,
                "item": "Spelunking4",
                "costGrowth": 1.25,
                "vaultUpgrade": 85,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 85
            },
            "index": 85,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    85
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(86, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("24_Karat_Foods"),
            "baseCost": 4e+19,
            "costScaling": 4,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 7000,
            "description": new GameText("Golden_Food_bonuses_are_+{%_bigger._This_is"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("extra_powerful_thanks_to_the_Beanstalk!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 10.834705943388395,
            "hints": undefined,
            "reads": [
                "(1+(m._customBlock_GetSetBonus(\"SECRET_SET\",\"Bonus\",0,0)+50*m._customBlock_Companions(174))/100)*(Math.max(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FamBonusQTYs.h[66]),1)+(v._customBlock_EtcBonuses(\"8\")+(k._customBlock_GetTalentNumber(1,99)+(k._customBlock_StampBonusOfTypeX(\"GFood\")+(q._customBlock_AchieveStatus(37)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.GFoodz)+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",14,0)+(p._customBlock_MealBonus(\"zGoldFood\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[69])+(p._customBlock_GetBribeBonus(\"36\")+(m._customBlock_Ninja(\"PristineBon\",14,0)+(2*q._customBlock_AchieveStatus(380)+3*q._customBlock_AchieveStatus(383)+(m._customBlock_Summoning(\"VotingBonusz\",26,0)+(q._customBlock_getbonus2(1,209,-1)*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CalcTalentMAP.h[209])+(m._customBlock_Companions(48)+(m._customBlock_Thingies(\"LegendPTS_bonus\",25,0)+(Math.min(4*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"cropfallEvent1\"),50)+Math.min(5*w._customBlock_RunCodeOfTypeXforThingY(\"CardLv\",\"anni5Event1\"),50)+(m._customBlock_Companions(155)+1e4*m._customBlock_Companions(174)+(m._customBlock_Summoning(\"VaultUpgBonus\",86,0)+(p._customBlock_JellyOperation(\"RoG_BonusQTY\",10,0)+p._customBlock_JellyOperation(\"RoG_BonusQTY\",51,0))))))))))))))))))))/100)"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 86
            },
            "index": 86,
            "raisedMax": 85,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    86
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 2.1619972063588357e+71
        }),
        new VaultShopRowBase(87, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Rest_of_the_Essentials"),
            "baseCost": 2e+20,
            "costScaling": 1.2,
            "maxLevel": 200,
            "value": 1,
            "unlockRequirement": 7100,
            "description": new GameText("Generate_+{%_more_of_the_other_Essence!"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("_"),
            "mastery": 89,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 11.918176537727234,
            "hints": undefined,
            "reads": [
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0",
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0",
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0",
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0",
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0",
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0",
                "0==m._customBlock_Summoning(\"SummRockUnlocked\",t,0)?0:0==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",65,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",0,0)*m._customBlock_Summoning(\"SummUpgBonus\",0,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6WhiteEss\"])+(w._customBlock_ArbitraryCode(\"StatueBonusGiven27\")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(\"VaultUpgBonus\",83,0))))/100)*(1+k._customBlock_StampBonusOfTypeX(\"WhiteEss\")/100):1==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",66,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.A7AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",1,0)*m._customBlock_Summoning(\"SummUpgBonus\",11,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",4,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):2==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",67,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y7)/100)*(1+m._customBlock_Summoning(\"SummVictories\",2,0)*m._customBlock_Summoning(\"SummUpgBonus\",18,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",13,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):3==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",30,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",3,0)*m._customBlock_Summoning(\"SummUpgBonus\",27,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",23,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"123Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):4==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",40,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.M8AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",4,0)*m._customBlock_Summoning(\"SummUpgBonus\",38,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",33,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):5==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",52,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.W9AllCharz)/100)*(1+m._customBlock_Summoning(\"SummVictories\",5,0)*m._customBlock_Summoning(\"SummUpgBonus\",46,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",44,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):6==t?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",58,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",6,0)*m._customBlock_Summoning(\"SummUpgBonus\",54,0)/100)*(1+m._customBlock_Summoning(\"SummUpgBonus\",53,0)/100)*(1+(k._customBlock_StampBonusOfTypeX(\"456Ess\")+m._customBlock_Summoning(\"VaultUpgBonus\",87,0))/100):7==t&&1==m._customBlock_Spelunk(\"DoWeHaveLoreN1\",4,0)?10*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SumAllEss)*(1+m._customBlock_Summoning(\"SummUpgBonus\",80,0)*c.asNumber(a.engine.getGameAttribute(\"Lv0\")[18])/100)*(1+m._customBlock_Summoning(\"SummVictories\",7,0)*m._customBlock_Summoning(\"SummUpgBonus\",73,0)/100)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",87,0)/100):0"
            ],
            "trade": {
                "index": 20,
                "item": "SilverPen",
                "costGrowth": 1.5,
                "vaultUpgrade": 87,
                "vaultRaiseBoosted": true
            },
            "mostListed": {
                "upgrade": 87
            },
            "index": 87,
            "raisedMax": undefined,
            "traded": true,
            "boosted": true,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    87
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        }),
        new VaultShopRowBase(88, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Topheavy_Charms"),
            "baseCost": 5e+21,
            "costScaling": 1.3,
            "maxLevel": 100,
            "value": 1,
            "unlockRequirement": 7300,
            "description": new GameText("Boost_the_max_possible_LV_by_+{_for_all"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("Sneaking_Charms_you_find!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 13.10999419149996,
            "hints": undefined,
            "reads": [
                "99==t?1:11==t?Math.round((c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t])+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[7][0|t]))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][5])+(c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][3])*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[231])+(m._customBlock_Ninja(\"NinjaBonus\",21,-1)+(Math.ceil(m._customBlock_Ninja(\"GemstoneBonus\",7,0))+Math.floor(m._customBlock_GamingStatType(\"PaletteBonus\",30,0)+(m._customBlock_Summoning(\"VaultUpgBonus\",88,0)+100*m._customBlock_Dreamstuff(\"CloudBonus\",53))))))):6==t||7==t||10==t||12==t?(c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t])+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[7][0|t]))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][5])+(c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][3])+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[7][0|t]))*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[231]):17>t?(c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t])+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[7][0|t]))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][5]):c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][5])"
            ],
            "trade": undefined,
            "mostListed": {
                "upgrade": 88
            },
            "index": 88,
            "raisedMax": 135,
            "traded": false,
            "boosted": false,
            "bundled": true,
            "listed": true,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    88
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": 5.269917425733951e+38
        }),
        new VaultShopRowBase(89, <VaultShopRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Vault_Mastery_III"),
            "baseCost": 1.5e+22,
            "costScaling": 3.25,
            "maxLevel": 50,
            "value": 1,
            "unlockRequirement": 7500,
            "description": new GameText("}x_higher_bonuses_from_all_the_Vault_Upgrades"),
            "hasTooltip": false,
            "filler1": 0,
            "filler2": 0,
            "filler3": 0,
            "description2": new GameText("above_with_the_Red_Highlight!!!"),
            "mastery": undefined,
            "extraLevels": undefined,
            "everyLevels": undefined,
            "costMultiplier": 14.420993610649957,
            "hints": undefined,
            "reads": [
                "-1==c.getCurrentSceneName().indexOf(\"Tutorial\")?32==t||1==t||6==t||7==t||8==t||9==t||13==t||999==t||999==t||33==t||36==t||40==t||42==t||43==t||44==t||49==t||51==t||52==t||53==t||57==t||61==t||89==t||64==t||70==t||73==t||74==t||76==t||79==t||85==t||86==t||88==t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5]):0==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-50)+Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])-100))))*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):60==t?(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[60][5])+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-25)+(Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-50)+(2*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-100)+(3*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-200)+(5*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-300)+(7*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-400)+10*Math.max(0,c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])-450))))))))*(1+Math.floor(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[60])/25)/5)*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):32>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",32,0)/100):61>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",61,0)/100):89>t?c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][5])*(1+m._customBlock_Summoning(\"VaultUpgBonus\",89,0)/100):0:0"
            ],
            "trade": {
                "index": 21,
                "item": "Refinery9",
                "costGrowth": 1.5,
                "vaultUpgrade": 89,
                "vaultRaiseBoosted": false
            },
            "mostListed": undefined,
            "index": 89,
            "raisedMax": undefined,
            "traded": true,
            "boosted": false,
            "bundled": true,
            "listed": false,
            "cost": {
                "fact": "summoning_cost_rules",
                "rule": "VaultUpgCost",
                "arguments": [
                    89
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "totalCost": undefined
        })    
]
}
