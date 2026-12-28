# -*- coding: utf-8 -*-
"""关键宝箱清单的中文化。

宝箱一栏来自攻略站的「アイテム」表格，原文形如
    ①小人の霊薬、②ユニオンプラム(毒ガス)、③5000 OTH
一个条目里混着：圈数字序号、物品名、括号里的机关说明、数量标记、货币。

译名优先取 han_item_cn.ITEM_CN（用户提供的汉化版合成表），
其余取 equipment.json（武器 / 防具 / 饰品）与 enemy_cn.ITEM_CN（原直译）。
两处都没有的物品名保持日文原样，未核对过的名字不凭印象翻译。
括号里的机关说明（爆炸 / 毒气 / 箭矢等）是取宝箱的条件，不是物品名，
和语义无关的固定词，这里给出中文。
"""
import re

import enemy_cn as _ecn

# 攻略站图表里的异写（站点笔误）→ 装备表里的正式写法
ALIAS = {
    "スブリームクラウン": "スプリームクラウン",       # 至尊王冠（雷扎德之塔）
    "光剣クラウナソス": "光剣クラウソナス",           # 光剑克劳索纳斯（雷扎德之塔）
}

# 括号里的是「开这个宝箱要踩的机关」，不是物品的一部分
TRAPS = {
    "爆発": "爆炸", "爆": "爆炸", "爆弾": "炸弹",
    "混乱ガス": "混乱气体", "混乱": "混乱",
    "凍結ガス": "冻结气体", "毒ガス": "毒气",
    "矢": "箭矢", "毒矢": "毒箭",
    "敵": "敌人", "敵出現": "出现敌人",
    "待合所": "候车室", "民家": "民宅",
}

# 奉龙殿的【日食】【陽光】…是「区域名」小标题：后面的宝箱都在这个区域里，不是物品
AREAS = {
    "日食": "日食", "陽光": "阳光", "毒霧": "毒雾", "輪光": "轮光",
    "彩雲": "彩云", "裏月": "背月", "紅炎": "红炎", "陽月": "日月",
    "城内": "城内", "地下": "地下",
}

# 序号：圈数字是「第几个宝箱」的编号
_CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚"


def _name_cn(name):
    """物品名 → 中文；没有译名时返回空串（调用方保留日文原样）。"""
    return _ecn.item_cn(ALIAS.get(name, name))


# 备注型括号：括号里是一句取物说明而不是机关名，物品名照翻，括号里的句子保持日文原样
NOTE_TRAPS = {
    "宿屋右の民家の老女から。直ぐ話しかけないと奥へ消える":
        "宿屋右边民家的老妇处。要立刻搭话，否则她会走进里屋",
    "Chapter6以降": "第 6 章之后",
}


# 整条是位置标注或取宝箱走法的记录：原文 → 译文。
# 走法说明是攻略站原文的直译，里面的封印石名用封印石页的中文写法。
NOTES = {
    "[水鏡の前(Chapter6以降)]": "【水镜之前（第 6 章之后）】",
    # 丧失之森
    "…セーブのあるエリアの左上に宝箱がある。左上へ光弾を発射すると見えないオブジェクトに当たるので転移を利用する。":
        "…记录点所在区域的左上角有宝箱。朝左上发射光弹会打到看不见的物体，利用传送过去拿。",
    # 王家地下道
    "…壊れた橋の左側の真下。":
        "…坏掉的那座桥左侧的正下方。",
    "…終盤、高い壁が阻む右へ進める場所があるが、敵シンボルの晶石を移動して踏み台にする。":
        "…后半段有一处高墙挡住了往右的路，把敌人符号的结晶移过去当垫脚石。",
    # 迪邦城地下
    "…宝箱を空けてフタの上に結晶を乗せるとジャンプして届く。":
        "…把宝箱打开，在箱盖上放一个结晶，跳上去就能拿到。",
    "…2つ目の赤オブジェクトを踏み台にする。先に破壊しないこと。":
        "…把第二个红色物体当垫脚石。不要提前打坏它。",
    # 塞尔德贝鲁克山岳遗迹
    "…2体の敵を結晶にして足場にする。":
        "…把两个敌人变成结晶，当立足点。",
    "…階段が無い状態で絶壁の壁を壊す。":
        "…在没有楼梯的状态下打峭壁的墙。",
    "…地球儀を高いところから落下させて亀裂の入った足場を壊す。":
        "…让地球仪从高处落下，砸坏有裂缝的落脚点。",
    "…ボス戦前のエリア。右上に地球儀があるので転移する。":
        "…在 Boss 战前的区域。右上方有地球仪，传送到那里。",
    # 斯鲁斯火山洞窟
    "…ジャンプすると崩れる橋から落下。上記概要の画像を参照。":
        "…从一跳就会塌的桥上掉下去。位置见攻略站概述里的图片。",
    # 昏暗妄执之馆
    "…左下に光子を撃ち、ジャンプした状態で浮遊型と転移する。続いて中央の人型と転移する。あとは中央に転移した浮遊型を右に転移させてジャンプする。":
        "…朝左下方发射光子，在跳跃中传送到浮游型敌人上。接着传送到中央的人型敌人上。之后把已移到中央的浮游型敌人再往右传送，然后跳过去。",
    # 龙之坟场
    "…エリア左側の飛行型シンボルを持ってきた後、2つの飛行型シンボルを利用して登る。":
        "…把区域左侧的飞行型敌人带过来之后，借助两个飞行型敌人跳上去。",
    # 精灵之森
    "…ボスを倒すまで取れない。ボス戦後はこのマップのエルフ敵シンボルが浮遊型シンボルになる。)":
        "…打倒 Boss 之前拿不到。Boss 战后这张地图上的精灵敌人符号会变成浮游型。",
    # 世界树
    "…【光呪の加護】を所持し、青ピラーを光子で破壊する。":
        "…持有「光咒之加护」，用光子破坏蓝色柱子。",
    "…【光跳の加護】を所持し、崖の左側から光子を右下に撃つと飛行型シンボルと転移できる。":
        "…持有「光跳之加护」，从悬崖左侧朝右下方发射光子，就能传送到飞行型敌人上。",
    "…【重き黒錨の戒】を所持し、青ピラーを破壊せずに左端まで進み、台座の封印石を交換して気流に乗る。":
        "…持有「沉重黑锚之戒」，不破坏蓝色柱子一直走到最左端，和台座上的封印石交换后乘上气流。",
    "…【光跳の加護】を所持し、光子を右上に撃つと浮遊型シンボルと転移できる。":
        "…持有「光跳之加护」，朝右上方发射光子，就能传送到浮游型敌人上。",
    "…【無力な綿帽子の戒】を所持し、落下速度を低下させたまま落ちる。封印石は殻にしまう。":
        "…持有「无力棉帽之戒」，在降低下落速度的状态下跳下去。封印石要收回壳里。",
    # 炽天使之门（原文的括号没有闭合，是站点笔误）
    "…ユグドラシルの【光跳の加護か、 SG第二層の【多光跳の加護】を所持した状態で晶石を打つ。":
        "…持有世界树的「光跳之加护」或炽天使之门第二层的「多光跳之加护」，再去打击晶石。",
}


def _is_note(text):
    """整条是取宝箱的走法说明，不是物品清单。"""
    t = text.strip()
    return t.startswith("…") or t.startswith("[") or "。" in t


def _tokenize(s):
    """把一条宝箱记录切成 [(序号或空, 片段, 片段后面的分隔符)]。

    括号里的顿号、斜杠不切。圈数字是「第几个宝箱」的编号，属于它后面那一项。
    分隔符（顿号、斜杠、中点）是原文的写法，只记录在它前面那一项上，拼接时原样放回；
    「、②」这种顿号加序号的组合，顿号属于前一项，序号属于后一项。
    """
    parts, buf, depth, mark = [], "", 0, ""
    for ch in s:
        if ch in "(（":
            depth += 1
        elif ch in ")）" and depth > 0:
            depth -= 1
        if depth == 0 and ch in "、/・":
            if buf.strip():
                parts.append((mark, buf, ch))
                mark = ""
            buf = ""
        elif depth == 0 and ch in _CIRCLED:
            if buf.strip():
                parts.append((mark, buf, ""))
            mark = ch
            buf = ""
        else:
            buf += ch
    if buf.strip():
        parts.append((mark, buf, ""))
    return parts


def _split_tail(t):
    """剥离片段尾部的 (机关) 与 ※备注，返回 (物品主体, 中文尾部)。"""
    tail = ""
    while True:
        m = re.search(r"\s*(\([^()]*\)|※\d+)\s*$", t)
        if not m:
            break
        tok = m.group(1)
        inner = tok[1:-1].strip()
        cn = TRAPS.get(inner) or NOTE_TRAPS.get(inner) or inner
        tail = (("（%s）" % cn) if tok.startswith("(") else " " + tok) + tail
        t = t[:m.start()].strip()
    return t, tail


def _convert(chunk):
    """翻译一个片段（一个物品 + 可选的机关括号 / 数量 / 备注）；返回 (中文, 是否命中)。"""
    t = chunk.strip()
    if not t:
        return "", True
    # 【城内】这类地点前缀：有对应中文就换成中文，否则原样保留
    pre = ""
    pm = re.match(r"^(【[^】]*】)\s*(.*)$", t)
    if pm:
        pre, t = "【%s】" % AREAS.get(pm.group(1)[1:-1], pm.group(1)[1:-1]), pm.group(2).strip()
    t, tail = _split_tail(t)
    num = ""
    nm = re.match(r"^([" + _CIRCLED + r"]+)\s*(.*)$", t)
    if nm:
        num, t = nm.group(1), nm.group(2).strip()
    mult = ""
    mm = re.match(r"^(.*?)\s*(×\d+)$", t)
    if mm:
        t, mult = mm.group(1).strip(), mm.group(2)
    # 序号后紧跟金额（㉗80000 OTH）：源数据里序号和数字之间没有空格
    if re.match(r"^\d[\d,]* OTH$", t):
        return pre + num + t + mult + tail, True
    # 整条只是区域小标题（【日食】）：后面没有物品，不算未翻译
    if not t and pre:
        return pre, True
    cn = _name_cn(t)
    if not cn:
        return pre + num + t + mult + tail, False
    return pre + num + cn + mult + tail, True


def chest_cn(s):
    """把一条宝箱记录转成中文。返回 (中文串, 未翻译的片段列表)。

    物品名有译名就换、没有就保留日文，所以一条里可能中日混排；
    未翻译的片段会记在第二个返回值里，预检据此统计覆盖率。
    分隔符与序号保持原文的写法，只替换物品名和机关说明。
    """
    # 「…」开头的整句是取宝箱的走法说明，译文写在 NOTES 里；
    # 没有对照译文的说明保留日文原样，并计入未翻译，预检会报出来。
    if s.strip() in NOTES:
        return NOTES[s.strip()], []
    if s.strip().startswith("…"):
        return s, [s.strip()]
    if s.strip() in NOTES:
        return NOTES[s.strip()], []
    out, miss = [], []
    for mark, chunk, sep in _tokenize(s):
        text, ok = _convert(chunk)
        out.append(mark + (" " if mark and text else "") + text + sep.replace("・", "·"))
        if not ok:
            miss.append(chunk.strip())
    return "".join(out).strip("、/・ "), miss


if __name__ == "__main__":
    import io
    import json
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(io.open(os.path.normpath(os.path.join(
        here, "..", "app", "src", "main", "assets", "data", "dungeons.json")), encoding="utf-8"))
    total = hit = 0
    left = {}
    for d in data["dungeons"]:
        for c in d.get("chests", []):
            cn, miss = chest_cn(c)
            total += 1
            if not miss:
                hit += 1
            for m in miss:
                left[m] = left.get(m, 0) + 1
    print("宝箱 %d 条：整条有中文 %d 条；未翻译片段 %d 种" % (total, hit, len(left)))
    for m, n in sorted(left.items(), key=lambda x: -x[1]):
        print("  %s ×%d" % (m, n))
