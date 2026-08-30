# PostOfficeINFO

1.20b → 1.20c. *1 changed.*

### `AvailablePoints`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.PostOffInfoDN1 = 0
- for s in range(len(save.PostOfficeInfo[3])):
-     cache.DNSM.PostOffInfoDN1 += save.PostOfficeInfo[3][s][0]
- save.CurrenciesOwned.DeliveryBoxMisc = cache.DNSM.AlchVials.BoxPoints + save.OptionsListAccount[131]
+ for index in range(len(save.PostOfficeInfo[3])):
+     e = cache.DNSM
+     e.PostOffInfoDN1 = cache.DNSM.PostOffInfoDN1 + save.PostOfficeInfo[3][index][0]
+ e = save.CurrenciesOwned
+ e.DeliveryBoxMisc = cache.DNSM.AlchVials.BoxPoints + save.OptionsListAccount[131]
  return round(
      save.CurrenciesOwned.DeliveryBoxComplete
      + save.CurrenciesOwned.DeliveryBoxStreak
      + (
          save.OptionsListAccount[347]
          + save.CurrenciesOwned.DeliveryBoxMisc
      ) - cache.DNSM.PostOffInfoDN1
  )
```
