import { GameText } from '../model/gameText';
import { GlimboShopRowModel } from '../model/glimboShopRowModel';
import { RulePriceModel } from '../model/rulePriceModel';
import { VaultUpgradeModel } from '../model/vaultUpgradeModel';

export class GlimboShopRowBase { constructor(public index: number, public data: GlimboShopRowModel) { } }



export const initGlimboShop = () => {
    return [    
        new GlimboShopRowBase(0, <GlimboShopRowModel>{
            "index": 0,
            "item": "Coral3",
            "costGrowth": 1.06,
            "vaultUpgrade": 2,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(1, <GlimboShopRowModel>{
            "index": 1,
            "item": "Pearl6",
            "costGrowth": 1.005,
            "vaultUpgrade": 3,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(2, <GlimboShopRowModel>{
            "index": 2,
            "item": "Refinery3",
            "costGrowth": 1.2,
            "vaultUpgrade": 13,
            "vaultRaiseBoosted": false,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(3, <GlimboShopRowModel>{
            "index": 3,
            "item": "Refinery4",
            "costGrowth": 1.1,
            "vaultUpgrade": 21,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(4, <GlimboShopRowModel>{
            "index": 4,
            "item": "w7B1b",
            "costGrowth": 1.4,
            "vaultUpgrade": 32,
            "vaultRaiseBoosted": false,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(5, <GlimboShopRowModel>{
            "index": 5,
            "item": "Critter7A",
            "costGrowth": 1.06,
            "vaultUpgrade": 43,
            "vaultRaiseBoosted": false,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(6, <GlimboShopRowModel>{
            "index": 6,
            "item": "Refinery5",
            "costGrowth": 1.1,
            "vaultUpgrade": 45,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(7, <GlimboShopRowModel>{
            "index": 7,
            "item": "Coral4",
            "costGrowth": 1.06,
            "vaultUpgrade": 50,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(8, <GlimboShopRowModel>{
            "index": 8,
            "item": "Refinery6",
            "costGrowth": 1.1,
            "vaultUpgrade": 54,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(9, <GlimboShopRowModel>{
            "index": 9,
            "item": "Critter9A",
            "costGrowth": 1.05,
            "vaultUpgrade": 56,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(10, <GlimboShopRowModel>{
            "index": 10,
            "item": "Timecandy5",
            "costGrowth": 1.01,
            "vaultUpgrade": 57,
            "vaultRaiseBoosted": false,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(11, <GlimboShopRowModel>{
            "index": 11,
            "item": "Refinery7",
            "costGrowth": 1.1,
            "vaultUpgrade": 58,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(12, <GlimboShopRowModel>{
            "index": 12,
            "item": "Refinery8",
            "costGrowth": 1.3,
            "vaultUpgrade": 61,
            "vaultRaiseBoosted": false,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(13, <GlimboShopRowModel>{
            "index": 13,
            "item": "Soul8",
            "costGrowth": 1.35,
            "vaultUpgrade": 63,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(14, <GlimboShopRowModel>{
            "index": 14,
            "item": "Quest110",
            "costGrowth": 1.35,
            "vaultUpgrade": 65,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(15, <GlimboShopRowModel>{
            "index": 15,
            "item": "w7B11b",
            "costGrowth": 1.25,
            "vaultUpgrade": 68,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(16, <GlimboShopRowModel>{
            "index": 16,
            "item": "Critter10A",
            "costGrowth": 1.07,
            "vaultUpgrade": 71,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(17, <GlimboShopRowModel>{
            "index": 17,
            "item": "Ladle",
            "costGrowth": 1.25,
            "vaultUpgrade": 75,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(18, <GlimboShopRowModel>{
            "index": 18,
            "item": "Critter11",
            "costGrowth": 1.2,
            "vaultUpgrade": 81,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(19, <GlimboShopRowModel>{
            "index": 19,
            "item": "Spelunking4",
            "costGrowth": 1.25,
            "vaultUpgrade": 85,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(20, <GlimboShopRowModel>{
            "index": 20,
            "item": "SilverPen",
            "costGrowth": 1.5,
            "vaultUpgrade": 87,
            "vaultRaiseBoosted": true,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    20
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new GlimboShopRowBase(21, <GlimboShopRowModel>{
            "index": 21,
            "item": "Refinery9",
            "costGrowth": 1.5,
            "vaultUpgrade": 89,
            "vaultRaiseBoosted": false,
            "upgrade": {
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
                ]
            },
            "cost": {
                "fact": "glimbo_cost_rule",
                "rule": "Glimbo_Cost",
                "arguments": [
                    21
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        })    
]
}
