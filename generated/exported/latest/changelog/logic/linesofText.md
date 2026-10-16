# linesofText

1.22 → 1.23. *1 changed.*

### `linesofText`

- **Retuned** `Engine.engine n = [] i.gameAttributes.dummyActor  ->  save.dummyActor`
- **Retuned** `Engine.engine.gameAttributes.DummyList3  ->  save.DummyList3`
- **Retuned** `Engine.engine.gameAttributes.DummyText2  ->  save.DummyText2, in 8 places`
- **Retuned** `Engine.engine.gameAttributes.DummyList  ->  save.DummyList`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber4  ->  save.DummyNumber4`
- **Removed** `i = Engine.engine i.gameAttributes.DummyText2 =`
- **Added** `=, in 4 places`
- **Removed** `n.gameAttributes.DummyText2 =, in 2 places`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber3  ->  save.DummyNumber3`
- **Removed** `i = Engine.engine, in 3 places`
- **Retuned** `i.gameAttributes.DummyText3  ->  save.DummyText3`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber2  ->  save.DummyNumber2`
- **Removed** `n = Engine.engine n.gameAttributes.DummyNumber3 =`
- **Removed** `n = Engine.engine n.gameAttributes.DummyNumber2 =`
- **Removed** `n.gameAttributes.DummyNumber4 =`
- **Removed** `Engine.engine n =`
- **Retuned** `i.gameAttributes.DummyNumber  ->  save.DummyNumber`
- **Retuned** `n.gameAttributes.DummyText2  ->  save.DummyText2, in 8 places`

<details><summary>the whole rule</summary>

<pre>
<s>i = Engine.engine</s>
n = []
<i>save.dummyActor</i> = n
<i>save.DummyList3</i> = t
<i>save.DummyText2</i> = &quot;&quot;
<i>save.DummyList</i> = e.split(&quot;temp&quot;)
<i>save.DummyNumber4</i> = 0
if Language() &gt;= 3:
    for index in range(len(e)):
        if save.DummyList3[3].getTextWidth(save.DummyText2 + e.charAt(index)) / Engine.SCALE &lt; save.DummyList3[0]:
            if &quot;@&quot; == e.charAt(index):
                save.dummyActor.push(save.DummyText2)
                <i>save.DummyText2</i> = &quot;&quot;
            else:
                <s>i = Engine.engine</s>
                <s>i.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> e.charAt(index)
                if index + 1 == len(e):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            <i>save.DummyText2</i> = &quot;&quot;
            n = Engine.engine
            <s>n.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> e.charAt(index)
            if index + 1 == len(e):
                save.dummyActor.push(save.DummyText2)
else:
    for r in range(len(save.DummyList)):
        <i>save.DummyNumber3</i> = r<s>i = Engine.engine</s>
        n = str(save.DummyList[floor(save.DummyNumber3 + save.DummyNumber4)])
        <i>save.DummyText3</i> = n
        <i>save.DummyNumber2</i> = 0
        if save.DummyList3[3].getTextWidth(save.DummyText3) / Engine.SCALE &gt; save.DummyList3[0]:
            r = 0
            while r &lt; (floor(save.DummyList3[3].getTextWidth(save.DummyText3) / Engine.SCALE / save.DummyList3[0]) + 1):
… 17 unchanged lines
                                ) + &quot;-&quot;
                            )
                        )
                        <b>save.DummyNumber3 += 1</b>
                        <b>save.DummyNumber2 += i</b>
                        n = Engine.engine
                        <s>n.gameAttributes.DummyNumber3 = save.DummyNumber3 + 1</s>
                        <s>n = Engine.engine</s>
                        <s>n.gameAttributes.DummyNumber2 = save.DummyNumber2 + i</s>
                        <s>n = Engine.engine</s>
                        <s>n.gameAttributes.DummyNumber4 =</s>save.DummyNumber4 +<b>=</b> 1
                        break
                    if i == round(len(save.DummyText3) - save.DummyNumber2) - 1:
                        save.DummyList[floor(save.DummyNumber3)] = save.DummyText3.substring(floor(save.DummyNumber2), floor(save.DummyNumber2 + i))
    for r in range(len(save.DummyList)):
        if save.DummyList3[3].getTextWidth(save.DummyText2) / Engine.SCALE &lt; save.DummyList3[0] + 6:
            <s>i = Engine.engine</s>
            n = floor(
                (
                    save.DummyList3[0] + 6
                    - save.DummyList3[3].getTextWidth(save.DummyText2) / Engine.SCALE
                ) / 6.6
            )
            <i>save.DummyNumber</i> = n
            if &quot;@&quot; == save.DummyList[r]:
                save.dummyActor.push(save.DummyText2)
                <i>save.DummyText2</i> = &quot;&quot;
            else:
                if save.DummyList3[3].getTextWidth(save.DummyText2) / Engine.SCALE + save.DummyList3[3].getTextWidth(str(save.DummyList[r])) / Engine.SCALE &lt; save.DummyList3[0] + 10:
                    n = Engine.engine
                    <s>n.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (save.DummyList[r] + &quot;temp&quot;)
                else:
                    save.dummyActor.push(save.DummyText2)
                    <i>save.DummyText2</i> = &quot;&quot;
                    n = Engine.engine
                    <i>save.DummyText2</i> = str(save.DummyList3[2]) + save.DummyText2 + save.DummyList[r] + &quot;temp&quot;
                if r + 1 == len(save.DummyList):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            <i>save.DummyText2</i> = &quot;&quot;
            n = Engine.engine
            <i>save.DummyText2</i> = str(save.DummyList3[2]) + save.DummyText2 + save.DummyList[r] + &quot;temp&quot;
            if r + 1 == len(save.DummyList):
                save.dummyActor.push(save.DummyText2)
return save.dummyActor
</pre>

</details>
