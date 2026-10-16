# Event Box Drop — Events

1.22 → 1.23. *added whole, 1 rows.*

| | What | Was | Is now |
| --- | --- | --- | --- |
| **new** | **drop** | | |
| | Item | -- | Quest109 |
| | Item from | -- | Event_BoxDrop |
| | Place | -- | ActorEvents_1._event_KILL |
| | Gates | -- | 1) -1==c.getCurrentSceneName().indexOf("Tutorial") · 2) 20>a.engine.g… |
| | One in | -- | Math.max(3,3+Math.round(2*Math.floor(c.asNumber(a.engine.getGameAttri… |
| | One in at least | -- | 3 |
| | One in base | -- | 3 |
| | One in steps | -- | [{"times": 2, "perLevels": 25}, {"times": 20, "perLevels": 300}] |
| | Level above | -- | 12 |
| | Caps 1 | -- | {"slot": 29, "below": 50} |
| | On drop 29 | -- | 1 |
| | At cap | -- | {"slot": 29, "at": 50, "raises": {"325": 1}} |
| | Tokens | -- | [{"item": "Quest111", "unless": "D.contains(a.engine.getGameAttribute… |
