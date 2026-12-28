# -*- coding: utf-8 -*-
"""从天幻网 VP2 专题的武器快照（tools/raw/ffsky/weapon_1~5.htm）解析「攻击回数 / 决之技」两列。

用途：武器卡片与物品详情上标出「决之技 可 / 不可」（能放决之技的武器才有 ○）。
快照里每把武器是一个 <h3>日文名 | 英文名</h3> + 一张表，表里有「攻击回数」与「决之技」两列。
"""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw", "ffsky")
FILES = ["weapon_1.htm", "weapon_2.htm", "weapon_3.htm", "weapon_4.htm", "weapon_5.htm"]

# 快照里的写法 → gear_weapons.py 的日文名（两站拼写差异）
ALIAS = {
    "シンクレアサーベル": "シンクレアーサーベル",
    "閃刀シルヴァランス": "閃刀シルヴァンス",
    "神剣グランス·リヴァイバー": "神剣グランス・リヴァイバー",
    "魔剣レヴァンデイン": "魔剣レヴァンテイン",
    '咎人の剣"神を斬獲せし者"': "咎人の剣“神を斬獲せし者”",
    "コンポジットボウ": "コンポジットロング",
    "霊弓エルブンボウ": "霊弓エルヴンボウ",
    "命弓ミステルティン": "命弓ミステルテイン",
    "透器エーテル·レイザー": "透器エーテル・レイザー",
}


def _norm(s):
    for ch in ("・", "·", "ー", "“", "”", '"', "「", "」", " "):
        s = s.replace(ch, "")
    return s.strip()


def load():
    """返回 {日文名: (攻击回数, 决之技 ○/×)}；文件缺失时返回空表（不阻塞导出）"""
    out = {}
    for fn in FILES:
        path = os.path.join(RAW, fn)
        if not os.path.exists(path):
            continue
        h = open(path, encoding="utf-8", errors="replace").read()
        parts = re.split(r"<h3>(.*?)</h3>", h, flags=re.S)
        for i in range(1, len(parts), 2):
            title = html.unescape(re.sub(r"<[^>]+>", "", parts[i])).strip()
            jp = title.split("|")[0].strip()
            cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
                     for c in re.findall(r"<td[^>]*>(.*?)</td>", parts[i + 1], re.S)]
            cnt = sc = None
            for j, c in enumerate(cells):
                if c == "攻击回数" and j + 1 < len(cells):
                    cnt = cells[j + 1]
                if c == "决之技" and j + 1 < len(cells):
                    sc = cells[j + 1]
            if cnt is None or sc is None:
                continue
            key = ALIAS.get(jp, jp)
            out[key] = (cnt, "可" if sc == "○" else "不可")
    return out


if __name__ == "__main__":
    d = load()
    print("ffsky weapons:", len(d), "决之技可:", sum(1 for v in d.values() if v[1] == "可"))
