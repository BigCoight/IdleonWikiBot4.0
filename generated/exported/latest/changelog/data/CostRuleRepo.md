# Cost Rule — Plumbing/Rules

1.25 → 1.26. *9 changed.*

| | What | Was | Is now |
| --- | --- | --- | --- |
|  | **armory_cost_rule:ArmoryUpgCost** | | |
| | Expression | …(""+t))/5))*q._customBlock_JellyOperation("RoG_BonusQTY",11,0)+Math.… | …(""+t))/5))*p._customBlock_JellyOperation("RoG_BonusQTY",11,0)+Math.… |
|  | **bubba_cost_rule:UpgCost** | | |
| | Expression | …ed",58,0)))*q._customBlock_MenagerieStuff("BubbaCheapener",t,0)*(1/(… | …ed",58,0)))*p._customBlock_MenagerieStuff("BubbaCheapener",t,0)*(1/(… |
|  | **cauldron_cost_rule:CauldronCosts** | | |
| | Expression | …vents_232"),Ea)._GenINFO[17]?Math.round(c.asNumber(a.engine.getGameA… | …vents_232"),Aa)._GenINFO[17]?Math.round(c.asNumber(a.engine.getGameA… |
|  | **jelly_cost_rule:UpgCost** | | |
| | Expression | …-20))*(1/(1+q._customBlock_JellyOperation("UpgradeQTY",34,0)/100))*M… | …-20))*(1/(1+p._customBlock_JellyOperation("UpgradeQTY",34,0)/100))*M… |
|  | **spelunking_cost_rule:ShopUpgCost** | | |
| | Expression | …QTY",27,0))+q._customBlock_JellyOperation("RoG_BonusQTY",22,0))/100)… | …QTY",27,0))+p._customBlock_JellyOperation("RoG_BonusQTY",22,0))/100)… |
|  | **summoning_cost_rules:UpgCost** | | |
| | Expression | 1/(1+p._customBlock_getbonus2(1,595,-1)*Math.max(0,Math.floor(c.asNum… | 1/(1+q._customBlock_getbonus2(1,595,-1)*Math.max(0,Math.floor(c.asNum… |
|  | **summoning_cost_rules:OwlCost** | | |
| | Expression | …254])/100))*q._customBlock_MenagerieStuff("OrionCheapener",t,0)*c.as… | …254])/100))*p._customBlock_MenagerieStuff("OrionCheapener",t,0)*c.as… |
|  | **summoning_cost_rules:RooCost** | | |
| | Expression | …bon",2,0)))*q._customBlock_MenagerieStuff("PoppyCheapener",t,0)*c.as… | …bon",2,0)))*p._customBlock_MenagerieStuff("PoppyCheapener",t,0)*c.as… |
|  | **sushi_cost_rule:UpgCost** | | |
| | Expression | …100))*(1/(1+q._customBlock_JellyOperation("RoG_BonusQTY",18,0)/100))… | …100))*(1/(1+p._customBlock_JellyOperation("RoG_BonusQTY",18,0)/100))… |
