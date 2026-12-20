# Cost Rule — Plumbing/Rules

1.26 → 1.27. *5 changed.*

| | What | Was | Is now |
| --- | --- | --- | --- |
|  | **arcade_cost_rule:ArcadeCost** | | |
| | Inputs 1 | t | i |
| | Expression | …cadeUpg")[0\|t]?2:100==a.engine.getGameAttribute("ArcadeUpg")[0\|t]?5:… | …cadeUpg")[0\|i]?2:100==a.engine.getGameAttribute("ArcadeUpg")[0\|i]?5:… |
|  | **compass_cost_rule:CompassUpgCost** | | |
| | Inputs | -- | -- |
| | Expression | …rplus=0,45==t?(e=a.engine.getGameAttribute("DNSM"),i=1+(m._customBlo… | …rplus=0,45==i?(e=a.engine.getGameAttribute("DNSM"),s=1+(m._customBlo… |
|  | **dungeon_item_cost_rule:RngUpgCost** | | |
| | Inputs 1 | t | i |
| | Expression | …gUpg")[0][0\|t]),1.5+.05*c.asNumber(a.engine.getGameAttribute("DungUp… | …gUpg")[0][0\|i]),1.5+.05*c.asNumber(a.engine.getGameAttribute("DungUp… |
|  | **glimbo_cost_rule:Glimbo_Cost** | | |
| | Inputs | -- | -- |
| | Expression | …rch")[12][0\|t])+1.5*c.asNumber(a.engine.getGameAttribute("Research")… | …rch")[12][0\|i])+1.5*c.asNumber(a.engine.getGameAttribute("Research")… |
|  | **minehead_cost_rule:UpgCost** | | |
| | Inputs | -- | -- |
| | Expression | (5+t+Math.pow(Math.max(0,t-2),1.3))*Math.pow(2,Math.max(0,t-4))*Math.… | (5+i+Math.pow(Math.max(0,i-2),1.3))*Math.pow(2,Math.max(0,i-4))*Math.… |
