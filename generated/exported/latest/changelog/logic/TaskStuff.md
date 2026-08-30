# TaskStuff

1.20b → 1.20c. *1 changed.*

### `UnlockPtsOwned`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (TaskStuff("UnlockPtsFORMULA", 1, "0") > save.Tasks[4][0]):
+ if TaskStuff("UnlockPtsFORMULA", 1, "0") > save.Tasks[4][0]:
      return 0
- for t in range(150):
+ for index in range(150):
      cache.DNSM.taskppNum2 = -10
-     cache.DNSM.taskppNum = 10 * (t + 1)
+     cache.DNSM.taskppNum = 10 * (index + 1)
      if TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum, "0") > save.Tasks[4][0]:
-         for s in range(10):
-             if !(TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum - (s + 1), "0") > save.Tasks[4][0]):
-                 cache.DNSM.taskppNum2 = cache.DNSM.taskppNum - (s + 1)
+         for index2 in range(10):
+             if not (TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum - (index2 + 1), "0") > save.Tasks[4][0]):
+                 cache.DNSM.taskppNum2 = cache.DNSM.taskppNum - (index2 + 1)
                  break
-     if (cache.DNSM.taskppNum2 > -1):
+     if cache.DNSM.taskppNum2 > -1:
          break
  return cache.DNSM.taskppNum2
```
