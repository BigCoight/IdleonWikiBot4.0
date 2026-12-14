# RiftStuff

1.25 → 1.26. *1 changed.*

### `mobHP`

- **Added** `* pow(10, 3 * max(0, min(1, save.Rift[0] - 64)))`
- **Added** `* pow(4.5, max(0, save.Rift[0] - 64))`

<details><summary>the whole rule</summary>

<pre>
return 5000000
    <b>* pow(10, 3 * max(0, min(1, save.Rift[0] - 64)))</b>
    * pow(
        1.11
        + 0.02 * min(1, save.Rift[0] / 10)
        + (0.08 * min(1, max(0, save.Rift[0] - 10) / 20) + 0.18 * min(1, max(0, save.Rift[0] - 20) / 23)), save.Rift[0]
    )
    <b>* pow(4.5, max(0, save.Rift[0] - 64))</b>
</pre>

</details>
