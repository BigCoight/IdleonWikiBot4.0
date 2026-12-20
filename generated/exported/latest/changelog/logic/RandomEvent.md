# RandomEvent

1.26 → 1.27. *1 changed.*

### `PlayerSwapBG`

- **Added** a branch for `cache.DNSM.RandomEventqDN == 3`: `return 15`
  <br>`return 15`
- **Added** a branch for `cache.DNSM.RandomEventqDN == 25`: `return 16`
  <br>`return 16`
- **Added** a branch for `cache.DNSM.RandomEventqDN == 33`: `return 17`
  <br>`return 17`
- **Added** a branch for `cache.DNSM.RandomEventqDN == 34`: `return 17`
  <br>`return 17`
- **Added** a branch for `cache.DNSM.RandomEventqDN == 35`: `return 18`
  <br>`return 18`
- **Added** a branch for `cache.DNSM.RandomEventqDN == 44`: `return 19`
  <br>`return 19`
- **Added** a branch for `cache.DNSM.RandomEventqDN == 45`: `return 20`
  <br>`return 20`

<details><summary>the whole rule</summary>

<pre>
… 35 unchanged lines
    return 3
elif cache.DNSM.RandomEventqDN in (8, 9, 15, 38):
    return 9
<b>elif cache.DNSM.RandomEventqDN == 3:</b>
    <b>return 15</b>
<b>elif cache.DNSM.RandomEventqDN == 25:</b>
    <b>return 16</b>
<b>elif cache.DNSM.RandomEventqDN == 33</b>
    <b>or cache.DNSM.RandomEventqDN == 34:</b>
    <b>return 17</b>
<b>elif cache.DNSM.RandomEventqDN == 35:</b>
    <b>return 18</b>
<b>elif cache.DNSM.RandomEventqDN == 44:</b>
    <b>return 19</b>
<b>elif cache.DNSM.RandomEventqDN == 45:</b>
    <b>return 20</b>
else:
    return 0
</pre>

</details>
