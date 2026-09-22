# RunCodeOfType

1.21 → 1.22. *1 changed.*

### `AllowUI`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return if save.MenuType2 == <b>108</b>
    <b>and save.PixelHelperActor[27].ActorEvents_741._GenINFO[221] == 1</b>
    <b>or save.MenuType2 ==</b> 70
    or Holes(&quot;PreventUI&quot;, 0, 0) == 1
    or save.MenuType2 == 59
    or save.MenuType2 == 35
    or save.MenuType2 == 63
    or save.MenuType2 == 87
    or save.MenuType2 == 97
    and save.PixelHelperActor[27].ActorEvents_741._GenINFO[28] == 1
    or save.MenuType2 == 82
    and save.PixelHelperActor[26].ActorEvents_713._GenINFO[49] == -1
    or save.PixelHelperActor[23].ActorEvents_577._GenINFO[135] &gt; 0
    or save.PixelHelperActor[23].ActorEvents_577._GenINFO[57] == 1
    or save.PixelHelperActor[9].ActorEvents_498._GenINFO[10] == 1
    or save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1
    or save.PixelHelperActor[22].ActorEvents_548._GenINFO[10] != -1
    or save.PixelHelperActor[22].ActorEvents_548._GenINFO[90] != 0 then &quot;no&quot; else &quot;yes&quot;
</pre>

</details>
