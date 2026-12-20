import { CostRuleModel } from '../model/costRuleModel';

export class CostRuleBase { constructor(public index: number, public data: CostRuleModel) { } }



export const initCostRuleRepo = () => {
    return [    
        new CostRuleBase(0, <CostRuleModel>{
            "key": "arcade_cost_rule:ArcadeCost",
            "fact": "arcade_cost_rule",
            "branch": "ArcadeCost",
            "inputs": [
                "i"
            ],
            "expression": "101==a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]?2:100==a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]?5:39==i?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX(\"GoldBallz\")/100)*(5+3*c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]))):51==i||54==i||999==i?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX(\"GoldBallz\")/100)*(10+(5*c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]),1.43)))):70<=i?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX(\"GoldBallz\")/100)*(20+(10*c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]),1.92)))):62<=i?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX(\"GoldBallz\")/100)*(20+(10*c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]),1.69)))):55<=i&&60!=i&&61!=i?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX(\"GoldBallz\")/100)*(20+(10*c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]),1.83)))):Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX(\"GoldBallz\")/100)*(5+(3*c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"ArcadeUpg\")[0|i]),1.3))))"
        }),
        new CostRuleBase(1, <CostRuleModel>{
            "key": "arcane_cost_rule:ArcaneUpgCost",
            "fact": "arcane_cost_rule",
            "branch": "ArcaneUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "m._customBlock_Summoning(\"First3MC_CostRedux\",0,0)*m._customBlock_Summoning(\"AllMasterclassCostRedux\",0,0)*3*(1/(1+m._customBlock_ArcaneType(\"ArcaneUpgBonus\",49,0)*k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[392]))/100))*Math.pow(1.04,t)*(c.asNumber(a.engine.getGameAttribute(\"Arcane\")[Math.round(t)])+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.ArcaneUpg[0|t][1])+c.asNumber(a.engine.getGameAttribute(\"Arcane\")[Math.round(t)]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.ArcaneUpg[0|t][2])+.01,c.asNumber(a.engine.getGameAttribute(\"Arcane\")[Math.round(t)])))"
        }),
        new CostRuleBase(2, <CostRuleModel>{
            "key": "armory_cost_rule:ArmoryUpgCost",
            "fact": "armory_cost_rule",
            "branch": "ArmoryUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "3>c.asNumber(a.engine.getGameAttribute(\"RoyalG\")[2][46])&&46==c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[43][0|t])||1>c.asNumber(a.engine.getGameAttribute(\"RoyalG\")[2][58])&&58==c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[43][0|t])?46==c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[43][0|t])?2:3:25*m._customBlock_Summoning(\"AllMasterclassCostRedux\",0,0)*Math.pow(1.24,t)*(3+5*t)*(1/(1+(Math.max(0,Math.ceil((5-a.engine.getGameAttribute(\"CustomLists\").h.Research[43].indexOf(\"\"+t))/5))*p._customBlock_JellyOperation(\"RoG_BonusQTY\",11,0)+Math.max(0,Math.ceil((10-a.engine.getGameAttribute(\"CustomLists\").h.Research[43].indexOf(\"\"+t))/10))*p._customBlock_JellyOperation(\"RoG_BonusQTY\",26,0))/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.ArmoryUpg[0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[43][0|t])][1])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.ArmoryUpg[0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[43][0|t])][2]),c.asNumber(a.engine.getGameAttribute(\"RoyalG\")[2][Math.round(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[43][0|t]))]))"
        }),
        new CostRuleBase(3, <CostRuleModel>{
            "key": "atom_cost_rule:AtomCost",
            "fact": "atom_cost_rule",
            "branch": "AtomCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "(e=a.engine.getGameAttribute(\"DNSM\"),s=1/(1+(m._customBlock_GamingStatType(\"PaletteBonus\",35,0)+k._customBlock_StampBonusOfTypeX(\"AtomCost\")+m._customBlock_AtomCollider(\"AtomBonuses\",9,0)+(10*m._customBlock_GamingStatType(\"SuperBitType\",21,0)+(m._customBlock_Summoning(\"GrimoireUpgBonus\",51,0)+m._customBlock_Windwalker(\"CompassBonus\",50,0)))+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y5)+(c.asNumber(a.engine.getGameAttribute(\"TowerInfo\")[8])/10+(7*c.asNumber(a.engine.getGameAttribute(\"Tasks\")[2][4][6])+m._customBlock_Bubbastuff(\"BubbaRoG_Bonuses\",7,0)))))/100)*(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AtomInfo[0|t][3])+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AtomInfo[0|t][1])*c.asNumber(a.engine.getGameAttribute(\"Atoms\")[0|t]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AtomInfo[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"Atoms\")[0|t])),e.h.AtomCostDN=s,1e6>c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AtomCostDN)?Math.floor(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AtomCostDN)):a.engine.getGameAttribute(\"DNSM\").h.AtomCostDN)"
        }),
        new CostRuleBase(4, <CostRuleModel>{
            "key": "breeding_cost_rule:PetUpgCostREAL",
            "fact": "breeding_cost_rule",
            "branch": "PetUpgCostREAL",
            "inputs": [
                "t",
                "i",
                "s"
            ],
            "expression": "c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.PetUpgradeINFO[0|i][4+2*s|0])*(1+c.asNumber(a.engine.getGameAttribute(\"Breeding\")[2][0|i]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.PetUpgradeINFO[0|i][2*s+5|0]),c.asNumber(a.engine.getGameAttribute(\"Breeding\")[2][0|i]))"
        }),
        new CostRuleBase(5, <CostRuleModel>{
            "key": "bubba_cost_rule:UpgCost",
            "fact": "bubba_cost_rule",
            "branch": "UpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1/(1+m._customBlock_Minehead(\"BonusQTY\",5,0)/100)*(1/(1+m._customBlock_Bubbastuff(\"TotUpgBonus\",4,0)/100))*(1/(1+m._customBlock_Bubbastuff(\"TotUpgBonus\",18,0)/100))*(1/(1+m._customBlock_Summoning(\"EventShopOwned\",58,0)))*p._customBlock_MenagerieStuff(\"BubbaCheapener\",t,0)*(1/(1+m._customBlock_Bubbastuff(\"TotUpgBonus\",26,0)/100))*(1/(1+m._customBlock_Bubbastuff(\"CharismaBonus\",1,0)/100))*(Math.pow(t+1,2)*c.asNumber(a.engine.getGameAttribute(\"Bubba\")[1][0|t])+Math.pow(2.4+t/3.65,t)*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.BubbaUpg[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"Bubba\")[1][0|t])))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.BubbaUpg[0|t][1])"
        }),
        new CostRuleBase(6, <CostRuleModel>{
            "key": "cauldron_cost_rule:CauldronCosts",
            "fact": "cauldron_cost_rule",
            "branch": "CauldronCosts",
            "inputs": [
                "t",
                "i",
                "s"
            ],
            "expression": "1==n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[5].behaviors.getBehavior(\"ActorEvents_232\"),Aa)._GenINFO[17]?Math.round(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][11+s|0])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][4]),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[10][0|c.asNumber(i)]))):\"Liquid\"==(\"\"+h.string(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][5+s|0])).substring(0,Math.round((\"\"+h.string(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][5+s|0])).length-1))?c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][11+s|0])+Math.floor(c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i])/20):\"Bits\"==a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][5+s|0]?c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][11+s|0])*Math.pow(2,c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i]))*Math.max(.1,Math.pow(.75,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[62])))*Math.max(.9,1-.1*q._customBlock_AchieveStatus(108)):(14<i?(e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][11+s|0])*Math.pow(1.37-.28*c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i])/(60+c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i])),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i]))):(e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.AlchemyDescription[0|t][0|i][11+s|0])*Math.pow(1.35-.3*c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i])/(50+c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i])),c.asNumber(a.engine.getGameAttribute(\"CauldronInfo\")[0|t][0|i]))),e.h.CauldStatDN1=s,0==t?(e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)*Math.max(.05,1-c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.BubbleCostOr)/100)):1==t?(e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)*Math.max(.05,1-c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.BubbleCostGr)/100)):2==t?(e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)*Math.max(.05,1-c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.BubbleCostPu)/100)):(e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)*Math.max(.05,1-c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.BubbleCostYe)/100)),e.h.CauldStatDN1=s,e=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)*Math.max(.1,1-p._customBlock_CauldronStats(\"CauldronLvsBrewBonus\",t,2,0)/100)*Math.max(.05,1-(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.AlchBubbleCost)+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.BubbleCost))/100)*Math.max(.1,Math.pow(.75,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[62])))*Math.max(.9,1-.1*q._customBlock_AchieveStatus(108)),e.h.CauldStatDN1=s,1e9<c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)&&(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1=1e9),1>c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)&&(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1=1),Math.round(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CauldStatDN1)))"
        }),
        new CostRuleBase(7, <CostRuleModel>{
            "key": "caverns_shop_cost_rules:Cost_FountainUPG",
            "fact": "caverns_shop_cost_rules",
            "branch": "Cost_FountainUPG",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1==c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.HoleFountUPG[0|t][0|i][4])?(c.asNumber(a.engine.getGameAttribute(\"Holes\")[31][0|t][0|i])+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.HoleFountUPG[0|t][0|i][4]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.HoleFountUPG[0|t][0|i][5]),c.asNumber(a.engine.getGameAttribute(\"Holes\")[31][0|t][0|i])):c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.HoleFountUPG[0|t][0|i][4])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.HoleFountUPG[0|t][0|i][5]),c.asNumber(a.engine.getGameAttribute(\"Holes\")[31][0|t][0|i]))"
        }),
        new CostRuleBase(8, <CostRuleModel>{
            "key": "caverns_shop_cost_rules:Cglunko_upgCost",
            "fact": "caverns_shop_cost_rules",
            "branch": "Cglunko_upgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "(_=a.engine.getGameAttribute(\"DNSM\"),r=(Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.RandoListo2[14][0|t]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(630+t)]))+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(630+t)]))*(1/(1+m._customBlock_Holes2(\"Cglunko_upgBon\",7,0)/100)),_.h.Cglunko_upgCost=r,1==t%2&&(_=a.engine.getGameAttribute(\"DNSM\"),r=5*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.Cglunko_upgCost),_.h.Cglunko_upgCost=r),Math.round(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[604]))<m._customBlock_Holes(\"StudyBolaiaBonuses\",17,0)&&(_=a.engine.getGameAttribute(\"DNSM\"),r=.85*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.Cglunko_upgCost),_.h.Cglunko_upgCost=r),1e6>c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.Cglunko_upgCost)?Math.floor(Math.max(1,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.Cglunko_upgCost))):a.engine.getGameAttribute(\"DNSM\").h.Cglunko_upgCost)"
        }),
        new CostRuleBase(9, <CostRuleModel>{
            "key": "caverns_shop_cost_rules:Fount_MarbleizeCost",
            "fact": "caverns_shop_cost_rules",
            "branch": "Fount_MarbleizeCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "2<=t?25e4*Math.pow(2*(5+c.asNumber(a.engine.getGameAttribute(\"Holes\")[32][0|t][0|i])),c.asNumber(a.engine.getGameAttribute(\"Holes\")[32][0|t][0|i])):13==i?1500*Math.pow(10+5*c.asNumber(a.engine.getGameAttribute(\"Holes\")[32][0|t][0|i]),c.asNumber(a.engine.getGameAttribute(\"Holes\")[32][0|t][0|i])):500*Math.pow(5+c.asNumber(a.engine.getGameAttribute(\"Holes\")[32][0|t][0|i]),c.asNumber(a.engine.getGameAttribute(\"Holes\")[32][0|t][0|i]))"
        }),
        new CostRuleBase(10, <CostRuleModel>{
            "key": "clam_cost_rule:Clam_Cost",
            "fact": "clam_cost_rule",
            "branch": "Clam_Cost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1==i?c.asNumber(\"111111111\".split(\"\")[0|t]):9==t?1e5*Math.pow(10,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[464])):0==t?1/(1+m._customBlock_Thingies(\"ClamBonuses\",4,0)/100)*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",3,1)/100))*(1/(1+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[5][0|t])*m._customBlock_Thingies(\"ClamBonuses\",5,1)/100))*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",8,0)/100))*(Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Spelunky[29][0|t]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]))+(3*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]),2.5))):1/(1+m._customBlock_Thingies(\"ClamBonuses\",4,0)/100)*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",3,1)/100))*(1/(1+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[5][0|t])*m._customBlock_Thingies(\"ClamBonuses\",5,1)/100))*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",8,0)/100))*(m._customBlock_Thingies(\"Clam_PearlUpgReq\",t,0)/5*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Spelunky[29][0|t]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]))+(2*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]),1.5)))"
        }),
        new CostRuleBase(11, <CostRuleModel>{
            "key": "clamworks_cost_rules:Clam_Cost",
            "fact": "clamworks_cost_rules",
            "branch": "Clam_Cost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1==i?c.asNumber(\"111111111\".split(\"\")[0|t]):9==t?1e5*Math.pow(10,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[464])):0==t?1/(1+m._customBlock_Thingies(\"ClamBonuses\",4,0)/100)*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",3,1)/100))*(1/(1+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[5][0|t])*m._customBlock_Thingies(\"ClamBonuses\",5,1)/100))*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",8,0)/100))*(Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Spelunky[29][0|t]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]))+(3*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]),2.5))):1/(1+m._customBlock_Thingies(\"ClamBonuses\",4,0)/100)*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",3,1)/100))*(1/(1+c.asNumber(a.engine.getGameAttribute(\"Menagerie\")[5][0|t])*m._customBlock_Thingies(\"ClamBonuses\",5,1)/100))*(1/(1+m._customBlock_Thingies(\"ClamBonuses\",8,0)/100))*(m._customBlock_Thingies(\"Clam_PearlUpgReq\",t,0)/5*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Spelunky[29][0|t]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]))+(2*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)])+Math.pow(c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t+455)]),1.5)))"
        }),
        new CostRuleBase(12, <CostRuleModel>{
            "key": "clamworks_cost_rules:Clam_PearlUpgReq",
            "fact": "clamworks_cost_rules",
            "branch": "Clam_PearlUpgReq",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "20*Math.pow(10+3*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[464]),t-1)"
        }),
        new CostRuleBase(13, <CostRuleModel>{
            "key": "compass_cost_rule:CompassUpgCost",
            "fact": "compass_cost_rule",
            "branch": "CompassUpgCost",
            "inputs": [
                "i",
                "s"
            ],
            "expression": "a.engine.getGameAttribute(\"DNSM\").h.WWzCostRed=1,a.engine.getGameAttribute(\"DNSM\").h.WWzCostSurplus=0,45==i?(e=a.engine.getGameAttribute(\"DNSM\"),s=1+(m._customBlock_Windwalker(\"CompassBonus\",151,0)+(m._customBlock_Windwalker(\"CompassBonus\",152,0)+m._customBlock_Windwalker(\"CompassBonus\",153,0)))/100,e.h.WWzCostRed=s):43==i?(e=a.engine.getGameAttribute(\"DNSM\"),s=1+(m._customBlock_Windwalker(\"CompassBonus\",154,0)+m._customBlock_Windwalker(\"CompassBonus\",156,0))/100,e.h.WWzCostRed=s):48==i?(e=a.engine.getGameAttribute(\"DNSM\"),s=1+(m._customBlock_Windwalker(\"CompassBonus\",155,0)+(m._customBlock_Windwalker(\"CompassBonus\",157,0)+m._customBlock_Windwalker(\"CompassBonus\",158,0)))/100,e.h.WWzCostRed=s):57==i?(e=a.engine.getGameAttribute(\"DNSM\"),s=1+(m._customBlock_Windwalker(\"CompassBonus\",159,0)+(m._customBlock_Windwalker(\"CompassBonus\",160,0)+(m._customBlock_Windwalker(\"CompassBonus\",161,0)+m._customBlock_Windwalker(\"CompassBonus\",168,0))))/100,e.h.WWzCostRed=s):51==i?(e=a.engine.getGameAttribute(\"DNSM\"),s=1+(m._customBlock_Windwalker(\"CompassBonus\",162,0)+(m._customBlock_Windwalker(\"CompassBonus\",163,0)+(m._customBlock_Windwalker(\"CompassBonus\",164,0)+(m._customBlock_Windwalker(\"CompassBonus\",166,0)+m._customBlock_Windwalker(\"CompassBonus\",167,0)))))/100,e.h.WWzCostRed=s):54==i&&(e=a.engine.getGameAttribute(\"DNSM\"),s=1+(m._customBlock_Windwalker(\"CompassBonus\",165,0)+m._customBlock_Windwalker(\"CompassBonus\",169,0))/100,e.h.WWzCostRed=s),-1!=(\"\"+h.string(a.engine.getGameAttribute(\"CustomLists\").h.CompassUpg[0|i][10])).indexOf(\"Path\")&&(e=a.engine.getGameAttribute(\"DNSM\"),s=(Math.pow(3*c.asNumber(a.engine.getGameAttribute(\"Compass\")[0][0|i]),2)+12*c.asNumber(a.engine.getGameAttribute(\"Compass\")[0][0|i]))*Math.pow(1.1,c.asNumber(a.engine.getGameAttribute(\"Compass\")[0][0|i])),e.h.WWzCostSurplus=s),m._customBlock_Summoning(\"First3MC_CostRedux\",0,0)*m._customBlock_Summoning(\"AllMasterclassCostRedux\",0,0)*(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.WWzCostSurplus)+Math.max(t.getServerVarLoad(\"DustCost\"),6.2)*(1/(1+(m._customBlock_Windwalker(\"CompassBonus\",36,0)+m._customBlock_Windwalker(\"CompassBonus\",77,0))/100))*(1/Math.max(1,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.WWzCostRed)))*(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.CompassUpg[0|i][1])/2)*Math.max(1,Math.pow(3.69-a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[Math.round(105+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.CompassUpg[0|i][10]))].length/27,a.engine.getGameAttribute(\"CustomLists\").h.RANDOlist[Math.round(105+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.CompassUpg[0|i][10]))].indexOf(\"\"+i)))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.CompassUpg[0|i][2]),c.asNumber(a.engine.getGameAttribute(\"Compass\")[0][0|i])))"
        }),
        new CostRuleBase(14, <CostRuleModel>{
            "key": "coral_cost_rules:ReefCost",
            "fact": "coral_cost_rules",
            "branch": "ReefCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.CoralReef[0|t][2])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.CoralReef[0|t][3]),c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[13][0|t]))"
        }),
        new CostRuleBase(15, <CostRuleModel>{
            "key": "coral_cost_rules:CoralKidUpgCost",
            "fact": "coral_cost_rules",
            "branch": "CoralKidUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1==t?1e7*Math.pow(6,t)*Math.pow(1.25,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(427+t)])):6>t?1e7*Math.pow(6,t)*Math.pow(1.1,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(427+t)])):10==t||11==t?Math.pow(5+2*(t-6),t-6)*Math.pow(1.85,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t-6+616)])):Math.pow(7+2*(t-6),t-6)*Math.pow(1.13,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(t-6+616)]))"
        }),
        new CostRuleBase(16, <CostRuleModel>{
            "key": "dungeon_item_cost_rule:RngUpgCost",
            "fact": "dungeon_item_cost_rule",
            "branch": "RngUpgCost",
            "inputs": [
                "i"
            ],
            "expression": "Math.floor((1+.7*Math.pow(c.asNumber(a.engine.getGameAttribute(\"DungUpg\")[0][0|i]),1.5+.05*c.asNumber(a.engine.getGameAttribute(\"DungUpg\")[0][0|i])))*(1+(c.asNumber(a.engine.getGameAttribute(\"CustomMaps\").h.DungItems.h[\"\"+i][3])+1)*Math.pow(4,(c.asNumber(a.engine.getGameAttribute(\"CustomMaps\").h.DungItems.h[\"\"+i][3])+2.348)/2.348)))"
        }),
        new CostRuleBase(17, <CostRuleModel>{
            "key": "gem_cost_rule:GemCost",
            "fact": "gem_cost_rule",
            "branch": "GemCost",
            "inputs": [],
            "expression": "Math.round(c.asNumber(a.engine.getGameAttribute(\"GemItemsPurchased\")[0|c.asNumber(this._PurchaseInfoList[4])])*c.asNumber(this._PurchaseInfoList[7])+c.asNumber(this._PurchaseInfoList[3]))"
        }),
        new CostRuleBase(18, <CostRuleModel>{
            "key": "glimbo_cost_rule:Glimbo_Cost",
            "fact": "glimbo_cost_rule",
            "branch": "Glimbo_Cost",
            "inputs": [
                "i",
                "s"
            ],
            "expression": "1e9>(1+c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i])+1.5*c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[28][0|i]),c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i]))*Math.max(.1,1-25*m._customBlock_Summoning(\"EventShopOwned\",38,0)/100)?Math.floor(Math.max(1,(1+c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i])+1.5*c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[28][0|i]),c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i]))*Math.max(.1,1-25*m._customBlock_Summoning(\"EventShopOwned\",38,0)/100)*Math.max(.2,1-m._customBlock_Companions(57)/100))):(1+c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i])+1.5*c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[28][0|i]),c.asNumber(a.engine.getGameAttribute(\"Research\")[12][0|i]))*Math.max(.1,1-25*m._customBlock_Summoning(\"EventShopOwned\",38,0)/100)*Math.max(.01,1-m._customBlock_Companions(57)/100)"
        }),
        new CostRuleBase(19, <CostRuleModel>{
            "key": "jelly_cost_rule:UpgCost",
            "fact": "jelly_cost_rule",
            "branch": "UpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "a.engine.getGameAttribute(\"DNSM\").h.JellzUpgCostDN=1,0!=c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.JellyUPG[0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[44][0|t])][4])&&(i=a.engine.getGameAttribute(\"DNSM\"),s=c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.JellyUPG[0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[44][0|t])][4]),i.h.JellzUpgCostDN=s),0==t?0:Math.max(.1,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.JellzUpgCostDN))*(1+t/7)*(6+5*t+Math.pow(Math.max(0,t),2))*Math.pow(1.4+Math.max(0,t-3)/30,Math.max(0,t-4))*Math.pow(1.3,Math.max(0,t-20))*(1/(1+p._customBlock_JellyOperation(\"UpgradeQTY\",34,0)/100))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.JellyUPG[0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[44][0|t])][2]),c.asNumber(a.engine.getGameAttribute(\"Research\")[17][0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[44][0|t])]))"
        }),
        new CostRuleBase(20, <CostRuleModel>{
            "key": "market_cost_rule:MarketCostQTY",
            "fact": "market_cost_rule",
            "branch": "MarketCostQTY",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "e=a.engine.getGameAttribute(\"DNSM\"),_=Math.max(.001,1-m._customBlock_Thingies(\"EmperorBon\",2,0)/(m._customBlock_Thingies(\"EmperorBon\",2,0)+100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.MarketInfo[Math.round(i+8*t)][4])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.MarketInfo[Math.round(i+8*t)][5]),c.asNumber(a.engine.getGameAttribute(\"FarmUpg\")[Math.round(2+i+8*t)])),e.h.FarmiDNmcqty=_,0==t&&(e=a.engine.getGameAttribute(\"DNSM\"),_=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FarmiDNmcqty)*Math.max(.1,1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",34,0)/100)*Math.max(.1,1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",35,0)/100),e.h.FarmiDNmcqty=_),1==t&&(e=a.engine.getGameAttribute(\"DNSM\"),_=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FarmiDNmcqty)*Math.max(.1,1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",36,0)/100)*Math.max(.1,1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",37,0)/100),e.h.FarmiDNmcqty=_),1e8>c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FarmiDNmcqty)?Math.floor(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.FarmiDNmcqty)):a.engine.getGameAttribute(\"DNSM\").h.FarmiDNmcqty"
        }),
        new CostRuleBase(21, <CostRuleModel>{
            "key": "measurement_cost_rule:MeasurementCost",
            "fact": "measurement_cost_rule",
            "branch": "MeasurementCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1/(1+m._customBlock_Holes2(\"Fountain_BonTOT\",2,14)/100)*(250+50*c.asNumber(a.engine.getGameAttribute(\"Holes\")[22][0|t]))*Math.pow(1.6,t-6*Math.floor(t/10))*Math.pow(1.1,c.asNumber(a.engine.getGameAttribute(\"Holes\")[22][0|t]))"
        }),
        new CostRuleBase(22, <CostRuleModel>{
            "key": "minehead_cost_rule:UpgCost",
            "fact": "minehead_cost_rule",
            "branch": "UpgCost",
            "inputs": [
                "i",
                "s"
            ],
            "expression": "(5+i+Math.pow(Math.max(0,i-2),1.3))*Math.pow(2,Math.max(0,i-4))*Math.pow(Math.max(1,t.getServerVarLoad(\"A_MineCost\")),Math.max(0,i-9))*(1/(1+m._customBlock_Minehead(\"UpgradeQTY\",26,0)/100))*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",1,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",16,0))/100)*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.MineheadUPG[0|i][2]),c.asNumber(a.engine.getGameAttribute(\"Research\")[8][0|i]))"
        }),
        new CostRuleBase(23, <CostRuleModel>{
            "key": "minigame_cost_rules:HoopsUpgCost",
            "fact": "minigame_cost_rules",
            "branch": "HoopsUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "2==t?Math.floor(3+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(419+t)])/8):Math.floor(1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(419+t)])/20)"
        }),
        new CostRuleBase(24, <CostRuleModel>{
            "key": "minigame_cost_rules:DartsUpgCost",
            "fact": "minigame_cost_rules",
            "branch": "DartsUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1==t?Math.floor(3+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(435+t)])/.25):3==t?Math.floor(5+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(435+t)])/.05):Math.floor(2+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[Math.round(435+t)])/12)"
        }),
        new CostRuleBase(25, <CostRuleModel>{
            "key": "sneaking_cost_rule:JadeUpgCost",
            "fact": "sneaking_cost_rule",
            "branch": "JadeUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "s=a.engine.getGameAttribute(\"DNSM\"),r=1/Math.pow(1+m._customBlock_Ninja(\"NLbonuses\",0,0)/100,Math.floor(c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t])/100)),s.h.NjaDN3=r,16<t?31==t?Math.pow(10,55)*(1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100)))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):Math.pow(10,Math.floor(2*(t-15)))*(1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100)))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):8==t?1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100))*(1/(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.Y10)/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):0==t?Math.pow(10,45)*(1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100)))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):13==t?1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(1+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8])-1)/(1+m._customBlock_Ninja(\"NLbonuses\",18,0)/1500),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):1==t?1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(1+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8])-1)/(1+m._customBlock_Ninja(\"NLbonuses\",26,0)/1500),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):3==t?1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100))*(1/(1+m._customBlock_Ninja(\"NLbonuses\",24,0)/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):4==t?1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100))*(1/(1+m._customBlock_Ninja(\"NLbonuses\",25,0)/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3):1/(1+m._customBlock_Ninja(\"NinjaBonus\",11,-1)/100)/((1+m._customBlock_Ninja(\"NLbonuses\",1,0)/100)*(1+m._customBlock_Ninja(\"GemstoneBonus\",6,0)/100)*(1+k._customBlock_TalentCalc(430)/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][7])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.NinjaUpg[0|t][8]),c.asNumber(a.engine.getGameAttribute(\"Ninja\")[103][0|t]))*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.NjaDN3)"
        }),
        new CostRuleBase(26, <CostRuleModel>{
            "key": "spelunking_cost_rule:ShopUpgCost",
            "fact": "spelunking_cost_rule",
            "branch": "ShopUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "i=a.engine.getGameAttribute(\"PlayerDATABASE\"),r=\"\"+h.string(a.engine.getGameAttribute(\"GetPlayersUsernames\")[0]),_=_*(1/(1+u*Math.max(1,Math.min(2,1+Math.floor(c.asNumber(i.h[r].h.Lv0[19])/50)))/100))*(10+c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[5][0|t]))*Math.max(.1,1-(Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",6,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",27,0))+p._customBlock_JellyOperation(\"RoG_BonusQTY\",22,0))/100)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SpelunkUpg[0|t][1])*Math.pow(9.5,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SpelunkUpg[0|t][7]))*Math.pow(6.3,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SpelunkUpg[0|t][8])),e.h.SpelunkyDN=_,52<=t&&(e=a.engine.getGameAttribute(\"DNSM\"),_=1e7*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SpelunkyDN),e.h.SpelunkyDN=_),66<=t&&(e=a.engine.getGameAttribute(\"DNSM\"),_=1e9*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SpelunkyDN),e.h.SpelunkyDN=_),-1==a.engine.getGameAttribute(\"Spelunk\")[5][0|t]?a.engine.getGameAttribute(\"DNSM\").h.SpelunkyDN:.25*c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.SpelunkyDN)*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SpelunkUpg[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[5][0|t]))+(Math.pow(c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[5][0|t]),2)+5*c.asNumber(a.engine.getGameAttribute(\"Spelunk\")[5][0|t]))"
        }),
        new CostRuleBase(27, <CostRuleModel>{
            "key": "summoning_cost_rules:VaultUpgCost",
            "fact": "summoning_cost_rules",
            "branch": "VaultUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "33>t?Math.max(.001,1/(1+m._customBlock_Summoning(\"VaultUpgBonus\",13,0)/100)*(1/(1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[437])/100)))*Math.max(.1,1-m._customBlock_Companions(99)/100)*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",38,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",47,0))/100)*(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][1])+c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)]))):Math.max(.01,1/(1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[437])/100))*Math.max(.1,1-m._customBlock_Companions(99)/100)*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",38,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",47,0))/100)*Math.pow(1.1,Math.max(0,t-61))*(c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][1])+c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.UpgradeVault[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"UpgVault\")[Math.round(t)])))"
        }),
        new CostRuleBase(28, <CostRuleModel>{
            "key": "summoning_cost_rules:GrimoireUpgCost",
            "fact": "summoning_cost_rules",
            "branch": "GrimoireUpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "3*Math.pow(1.05,t)*m._customBlock_Summoning(\"First3MC_CostRedux\",0,0)*m._customBlock_Summoning(\"AllMasterclassCostRedux\",0,0)*(c.asNumber(a.engine.getGameAttribute(\"Grimoire\")[Math.round(t)])+(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.GrimoireUpg[0|t][1])+c.asNumber(a.engine.getGameAttribute(\"Grimoire\")[Math.round(t)]))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.GrimoireUpg[0|t][2])+.01,c.asNumber(a.engine.getGameAttribute(\"Grimoire\")[Math.round(t)])))"
        }),
        new CostRuleBase(29, <CostRuleModel>{
            "key": "summoning_cost_rules:UpgCost",
            "fact": "summoning_cost_rules",
            "branch": "UpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "1/(1+q._customBlock_getbonus2(1,595,-1)*Math.max(0,Math.floor(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.CalcTalentMAP.h[595])/100))/100)*(1/(1+m._customBlock_Summoning(\"SummUpgBonus\",49,0)/100))*(1/(1+p._customBlock_JellyOperation(\"RoG_BonusQTY\",27,0)/100))*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",9,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",34,0))/100)*(1/(1+m._customBlock_ArcaneType(\"ArcaneUpgBonus\",54,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[319])/100))*(1/(1+m._customBlock_Summoning(\"SummUpgBonus\",57,0)/100))*(1/(1+m._customBlock_Summoning(\"SummUpgBonus\",72,0)/100))*p._customBlock_MenagerieStuff(\"SumCostReduxMena\",t,0)*(1/(1+m._customBlock_Summoning(\"SummUpgBonus\",75,0)*Math.max(0,c.asNumber(n.__cast(a.engine.getGameAttribute(\"PixelHelperActor\")[24].behaviors.getBehavior(\"ActorEvents_623\"),za)._GenINFO[170]))/100))*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SummonUPG[0|t][4])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SummonUPG[0|t][5]),c.asNumber(a.engine.getGameAttribute(\"Summon\")[0][0|t]))"
        }),
        new CostRuleBase(30, <CostRuleModel>{
            "key": "summoning_cost_rules:OwlCost",
            "fact": "summoning_cost_rules",
            "branch": "OwlCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "0==t?1/(1+10*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[257])/100)*(1/(1+20*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[261])/100))*(1/(1+m._customBlock_Summoning(\"OwlMegafeather\",2,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[254])/100))*p._customBlock_MenagerieStuff(\"OrionCheapener\",t,0)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[0|t][1])*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[254+t|0])*Math.pow(Math.max(1.05,c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[0|t][2])-.025*m._customBlock_Summoning(\"OwlMegafeather\",8,0)),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[254+t|0])):1/(1+10*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[257])/100)*(1/(1+20*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[261])/100))*(1/(1+m._customBlock_Summoning(\"OwlMegafeather\",2,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[254])/100))*p._customBlock_MenagerieStuff(\"OrionCheapener\",t,0)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[0|t][1])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[0|t][2]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[254+t|0]))"
        }),
        new CostRuleBase(31, <CostRuleModel>{
            "key": "summoning_cost_rules:RooCost",
            "fact": "summoning_cost_rules",
            "branch": "RooCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "a.engine.getGameAttribute(\"DNSM\").h.RooDN1=1,0==t&&(i=a.engine.getGameAttribute(\"DNSM\"),_=1+c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[268]),i.h.RooDN1=_),i=a.engine.getGameAttribute(\"DNSM\"),_=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.RooDN1)*(1/(1+10*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[272])/100))*(1/(1+3*m._customBlock_Summoning(\"EventShopOwned\",52,0)))*(1/(1+15*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[300])/100))*(1/(1+5*m._customBlock_Summoning(\"RooMegafeather\",10,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[304])/100)),i.h.RooDN1=_,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.RooDN1)*(1/Math.max(1,m._customBlock_Summoning(\"RooRESETbon\",2,0)))*p._customBlock_MenagerieStuff(\"PoppyCheapener\",t,0)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[t+9|0][1])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[t+9|0][2]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[268+t|0]))"
        }),
        new CostRuleBase(32, <CostRuleModel>{
            "key": "summoning_cost_rules:RooCost_T",
            "fact": "summoning_cost_rules",
            "branch": "RooCost_T",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "a.engine.getGameAttribute(\"DNSM\").h.RooDN1=1,i=a.engine.getGameAttribute(\"DNSM\"),_=c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.RooDN1)*(1/(1+5*m._customBlock_Summoning(\"RooMegafeather\",10,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[304])/100)),i.h.RooDN1=_,c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[297+t|0])+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.RooDN1)*c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[t+21|0][1])*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Owlz[t+21|0][2]),c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[297+t|0]))"
        }),
        new CostRuleBase(33, <CostRuleModel>{
            "key": "sushi_cost_rule:UpgCost",
            "fact": "sushi_cost_rule",
            "branch": "UpgCost",
            "inputs": [
                "t",
                "i"
            ],
            "expression": "Math.max(.1,c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.Sushi7zUpgCostDN))*(5+t+Math.pow(Math.max(0,t-1),2))*Math.pow(1.5+Math.max(0,t-3)/16,Math.max(0,t-4))*Math.pow(1.3,Math.max(0,t-20))*(1/(1+m._customBlock_SushiStuff(\"UpgradeQTY\",36,0)/100))*Math.max(.1,1-Math.max(m._customBlock_SushiStuff(\"RoG_BonusQTY\",26,0),m._customBlock_SushiStuff(\"RoG_BonusQTY\",44,0))/100)*(1/(1+m._customBlock_SushiStuff(\"KnowledgeBonusTOT\",6,0)/100))*(1/(1+p._customBlock_JellyOperation(\"RoG_BonusQTY\",18,0)/100))*Math.pow(c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.SushiUPG[0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[32][0|t])][2]),c.asNumber(a.engine.getGameAttribute(\"Sushi\")[2][0|c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h.Research[32][0|t])]))"
        })    
]
}
