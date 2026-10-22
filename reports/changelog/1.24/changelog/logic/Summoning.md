# Summoning

1.23b → 1.24. *1 added, 1 changed.*

**New rules (1):** `VaultUpgMaxLV_most`

### `VaultUpgMaxLV`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
bon_u_value = <b>Summoning(&quot;VaultUpgMaxLV_most&quot;, t, 0) +</b> max(0, min(10, 10 * save.BundlesReceived.bon_u))
UpgradeVault_entry = CustomLists.UpgradeVault[floor(t)][4]
if str(t) in CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade]:
    return if CustomLists.Research[29 = MineheadGlimboTradeVaultRaiseBoosted][CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade].indexOf(str(t))] == 1
        then round(
            UpgradeVault_entry + bon_u_value
            + (1 + (ResearchStuff(&quot;Grid_Bonus&quot;, 169, 1) + Summoning(&quot;EventShopOwned&quot;, 40, 0))) * save.Research[12][CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade].indexOf(str(t))]
        )
        else round(
            UpgradeVault_entry + bon_u_value
            + save.Research[12][CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade].indexOf(str(t))]
        )
elif UpgradeVault_entry &gt;= 2:
    return round(UpgradeVault_entry + bon_u_value)
else:
    return <b>round(</b>UpgradeVault_entry <b>+ Summoning(&quot;VaultUpgMaxLV_most&quot;, t, 0))</b>
</pre>

</details>
