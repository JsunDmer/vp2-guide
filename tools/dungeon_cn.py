# -*- coding: utf-8 -*-
"""迷宫页的中文化：Boss 名、攻略要点里的日文名、敌人弱点。

译名不新造，全部取自项目里已有的表：
  * Boss / 敌人名 → enemy_cn.ENEMY_CN（敌人图鉴用的同一套直译）
  * 封印石名      → sealstones.json（封印石页显示的中文）
少数只当 Boss 出现、敌人图鉴里没有的名字（乌尔、狗头人王等）补在 BOSS_EXTRA，
英文名对照 Valkyrie Profile Wiki，口径与敌人名一致：直译参考。
"""
import io
import json
import os
import re

import enemy_cn as _ecn

# 只作为 Boss 出现、敌人译名表里没有的名字（含攻略站图表里的简写）
BOSS_EXTRA = {
    "ウル": "乌尔",                 # Ull（复访丧失之森／王家地下道时的 Boss）
    "コボルトキング": "狗头人王",    # Kobold King（复访苍枯之森）
    "ギガントワスプ": "巨型胡蜂",    # Gigantic Wasp（复访图尔根矿山）
    "ワイバーン": "飞龙",           # Wyvern（塞尔德贝鲁克山岳遗迹）
    "エヴォルヴ": "进化体",         # Evolve（斯鲁斯火山洞窟；敌表里只有 エヴォルヴ(1)/(2)）
    "フラ": "芙拉",                 # Fra（炽天使之门第三层）
    "エントランス": "入口",
}

# 攻略要点里写成日文的封印石 / 英灵名 → 项目里已有的中文写法
TIP_MAP = {
    "「セレス」": "「塞蕾斯」",
    "「手枷の戒」": "「手枷之戒」",
    "「毒針の加護」": "「毒针之加护」",
    "「早鐘の加护」": "「早钟之加护」",   # 原文是日文汉字夹简体字的混写
    "「足枷の戒」": "「足枷之戒」",
    "「業炎の理」": "「业炎之理」",
    "「魂を削る鉤の戒」": "「削魂钩之戒」",
}

# 弱点列的元素名（与敌人页的属性配色对应）
ELEMENTS = {"炎": "火", "氷": "冰", "雷": "雷", "土": "土", "聖": "圣", "闇": "暗"}


def boss_cn(name):
    """单个 Boss 名 → 中文；没有译名时原样返回（预检会报出来）。"""
    name = name.strip()
    if name in BOSS_EXTRA:
        return BOSS_EXTRA[name]
    return _ecn.enemy_cn(name) or name


_LAYER = re.compile(r"^((?:第[一二三四五六七八九十]+层|エントランス)：)(.+)$")


def boss_line(line):
    """整行 Boss：「第四层：ホムンクルス・レザード、レザード・ヴァレス / …」逐段替换。

    「エントランス」是站点图表里的日文（炽天使之门的入口层），和「第 N 层」一样是层名前缀。
    """
    out = []
    for part in re.split(r"\s*([/、])\s*", line):
        if part in ("/", "、"):
            out.append(" / " if part == "/" else "、")
            continue
        part = part.strip()
        m = _LAYER.match(part)
        if m:
            prefix = "入口" if m.group(1).startswith("エントランス") else m.group(1)[:-1]
            out.append(prefix + "：" + boss_cn(m.group(2)))
        else:
            out.append(boss_cn(part))
    return "".join(out)


def tip_cn(text):
    """攻略要点里的日文名换成已有的中文写法。"""
    for a, b in TIP_MAP.items():
        text = text.replace(a, b)
    # 复访 Boss 这种「Boss：ウル（」形式的名字也走同一张表
    return re.sub(r"(Boss：)([^\s（(、]+)", lambda m: m.group(1) + boss_cn(m.group(2)), text)


def weak_cn(weak):
    """弱点列：「氷 / 雷土 / 聖闇」→「冰 / 雷土 / 圣暗」。"""
    out = weak
    for a, b in ELEMENTS.items():
        out = out.replace(a, b)
    return out


_STONES = None


def stone_cn(jp):
    """封印石日文名 → 封印石页显示的中文名；没有时返回空串。"""
    global _STONES
    if _STONES is None:
        here = os.path.dirname(os.path.abspath(__file__))
        data = json.load(io.open(os.path.normpath(os.path.join(
            here, "..", "app", "src", "main", "assets", "data", "sealstones.json")), encoding="utf-8"))
        _STONES = {s["jp"]: s["cn"] for s in data["stones"]}
    return _STONES.get(jp, "")
