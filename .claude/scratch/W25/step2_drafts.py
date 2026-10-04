"""Draft step 2 of W25's move: the editors' calculator templates on GameCalculator.

Each draft is the live template with its Common.js calculator markup replaced
by {{GameCalculator}} fields, one gtc-container a block; everything else on the
template stays as it is. The live text is read fresh and every replaced piece
must occur exactly once. Drafts land in .claude/scratch/W25/drafts/; nothing is
written to the wiki.

    python .claude/scratch/W25/step2_drafts.py

It also drafts the four cauldron articles: their settings box becomes page
fields (decision 18) and the cauldDiv wrapper Common.js keyed on goes.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

OUT = Path(__file__).resolve().parent / "drafts"


def given(name: str, fallback: str = "0") -> str:
    """A parameter that may be passed empty (TalentTable/row passes every one)."""
    return "{{#if:{{{" + name + "|}}}|{{{" + name + "}}}|" + fallback + "}}"


GREEN = "color:#358510;font-weight:bold;"


def swap(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise SystemExit(f"not exactly once: {old[:80]}")
    return text.replace(old, new, 1)


def talent(live: str) -> str:
    def result(form: str, a: str, b: str) -> str:
        zero = "<span style='" + GREEN + "'>0</span>"
        field = ("{{GameCalculator|type=plain|style=" + GREEN + "|formula=round({{lc:{{{" + form + "}}}}}(lvl, "
                 + given(a) + ", " + given(b) + "), 3)|default=0}}")
        return "{{#if:{{{" + form + "|}}}|{{#ifeq:{{{" + form + "}}}|_|" + zero + "|" + field + "}}|" + zero + "}}"
    text = swap(live, "<div class='skillDiv GenericChild' data-x1='{{{x1}}}' data-x2='{{{x2}}}' data-y1='{{{y1}}}' "
                "data-y2='{{{y2}}}' data-func1='{{{form1}}}' data-func2='{{{form2}}}' data-max='9999'>",
                "<div class='GenericChild gtc-container'>")
    text = swap(text, "|(Table 1)|<span class='result1' style = 'color:#358510;font-weight:bold;'></span>}}",
                "|(Table 1)|" + result("form1", "x1", "x2") + "}}")
    text = swap(text, "|(Table 2)|<span class='result2' style ='color:#358510;font-weight:bold;'></span>}}",
                "|(Table 2)|" + result("form2", "y1", "y2") + "}}")
    return swap(text, "[[File:{{{name}}}.png]] <span class='valInput'></span>",
                "[[File:{{{name}}}.png]] ({{GameCalculator|id=lvl|placeholder=Level|size=6|min=0|max=9999}})")


def family_bonus(live: str) -> str:
    tier = "{{#switch:{{{tier|1}}}|1=9|2=29|3=69|4=129|0}}"
    first = "{{#expr:" + tier + " + 1}}"
    text = swap(live, "<div class='familyBonusDiv bonusDiv' data-x1='{{{x1}}}' data-x2='{{{x2}}}' data-func='{{{form}}}' "
                "data-tier='{{#switch:{{{tier|1}}}|1=9|2=29|3=69|4=129|0}}'>", "<div class='bonusDiv gtc-container'>")
    text = swap(text, "<span class='valInput1'></span>",
                "{{GameCalculator|id=cls|placeholder=Class Level|size=8|min=" + first + "}}")
    text = swap(text, "<span class='valInput2'></span>",
                "{{GameCalculator|id=tal|placeholder=Talent Level|size=8|min=" + first + "}}")
    result = ("{{GameCalculator|class=result|type=plain|style=" + GREEN + "|decimals=2|formula=max({{lc:{{{form}}}}}"
              "(coalesce(cls - " + tier + ", 0), {{{x1}}}, {{{x2}}}) * coalesce(1 + decay(tal, 40, 100) / 100, 1), 0)|default=0}}")
    return swap(text, "|(Table 1)|<span class='result' style = 'color:#358510;font-weight:bold;'></span>}}",
                "|(Table 1)|" + result + "}}")


def guild_bonus(live: str) -> str:
    text = swap(live, '<div class="bonusDiv guildBonusDiv" data-x1="{{{X1}}}" data-x2="{{{X2}}}" data-basec="{{{baseC}}}" '
                'data-incc="{{{incC}}}" data-func="{{{form}}}" data-max="{{{mlvl}}}">', '<div class="bonusDiv gtc-container">')
    # ] is replaced before {: an expanded field ends in its category link, whose ]]
    # a later replacement of ] would break.
    text = swap(text, "{{#vardefine:t1|{{#replace:{{{bonus}}}|{|<span class='result1'></span>}}}}",
                "{{#vardefine:t1|{{#replace:{{{bonus}}}|]|{{GameCalculator|class=result2|type=plain|formula=10 + lvl|default=0}}}}}}")
    text = swap(text, "{{#vardefine:t2|{{#replace:{{#var:t1}}|]|<span class='result2'></span>}}}}",
                "{{#vardefine:t2|{{#replace:{{#var:t1}}|{|{{GameCalculator|class=result1|type=plain|format=game"
                "|formula={{lc:{{{form}}}}}(lvl, {{{X1}}}, {{{X2}}})|default=0}}}}}}")
    text = swap(text, '[[File:{{{name}}}.png|50px]] <span class="valInput"></span>',
                "[[File:{{{name}}}.png|50px]] ({{GameCalculator|id=lvl|placeholder=Level|size=6|min=0|max={{{mlvl}}}}})")
    return swap(text, 'Level up cost: <span class="cost"></span> Cost to get to level: <span class="tcost"></span>',
                "Level up cost: {{GameCalculator|type=plain|format=full|formula={{{baseC}}} + lvl * {{{incC}}}|default={{{baseC}}}}}"
                " Cost to get to level: {{GameCalculator|type=plain|format=full|formula=guildtotal({{{baseC}}}, lvl, {{{incC}}})}}")


def prayer(live: str) -> str:
    text = swap(live, "<div class=\"prayerDiv GenericChild\" data-bonus='{{{var1}}}' data-curse='{{{var2}}}' data-mult='{{{mult}}}' "
                "data-id='{{{id}}}' data-name='{{{name}}}' data-max='{{{max|200}}}'>", '<div class="GenericChild gtc-container">')
    text = swap(text, "|(num1)|<span class='result1'></span>}}",
                "|(num1)|{{GameCalculator|type=plain|formula={{{var1}}} + ({{{var1}}} * (lvl - 1)) / 10|default={{{var1}}}}}}}")
    text = swap(text, "|(num2)|<span class='result2'></span>}}",
                "|(num2)|{{GameCalculator|type=plain|formula={{{var2}}} + ({{{var2}}} * (lvl - 1)) / 10|default={{{var2}}}}}}}")
    text = swap(text, "[[File:{{{name}}}.png]] <span class='valInput'></span>",
                "[[File:{{{name}}}.png]] {{GameCalculator|id=lvl|placeholder=Level|size=6|min=1|max={{{max|200}}}}}")
    royal = "{{#ifeq:{{{name}}}|The Royal Sampler|1|0}}"
    return swap(text, "<span class='result3'></span>",
                "{{GameCalculator|type=plain|format=full|formula=prayercost(lvl, {{{mult}}}, {{{id}}}, " + royal + ")|default=0}}")


def stamp_data(live: str) -> str:
    x = "{{{x1}}}, {{{x2}}}"
    i4, off = "{{{i4}}}", "{{{offset|0}}}"
    level_two_way = ("{{GameCalculator|id=lvl|placeholder=Level|size=6|min=0|step=1|formula={{#ifeq:{{{ftype}}}|decayMulti|"
                     "decaymultilevel|decaylevel}}(pct, " + x + ")}}")
    percent = ('<span class="tooltip" style="border-bottom: 0;">{{GameCalculator|id=pct|placeholder=%|size=5|min=0|max=100|step=0.01'
               "|formula=round(decaypct(lvl, " + x + '), 2)}} %<span style="min-width: 100px;">Percent from Maximum Bonus '
               "(<strong>Max Bonus: {{#ifeq:{{{ftype}}}|decayMulti|{{#expr:{{{x1}}} + 1 round 3}}|{{#expr:{{{x1}}} round 3}}}}"
               "</strong>)</span></span>")
    exalt = ('<span class="tooltip" style="border-bottom: 0;">{{GameCalculator|id=exalt|placeholder=Exalt|size=6|min=2|step=0.01}} x'
             '<span style="min-width: 150px;">Exalt Bonus</span></span>')
    text = swap(live, '<div class="bonusDiv stampDiv" data-x1="{{{x1}}}" data-x2="{{{x2}}}" data-i4="{{{i4}}}" data-i6="{{{i6}}}" '
                'data-i7="{{{i7}}}" data-i8="{{{i8}}}" data-i9="{{{i9}}}" data-func="{{{ftype}}}" data-offset="{{{offset|0}}}">',
                '<div class="bonusDiv gtc-container">')
    text = swap(text, '[[File:{{PAGENAME}}.png|36px]]<br><span class="valInput"></span>',
                "[[File:{{PAGENAME}}.png|36px]]<br>{{#switch:{{{ftype}}}|decay|decayMulti=" + level_two_way + " " + percent
                + "|#default={{GameCalculator|id=lvl|placeholder=Level|size=6|min=0|step=1}}}}<br>" + exalt)
    text = swap(text, '|{}|<span class="resultB"></span>}}',
                "|{}|{{GameCalculator|class=resultB|type=plain|formula=round({{lc:{{{ftype}}}}}(lvl, " + x
                + ") * coalesce(exalt, 1), 3)|default=0}}}}")
    text = swap(text, '<span class="resultC"></span>',
                "{{GameCalculator|type=plain|format=coins|formula=floor(stampgold(lvl, " + i4 + ", {{{i8}}}, {{{i9}}}))|default=0}}")
    return swap(text, '<span class="resultM"></span><span class="resultN"></span>',
                "{{GameCalculator|class=resultM|type=plain|format=full|formula=ifequal(lvl % " + i4 + ", " + off
                + ", floor(stampmaterial(lvl, " + i4 + ", {{{i6}}}, {{{i7}}})), 0/0)|default=0}}"
                "{{GameCalculator|class=resultM|type=plain|format=full|formula=ifequal(lvl % " + i4 + ", " + off + ", 0/0, ifless(lvl, "
                + off + ", " + off + " - lvl, " + i4 + " - ((lvl + " + off + ") % " + i4
                + ")))|suffix=&nbsp;Upgrades left before you need to increase the max level with}}")


def farm_upgrade(live: str) -> str:
    first = "{{#ifeq:{{{marketType|}}}|First|1|0}}"
    crop = ("{{#ifeq:{{{marketType}}}|Night|[[File:FarmCropBean.png|32px|link=]]|{{GameCalculator|type=plain|format=picture"
            "|picture=FarmCrop$1.png|picture-size=32|formula=crop(lvl, {{{cropId}}}, {{{cropIdIncrement}}}, " + first
            + ")|default=[[File:FarmCrop{{{cropId|0}}}.png|32px|link=]]}}}}")
    text = swap(live, '<div class="farmMarketDiv GenericChild" data-markettype="{{{marketType|Normal}}}" data-cropid="{{{cropId}}}" '
                'data-cropidincrement="{{{cropIdIncrement}}}" data-cost="{{{cost}}}" data-costexponent="{{{costExponent}}}" '
                'data-bonusperlvl="{{{bonusPerLvl}}}" data-max="{{{max|500}}}">', '<div class="GenericChild gtc-container">')
    text = swap(text, '|{|<span class="result1" style = "color:#358510;font-weight:bold;"></span>}}',
                "|{|{{GameCalculator|type=plain|style=" + GREEN + "|formula=round({{{bonusPerLvl}}} * lvl, 2)|default=0}}}}")
    text = swap(text, '<p><span class="valInput"></span></p>',
                "<p>{{GameCalculator|id=lvl|placeholder=Level|size=6|min=0|max={{{max|500}}}}}</p>")
    text = swap(text, '<span class="result2" style = "color:#358510;font-weight:bold;"></span>',
                "{{GameCalculator|type=plain|format=full|style=" + GREEN
                + "|formula=floor({{{cost}}} * pow({{{costExponent}}}, lvl - 1))|default=0}}")
    return swap(text, '<span class="imgContainer">[[File:FarmCrop{{#ifeq:{{{marketType}}}|Night|Bean|{{{cropId|0}}}}}.png|32px|link=]]</span>',
                '<span class="imgContainer">' + crop + "</span>")


def bubble(live: str) -> str:
    x = "{{{x1}}}, {{{x2}}}"
    func = "{{{func}}}"
    pct_kind = "{{#switch:" + func + "|decay|decayMulti|addDECAY=1|0}}"
    level_from = ("{{#switch:" + func + "|decay=decaylevel(pct, " + x + ")|decayMulti=decaymultilevel(pct, " + x
                  + ")|addDECAY=adddecaylevel(pct, {{{x1}}})}}")
    pct_from = "{{#ifeq:" + func + "|addDECAY|round(adddecaypct(lvl, {{{x1}}}), 2)|round(decaypct(lvl, " + x + "), 2)}}"
    most = ("{{#switch:" + func + "|decayMulti={{#expr:{{{x1}}} + 1 round 3}}|addDECAY={{#expr:{{{x1}}} * 100000 round 3}}"
            "|#default={{#expr:{{{x1}}} round 3}}}}")
    level = ("{{#ifeq:" + pct_kind + "|1|{{GameCalculator|id=lvl|placeholder=Level|size=6|min=0|formula=" + level_from + "}} "
             '<span class="tooltip" style="border-bottom: 0;">{{GameCalculator|id=pct|placeholder=%|size=5|min=0|max=100|step=0.01'
             "|formula=" + pct_from + '}} %<span style="min-width: 100px;">Percent from Maximum Bonus (<strong>Max Bonus: '
             + most + "</strong>)</span></span>|{{GameCalculator|id=lvl|placeholder=Level|size=6|min=0}}}}")
    settings = ", ".join("coalesce(" + name + ", 0)" for name in
                         ("cauldredux", "costbubble", "costvial", "bargain", "multclass", "shopbargain", "riftmastery", "smrt"))

    def cost(i: int) -> str:
        return ("bubblecost(lvl, {{#explode:{{{baseCost}}}|,|" + str(i) + "}}, {{#explode:{{{matType}}}|,|" + str(i)
                + "}}, {{{number}}}, " + settings + ")")
    mat1 = "{{GameCalculator|id=mat1|type=plain|format=game|formula=" + cost(0) + "|default=0}}"
    atoms = ("{{GameCalculator|type=plain|format=game|NaN-text=N/A|formula=ifequal({{#explode:{{{matType}}}|,|0}}, 0, "
             "atomcost(mat1, {{{number}}}), 0/0)|default=0}}")
    mat2 = "{{#if:{{#explode:{{{baseCost}}}|,|1}}|{{GameCalculator|type=plain|format=game|formula=" + cost(1) + "|default=0}}}}"
    bonus = ("{{GameCalculator|type=plain|style=font-weight: bold|formula=round({{lc:" + func + "}}(lvl, " + x
             + ") * coalesce(prisma, 1), 3)|default=0}}")
    text = swap(live, '<div class="bubbleDiv GenericChild" data-number="{{{number}}}" data-basecost="{{{baseCost}}}" '
                'data-mattype="{{{matType}}}" data-x1="{{{x1}}}" data-x2="{{{x2}}}" data-func="{{{func}}}">',
                '<div class="bubbleDiv GenericChild gtc-container">')
    text = swap(text, "|{|<span class=\"bonusOut\" style='font-weight: bold'></span>}}", "|{|" + bonus + "}}")
    text = swap(text, 'Lv. <span class="valInput"></span>', "Lv. " + level)
    text = swap(text, ' x<span class="material1"></span>', " x" + mat1)
    text = swap(text, ' x<span class="atoms"></span>', " x" + atoms)
    return swap(text, ' x<span class="material2"></span>', " x" + mat2)


DRAFTS = {
    "Template:Talent": talent,
    "Template:FamilyBonus": family_bonus,
    "Template:Guildbonus": guild_bonus,
    "Template:Prayer": prayer,
    "Template:Stampdata": stamp_data,
    "Template:FarmUpg": farm_upgrade,
    "Template:Bubble": bubble,
}


def _call_end(text: str, start: int) -> int:
    """Where the {{...}} call starting at `start` ends; {{{parameters}}} are skipped whole."""
    depth, at = 0, start
    while at < len(text):
        if text.startswith("{{{", at) and not text.startswith("{{{{", at):
            at = text.index("}}}", at) + 3
        elif text.startswith("{{", at):
            depth, at = depth + 1, at + 2
        elif text.startswith("}}", at):
            depth, at = depth - 1, at + 2
            if depth == 0:
                return at
        else:
            at += 1
    raise SystemExit("an unbalanced call")


def _arguments(body: str) -> list[str]:
    """A call's arguments, split at the pipes outside nested calls and links."""
    parts: list[str] = []
    depth, current, at = 0, "", 0
    while at < len(body):
        pair = body[at:at + 2]
        if pair in ("{{", "[["):
            depth, current, at = depth + 1, current + pair, at + 2
        elif pair in ("}}", "]]"):
            depth, current, at = depth - 1, current + pair, at + 2
        elif body[at] == "|" and depth == 0:
            parts.append(current)
            current, at = "", at + 1
        else:
            current, at = current + body[at], at + 1
    return [*parts, current]


def lua_replace(text: str) -> str:
    """Every {{#replace:}} that inserts a GameCalculator field, as Module:String's replace.

    ParserFunctions caps #replace at 1,000 characters, and a field's markup is
    long: Cookin Roadkill's four marks passed it. Lua has no cap; plain=true
    keeps a formula's % literal. A named argument is trimmed, so a space the
    old replacement added after the field is kept as &nbsp; (the statues' "@Base
    Health" has none of its own).
    """
    out, at = "", 0
    while (start := text.find("{{#replace:", at)) >= 0:
        end = _call_end(text, start)
        call = text[start:end]
        args = _arguments(call[len("{{#replace:"):-2])
        if len(args) == 3 and "{{GameCalculator" in args[2]:
            source, mark, field = args
            call = ("{{#invoke:String|replace|source=" + source + "|pattern=" + mark.rstrip(" ")
                    + "|replace=" + field + "|plain=true}}")
        out, at = out + text[at:start] + call, end
    return out + text[at:]


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    OUT.mkdir(exist_ok=True)
    revisions = wiki.revisions(list(DRAFTS))
    for title, make in DRAFTS.items():
        live = (wiki.read(title) or "").replace("\r\n", "\n")
        base = revisions[title]
        name = title.replace(":", "_")
        (OUT / f"{name}.live-{base.revid}.wiki").write_text(live, encoding="utf-8", newline="\n")
        (OUT / f"{name}.wiki").write_text(lua_replace(make(live)), encoding="utf-8", newline="\n")
        print(title, base.revid, base.user)




#: A cauldron page's settings box: each Common.js hook and the page field it becomes.
CAULDRON_FIELDS = {
    '<div class="cauldCostReduxLvlInput"></div>': "{{GameCalculator|id=cauldredux|placeholder=Level|min=0}}",
    '<div class="bubbleCostBubbleInput"></div>': "{{GameCalculator|id=costbubble|placeholder=Level|min=0}}",
    '<div class="bubbleCostVialInput"></div>': "{{GameCalculator|id=costvial|placeholder=Level|min=0}}",
    '<div class="bubbleBargainInput"></div>': "{{GameCalculator|id=bargain|placeholder=Level|min=0}}",
    '<div class="bubbleMultClassInput"></div>': "{{GameCalculator|id=multclass|placeholder=Level|min=0}}",
    '<div class="shopBargainInput"></div>': "{{GameCalculator|id=shopbargain|placeholder=Level|min=0}}",
    '<div class="riftVialMasteryInput"></div>': "{{GameCalculator|id=riftmastery|placeholder=Lvl 13 Vials|min=0}}",
    '<div class="smrtBubbleInput"></div>': "{{GameCalculator|id=smrt|type=checkbox}}",
    '<div class="prismaBonusInput"></div>': "{{GameCalculator|id=prisma|placeholder=Prisma Bonus|min=2|step=0.01}}",
}
CAULDRONS = ["Alchemy/Power Cauldron", "Alchemy/Quicc Cauldron", "Alchemy/High-IQ Cauldron", "Alchemy/Kazam Cauldron"]


def cauldron(live: str) -> str:
    """A cauldron article with its settings box as page fields, and no cauldDiv for Common.js."""
    text = swap(live, '<div class="cauldDiv">', "<div>")
    # Each cauldron lists the settings its bubbles read; a row may be absent, never doubled.
    for old, new in CAULDRON_FIELDS.items():
        if text.count(old) > 1:
            raise SystemExit(f"twice: {old}")
        text = text.replace(old, new)
    if "Input\"></div>" in text:
        raise SystemExit("a settings hook with no page field")
    return text


def cauldrons() -> None:
    wiki = Wiki(DEFAULT_API)
    revisions = wiki.revisions(CAULDRONS)
    for title in CAULDRONS:
        live = (wiki.read(title) or "").replace("\r\n", "\n")
        name = title.replace("/", "_").replace(" ", "_")
        (OUT / f"{name}.live-{revisions[title].revid}.wiki").write_text(live, encoding="utf-8", newline="\n")
        (OUT / f"{name}.wiki").write_text(cauldron(live), encoding="utf-8", newline="\n")
        print(title, revisions[title].revid, revisions[title].user)


if __name__ == "__main__":
    main()
    cauldrons()
