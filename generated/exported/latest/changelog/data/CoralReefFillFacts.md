# Coral Reef Fill Facts — Worlds/7

1.22 → 1.23. *added whole, 4 rows.*

| | What | Was | Is now |
| --- | --- | --- | --- |
| **new** | **0:{** | | |
| | Mark | -- | { |
| | Expression | -- | Math.round(m._customBlock_Thingies("GrindTimeDaily",0,0)) |
| | Curve | -- | {"kind": "add", "per": 10, "base": 0, "every": 0, "x1": 0, "x2": 0, "… |
| **new** | **1:{** | | |
| | Mark | -- | { |
| | Expression | -- | c.asNumber(a.engine.getGameAttribute("Spelunk")[13][1]) |
| | Per level | -- | 1 |
| | Curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| **new** | **4:}** | | |
| | Mark | -- | } |
| | Expression | -- | Math.ceil(c.asNumber(a.engine.getGameAttribute("Spelunk")[13][4])/4) |
| | Curve | -- | {"kind": "ceil", "per": 1, "base": 0, "every": 4, "x1": 0, "x2": 0, "… |
| **new** | **4:{** | | |
| | Mark | -- | { |
| | Expression | -- | 3*c.asNumber(a.engine.getGameAttribute("Spelunk")[13][4]) |
| | Per level | -- | 3 |
| | Curve | -- | {"kind": "add", "per": 3, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
