# DialogueETC

1.22 → 1.23. *1 changed.*

### `DialogueETC`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>save.dummyActor</i> = []
save.dummyActor.push(e)
<i>save.DummyText</i> = t
<i>save.DummyText2</i> = &quot;&quot;
<i>save.DummyList2</i> = save.DummyText.split(&quot;temp&quot;)
if Language() &gt;= 2:
    if Language() == 2:
        for index in range(len(save.DummyList2)):
            if getFont(616).getTextWidth(str(save.DummyText2) + save.DummyList2[index]) / Engine.SCALE &lt; 220:
                if &quot;@&quot; == save.DummyList2[index]:
                    save.dummyActor.push(save.DummyText2)
                    <i>save.DummyText2</i> = &quot;&quot;
                else:
                    <s>s = Engine.engine</s>
                    <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (save.DummyList2[index] + &quot;index&quot;)
                    if index + 1 == len(save.DummyList2):
                        save.dummyActor.push(save.DummyText2)
            else:
                save.dummyActor.push(save.DummyText2)
                <i>save.DummyText2</i> = &quot;&quot;
                s = Engine.engine
                <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (save.DummyList2[index] + &quot;index&quot;)
                if index + 1 == len(save.DummyList2):
                    save.dummyActor.push(save.DummyText2)
    else:
        for index2 in range(len(save.DummyText)):
            if LANGUAGEfont().getTextWidth(save.DummyText2 + save.DummyText.charAt(index2)) / Engine.SCALE &lt; 220:
                if &quot;@&quot; == save.DummyText.charAt(index2):
                    save.dummyActor.push(save.DummyText2)
                    <i>save.DummyText2</i> = &quot;&quot;
                else:
                    <s>s = Engine.engine</s>
                    <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> save.DummyText.charAt(index2)
                    if index2 + 1 == len(save.DummyText):
                        save.dummyActor.push(save.DummyText2)
            else:
                save.dummyActor.push(save.DummyText2)
                <i>save.DummyText2</i> = &quot;&quot;
                s = Engine.engine
                <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> save.DummyText.charAt(index2)
                if index2 + 1 == len(save.DummyText):
                    save.dummyActor.push(save.DummyText2)
else:
    for index3 in range(len(save.DummyList2)):
        <i>if</i> getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE <s>DummyList2_entry = str(save.DummyList2[index3])</s>
        <s>if DummyText2_value</s>&lt; 216:
            <i>save.DummyNumber4</i> = floor(
                (
                    216
                    - <i>getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE</i>
                ) / 6.6
            )
            if &quot;@&quot; == save.DummyList2[index3]:
                save.dummyActor.push(save.DummyText2)
                <i>save.DummyText2</i> = &quot;&quot;
            else:
                if <i>getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE</i> + getFont(75).getTextWidth(<i>str(save.DummyList2[index3])</i>) / Engine.SCALE &lt; 220:
                    s = Engine.engine
                    <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (save.DummyList2[index3] + &quot;index3&quot;)
                elif <i>getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE</i> + getFont(75).getTextWidth(<i>str(save.DummyList2[index3]).substring</i>(0, floor(save.DummyNumber4))) / Engine.SCALE &lt; 216
                    and len(<i>str(save.DummyList2[index3])</i>) &gt; 8
                    and save.DummyNumber4 &gt; 4
                    and len(<i>str(save.DummyList2[index3])</i>) - save.DummyNumber4 &gt; 3:
                    <s>s = Engine.engine</s>
                    <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (
                        <i>str(save.DummyList2[index3]).substring</i>(0, floor(save.DummyNumber4)) + &quot;-&quot;
                    )
                    save.dummyActor.push(save.DummyText2)
                    <i>save.DummyText2</i> = &quot;&quot;
                    s = Engine.engine
                    <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (
                        <i>str(save.DummyList2[index3]).substring</i>(floor(save.DummyNumber4), len(<i>str(save.DummyList2[index3])</i>)) + &quot;index3&quot;
                    )
                else:
                    save.dummyActor.push(save.DummyText2)
                    <i>save.DummyText2</i> = &quot;&quot;
                    s = Engine.engine
                    <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (save.DummyList2[index3] + &quot;index3&quot;)
                if index3 + 1 == len(save.DummyList2):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            <i>save.DummyText2</i> = &quot;&quot;
            s = Engine.engine
            <s>s.gameAttributes.DummyText2 =</s>save.DummyText2 +<b>=</b> (save.DummyList2[index3] + &quot;index3&quot;)
            if index3 + 1 == len(save.DummyList2):
                save.dummyActor.push(save.DummyText2)
<i>save.DummyList3</i> = []<s>s = Engine.engine</s>
<s>Engine.engine.gameAttributes.DummyList3 = r</s>
save.DummyList3.push(i)
save.DummyList3.push(
    n
    - (16 * (len(save.dummyActor) - 2) + 50 + 10)
)
if &quot;KillDialogueOnClick&quot; == save.DummyText3:
    <i>save.DummyPixelType</i> = 6.03
else:
    <i>save.DummyPixelType</i> = 6.02
createRecycledActor(
    getActorType(38),
    save.DummyList3[0],
    save.DummyList3[1], 0
)
return &quot;done&quot;
</pre>

</details>
