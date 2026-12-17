#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 preview-party.html —— 主角团 10 人招式表的排版预览（v1.10.0）。

只读 app/src/main/assets/data/party.json，产出一个可直接打开的单页：
每人一张卡（通常技 / 变身形态 / 菜单魔法三张表），样式抄 Compose 的 Panel / Pill。
不是 App 的真实渲染，但字段与顺序一比一。
"""
import html
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "app/src/main/assets/data/party.json")
OUT = os.path.join(ROOT, "preview-party.html")

CLS_COLOR = {"轻战士": "#7FB2FF", "重战士": "#FFA76B", "弓战士": "#7FE0A8",
             "魔术师": "#C79BFF", "枪兵": "#FF9AD5", "特殊": "#D8B465"}
ELEM_COLOR = {"炎": "#FF8F6B", "氷": "#8FD0FF", "雷": "#FFD479",
              "土": "#A9E08A", "聖": "#E8EEF8", "闇": "#C7A6FF"}


def cls_key(cls):
    for k in CLS_COLOR:
        if cls.startswith(k):
            return k
    return "特殊"


def elem_pill(e, accent):
    if not e or e == "—":
        return ""
    cols = [ELEM_COLOR[c] for c in e if c in ELEM_COLOR] or [accent]
    return "".join('<span class="pill" style="color:%s;border-color:%s">%s</span>'
                   % (c, c, html.escape(ch)) for ch, c in zip(e, cols))


def move_row(m, accent):
    lv = m.get("lv") or ""
    lv_txt = "SG" if lv == "SG" else ("Lv " + lv if lv and lv != "—" else "")
    pills = []
    if lv_txt:
        pills.append('<span class="pill lv">%s</span>' % lv_txt)
    if m.get("ap") and m["ap"] != "—":
        pills.append('<span class="pill ap">AP %s</span>' % html.escape(m["ap"]))
    if m.get("heat") and m["heat"] != "—":
        pills.append('<span class="pill ht">热量 %s</span>' % html.escape(m["heat"]))
    sub = "　".join(x for x in [m.get("jp", ""), m.get("en", "")] if x and x != "—")
    eff = m.get("eff", "")
    extra = m.get("extra", "")
    note = m.get("note", "")
    line3 = "　·　".join(x for x in [eff, extra] if x and x != "—")
    return (
        '<div class="row">'
        '<div class="r1"><span class="nm">%s</span>%s%s%s</div>'
        '<div class="jp">%s</div>'
        '%s'
        '%s'
        '</div>'
        % (html.escape(m.get("cn", "")), "".join(pills),
           elem_pill(m.get("elem", ""), accent),
           '<span class="spec">%s</span>' % html.escape(m["spec"]) if m.get("spec") and m["spec"] != "—" else "",
           html.escape(sub),
           '<div class="r3">%s</div>' % html.escape(line3) if line3 else "",
           '<div class="r4">%s</div>' % html.escape(note) if note and note != "—" else "")
    )


def table(title, rows, accent):
    if not rows:
        return ""
    body = "".join(move_row(m, accent) for m in rows)
    return ('<div class="tcap"><span class="dot" style="background:%s"></span>%s'
            '<span class="cnt">%d</span></div><div class="tbl">%s</div>'
            % (accent, html.escape(title), len(rows), body))


def main():
    doc = json.load(io.open(DATA, encoding="utf-8"))
    members = doc["members"]

    cards = []
    for m in members:
        accent = CLS_COLOR[cls_key(m["cls"])]
        n_move = len(m.get("moves") or [])
        n_sp = len(m.get("spells") or [])
        n_alt = len(m.get("altMoves") or [])
        head = (
            '<div class="chd"><div class="cname" style="color:%s">%s</div>'
            '<div class="cmeta">%s　·　加入 %s　·　离队 %s</div>'
            '<div class="ccount">通常技 %d%s%s</div></div>'
            % (accent, html.escape(m["cn"]), html.escape(m["cls"]),
               html.escape(m.get("join", "")), html.escape(m.get("leave", "")),
               n_move,
               "　/　变身 %d" % n_alt if n_alt else "",
               "　/　魔法 %d" % n_sp if n_sp else "")
        )
        sc = ('<div class="sc"><b>决之技</b> %s</div>' % html.escape(m.get("sc", ""))
              if m.get("sc") else "")
        tables = (table("通常技", m.get("moves") or [], accent)
                  + (('<div class="altnote">%s</div>' % html.escape(m.get("altNote", "")))
                     if m.get("altNote") else "")
                  + table("真·瓦尔基里形态", m.get("altMoves") or [], accent)
                  + table("菜单魔法 / 大魔法", m.get("spells") or [], accent))
        cards.append('<section class="card">%s%s%s</section>' % (head, sc, tables))

    total_move = sum(len(m.get("moves") or []) for m in members)
    total_sp = sum(len(m.get("spells") or []) for m in members)
    total_alt = sum(len(m.get("altMoves") or []) for m in members)

    out = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>主角团招式表 · 排版预览 v1.10.0</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#0e1116;color:#e8ecf3;
     font-family:-apple-system,"PingFang SC","Noto Sans CJK SC","Hiragino Sans",sans-serif}
header{padding:20px 18px 6px}
h1{margin:0;font-size:20px;letter-spacing:.5px}
.sub{color:#6b7180;font-size:11px;letter-spacing:2px;margin-top:3px}
.note{margin:12px 18px 0;padding:10px 12px;border:1px solid #2a313c;border-radius:10px;
      background:#161b23;color:#8b94a3;font-size:11.5px;line-height:1.7}
.note b{color:#e9c46a;font-weight:600}
.wrap{padding:14px 18px 60px;display:grid;gap:14px;
      grid-template-columns:repeat(auto-fill,minmax(340px,1fr))}
.card{background:#161b23;border:1px solid #2a313c;border-radius:12px;padding:13px 14px}
.chd{border-bottom:1px solid #232a34;padding-bottom:8px}
.cname{font-size:16px;font-weight:800}
.cmeta{font-size:10.5px;color:#6b7180;margin-top:2px}
.ccount{font-size:10.5px;color:#e9c46a;margin-top:3px}
.sc{margin-top:8px;font-size:11px;color:#b8c0cd;line-height:1.6}
.sc b{color:#e9c46a;font-weight:600;margin-right:5px}
.tcap{display:flex;align-items:center;gap:6px;margin:12px 0 4px;font-size:11.5px;color:#b8c0cd}
.dot{width:6px;height:6px;border-radius:50%}
.cnt{color:#5f6674;font-size:10px}
.tbl{display:flex;flex-direction:column}
.row{padding:7px 0;border-bottom:1px solid rgba(42,49,60,.65)}
.row:last-child{border-bottom:none}
.r1{display:flex;align-items:center;gap:5px;flex-wrap:wrap}
.nm{font-size:13px;font-weight:700;color:#eef2f8;margin-right:2px}
.pill{font-size:9px;padding:1px 6px;border-radius:999px;border:1px solid #37404e;line-height:1.6}
.pill.lv{color:#8b94a3;border-color:#37404e}
.pill.ap{color:#e9c46a;border-color:rgba(233,196,106,.5)}
.pill.ht{color:#8b94a3}
.spec{margin-left:auto;font-size:10px;color:#7f8898}
.jp{font-size:9.5px;color:#6b7180;margin-top:1px}
.r3{font-size:11px;color:#9aa3b2;margin-top:2px}
.r4{font-size:10.5px;color:#7f8898;margin-top:1px;line-height:1.5}
.altnote{margin-top:10px;padding:8px 10px;border-radius:8px;background:#1b2130;
         border:1px solid #2f3a4d;color:#9aa3b2;font-size:10.5px;line-height:1.65}
</style></head><body>
<header><h1>主角团 · 招式表</h1>
<div class="sub">MAIN PARTY · 10 ／通常技 __M__ ＋ 变身 __A__ ＋ 魔法 __S__</div></header>
<div class="note">
  排版预览（v1.10.0）。每人一张卡：<b>通常技 → 变身形态 → 菜单魔法</b>。
  数据源＝青珠之星「メインキャラクター」（习得 Lv／属性／决之技槽增量）＋
  攻略wiki「通常攻撃技」交叉核对（AP／段数），英文名取自 VP 英文维基，
  <b>英文维基未收的招式不硬凑英文名</b>，那一行会直接省略。
</div>
<div class="wrap">__CARDS__</div>
</body></html>"""

    out = (out.replace("__M__", str(total_move)).replace("__A__", str(total_alt))
              .replace("__S__", str(total_sp)).replace("__CARDS__", "\n".join(cards)))
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote %s（10 人 / 通常技 %d / 变身 %d / 魔法 %d）%d 字节"
          % (OUT, total_move, total_alt, total_sp, len(out)))


if __name__ == "__main__":
    main()
