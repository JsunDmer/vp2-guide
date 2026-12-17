# -*- coding: utf-8 -*-
"""把「招式」页的两个新视图渲染成静态 HTML，方便在电脑上先看排版（不影响 App）。"""
import html, io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "app", "src", "main", "assets", "data"))
OUT = os.path.normpath(os.path.join(HERE, "..", "preview-moves.html"))

CLS_COLOR = {"轻战士": "#7FB2FF", "重战士": "#FFA76B", "弓战士": "#7FE0A8", "魔术师": "#C79BFF"}
ELEM_COLOR = {"炎": "#FF7A5C", "氷": "#7FD4FF", "雷": "#FFE07F", "土": "#D8B27F", "聖": "#FFF3C4", "闇": "#B48CFF"}

CSS = """
*{box-sizing:border-box}body{margin:0;background:#080C14;font-family:-apple-system,'Noto Sans SC','Microsoft YaHei',sans-serif;color:#E8ECF3}
.wrap{display:flex;gap:26px;justify-content:center;align-items:flex-start;padding:26px 18px 60px;flex-wrap:wrap}
.phone{width:392px;background:#0D1220;border:1px solid #1E2A3F;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.55)}
.hd{padding:14px 16px 8px}.hd h1{margin:0;font-size:20px;color:#F3F5F9;font-weight:800}
.hd .sub{margin-top:2px;font-size:9.5px;letter-spacing:.16em;color:#7C8AA3}
.chips{display:flex;gap:6px;padding:0 16px 8px;flex-wrap:wrap}
.chip{font-size:11.5px;padding:5px 12px;border-radius:999px;border:1px solid #2A3750;color:#9FB0C9}
.chip.on{background:#D8B465;border-color:#D8B465;color:#0D1220;font-weight:700}
.search{margin:2px 16px 10px;padding:8px 12px;border:1px solid #24314A;border-radius:10px;color:#5F6C82;font-size:11.5px}
.hint{padding:2px 16px 8px;font-size:10px;color:#5A677E;line-height:1.5}
.list{padding:0 14px 20px}
.row{padding:7px 2px;border-bottom:1px solid rgba(42,55,80,.5)}
.r1{display:flex;align-items:center;gap:6px}
.nm{flex:1;font-size:12.5px;font-weight:600;color:#EDF1F7}
.pill{font-size:9px;padding:1px 6px;border-radius:999px;border:1px solid;line-height:1.5}
.ap{font-size:10px;color:#D8B465}.gt{font-size:10px;color:#8EA2C0}
.r2{font-size:9.8px;color:#5F6C82;margin-top:2px}
.r3{font-size:10.5px;color:#9FB0C9;line-height:1.45;margin-top:1px}
.r4{font-size:9.8px;color:#7C8AA3;margin-top:1px}
.sec{font-size:13px;color:#D8B465;font-weight:700;margin:14px 2px 2px}
.lv{width:40px;flex:0 0 40px;font-size:9.5px;color:#D8B465;padding-top:1px}
.card{background:rgba(19,26,40,.75);border:1px solid rgba(42,55,80,.9);border-radius:12px;padding:12px 13px}
.hero{padding:0 16px}
.big{font-size:23px;font-weight:800;color:#F3F5F9}.small{font-size:11px;color:#5F6C82}
.inf{display:flex;font-size:11.5px;padding:2px 0}.inf b{width:66px;flex:0 0 66px;color:#7C8AA3;font-weight:500}
.foot{max-width:830px;margin:0 auto;padding:0 24px 40px;font-size:11.5px;color:#5F6C82;line-height:1.7}
"""


def elem_pill(t, color):
    if not t:
        return ""
    c = ELEM_COLOR.get(t, color)
    return '<span class="pill" style="color:%s;border-color:%s">%s</span>' % (c, c, t)


def group_by_jp(chars):
    order, lv = {}, {}
    for e in chars:
        for m in e["moves"]:
            order.setdefault(m["jp"], m)
            lv.setdefault(m["jp"], []).append(m["lv"])
    return order, lv


def lv_summary(lvs):
    nums = sorted(int(x) for x in lvs if x.isdigit())
    sg = sum(1 for x in lvs if x == "SG")
    s = "习得者 %d" % len(lvs)
    if nums:
        s += " · Lv %d" % nums[0] + ("–%d" % nums[-1] if nums[-1] != nums[0] else "")
    if sg:
        s += (" · SG %d 人" % sg) if nums else " · SG"
    return s


def row(m, lv_text, accent):
    note = '<div class="r4">%s</div>' % html.escape(m["note"]) if m["note"] else ""
    return (
        '<div class="row"><div class="r1"><span class="nm">%s</span>%s'
        '<span class="ap">AP %s</span><span class="gt">%s</span></div>'
        '<div class="r2">%s　直译 %s　%s</div>'
        '<div class="r3">%s</div>%s</div>'
        % (html.escape(m["en"]), elem_pill(m["elem"], accent), html.escape(m["ap"]),
           html.escape(m["gauge"]), html.escape(m["jp"]), html.escape(m["cn"]),
           html.escape(lv_text), html.escape(m["desc"]), note)
    )


def detail_row(m, accent):
    """详情页：行首是 Lv 列，右侧是招式本体。"""
    note = '<div class="r4">%s</div>' % html.escape(m["note"]) if m["note"] else ""
    return (
        '<div class="row"><div style="display:flex;gap:8px">'
        '<span class="lv">Lv %s</span><div style="flex:1">'
        '<div class="r1"><span class="nm">%s</span>%s</div>'
        '<div class="r2">%s　直译 %s</div>'
        '<div class="r3">%s</div>%s</div>'
        '<div style="text-align:right"><div class="ap">AP %s</div><div class="gt">%s</div></div>'
        '</div></div>'
        % (html.escape(m["lv"]), html.escape(m["en"]), elem_pill(m["elem"], accent),
           html.escape(m["jp"]), html.escape(m["cn"]), html.escape(m["desc"]), note,
           html.escape(m["ap"]), html.escape(m["gauge"]))
    )


def main():
    eh = json.load(io.open(os.path.join(DATA, "einherjar.json"), encoding="utf-8"))
    party = json.load(io.open(os.path.join(DATA, "party.json"), encoding="utf-8"))["members"]

    cls = "轻战士"
    chars = [e for e in eh if e["cls"] == cls]
    order, lvs = group_by_jp(chars)
    accent = CLS_COLOR[cls]
    left_body = "".join(row(m, lv_summary(lvs[jp]), accent) for jp, m in order.items())

    me = [e for e in eh if e["cn"] == "塞蕾斯"][0]
    c2 = CLS_COLOR[me["cls"]]
    right_rows = "".join(detail_row(m, c2) for m in me["moves"])

    total_atk = sum(len(e["moves"]) for e in eh)
    total_party = sum(len(m.get("moves") or []) + len(m.get("spells") or [])
                       + len(m.get("altMoves") or []) for m in party)
    kinds = len({m["jp"] for e in eh for m in e["moves"]})

    doc = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>VP2 攻略 App · 招式页排版预览</title><style>%s</style></head><body>
<div class="wrap">
  <div class="phone">
    <div class="hd"><h1>角色</h1><div class="sub">ROLE · 英灵 40 / 主角 10 / 招式 %d+%d</div></div>
    <div class="chips"><span class="chip">英灵 40</span><span class="chip">主角团 10</span>
      <span class="chip on">招式 %d</span></div>
    <div class="search">搜招式名 / 效果 / 角色（如 Nibelung、暴击、迪兰）</div>
    <div class="chips"><span class="chip">主角团 %d</span><span class="chip on">英灵通常技 %d</span></div>
    <div class="chips"><span class="chip on">轻战士</span><span class="chip">重战士</span>
      <span class="chip">弓战士</span><span class="chip">魔术师</span></div>
    <div class="chips"><span class="chip on">全部 10</span>%s</div>
    <div class="hint">通常技按职业通用，只有习得等级因人而异；决之技同职业全员共用。</div>
    <div class="list">%s</div>
  </div>

  <div class="phone">
    <div class="hd"><h1>塞蕾斯</h1><div class="sub">CELES · 英灵详情</div></div>
    <div class="hero" style="padding-bottom:10px">
      <div class="big">塞蕾斯</div><div class="small">Celes／セレス</div>
      <div class="chips" style="padding:8px 0 0"><span class="chip on" style="background:#7FB2FF;border-color:#7FB2FF;color:#0D1220">轻战士</span>
        <span class="chip">出现率 33%%</span></div>
    </div>
    <div class="list">
      <div class="sec">通常技 <span style="font-size:9px;letter-spacing:.12em;color:#7C8AA3">ATTACK · 按习得 Lv 排序</span></div>
      <div class="card">%s</div>
      <div class="hint" style="padding:6px 0 0">通常技与决之技按职业通用（本站仅习得 Lv 因人而异）；SG＝红莲迷宫取得同名道具后习得。</div>
    </div>
  </div>
</div>
<div class="foot">
  共 %d 种英灵通常技 / %d 条角色-招式记录（去重后 %d 种）。数值：青珠之星（习得 Lv 逐人表）为主，
  AP・段数经 gamekouryaku 交叉核对，出入写在招式备注里。英文名为北美版官方译名，中文仅作直译参考。
</div>
</body></html>""" % (
        CSS, total_party, total_atk, total_party + total_atk, total_party, total_atk,
        "".join('<span class="chip">%s</span>' % html.escape(e["cn"]) for e in chars),
        left_body, right_rows, kinds, total_atk, kinds)

    io.open(OUT, "w", encoding="utf-8").write(doc)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
