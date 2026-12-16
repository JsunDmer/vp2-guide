#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 preview-enemies.html —— 敌人图鉴「中文为主 + 日文原名并列」的排版预览。

只读 app/src/main/assets/data/enemies.json，产出一个可直接用浏览器打开的单页；
样式抄的是 Compose 里的 Panel / Gold / InkFaint，不是 App 的真实渲染，但排版一致。
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "app/src/main/assets/data/enemies.json")
OUT = os.path.join(ROOT, "preview-enemies.html")

ELEM_COLOR = {
    "炎": "#FF8F6B", "氷": "#8FD0FF", "雷": "#FFD479",
    "土": "#A9E08A", "聖": "#E8EEF8", "闇": "#C7A6FF",
}


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main():
    doc = json.load(open(DATA, encoding="utf-8"))
    elems = doc.get("elements", [])
    enemies = doc.get("enemies", [])

    cards = []
    for e in enemies:
        la = e.get("la", "")
        drop = e.get("drop", "")
        la_cn = e.get("laCn", "")
        drop_cn = e.get("dropCn", "")
        name_cn = e.get("cn", "")
        elems_attr = " ".join(
            [x for x in elems if x in e.get("weak", "")] + e.get("dungeons", [])
        )
        key = " ".join([e.get("name", ""), name_cn, la, la_cn, drop, drop_cn]
                       + e.get("dungeons", []))
        la_html = ""
        if la:
            la_html = (
                '<div class="la">LA ' + esc(la_cn or la) + "</div>"
                + (('<div class="jp jp-la">' + esc(la) + "</div>") if la_cn else "")
            )
        drop_html = ""
        if drop:
            drop_html = (
                '<div class="drop">掉落 ' + esc(drop_cn or drop) + "</div>"
                + (('<div class="jp jp-drop">' + esc(drop) + "</div>") if drop_cn else "")
            )
        exp = ""
        if e.get("exp") or e.get("oth"):
            exp = '<span class="kv">EXP %s</span><span class="kv">OTH %s</span>' % (
                esc(e.get("exp", "")),
                esc((e.get("oth", "") or "").split("/")[0].strip()))
        weak = e.get("weak", "-")
        wcol = ELEM_COLOR.get(weak[:1], "#6b7180") if weak != "-" else "#4a505c"
        cards.append(
            '<section class="card{la_cls}" data-k="{key}" data-el="{el}" data-la="{has_la}">'
            '<div class="head">'
            '<div class="names"><div class="cn{cn_cls}">{cn}</div>'
            '<div class="jp">{jp}</div></div>'
            '<div class="hp"><span class="kv">HP</span> {hp}</div></div>'
            '<div class="row2"><span class="kv">弱点</span> <span style="color:{wcol}">{weak}</span>'
            '{exp}</div>{la}{drop}'
            '<div class="dg">出没 {dgs}</div>'
            "</section>".format(
                la_cls=" has-la" if la else "",
                key=esc(key).lower(),
                el=esc(elems_attr),
                has_la="1" if la else "0",
                cn_cls=" gold" if la else "",
                cn=esc(name_cn or e.get("name", "")),
                jp=esc(e.get("name", "")),
                hp=esc(e.get("hp", "")),
                wcol=wcol,
                weak=esc("无" if weak == "-" else weak),
                exp=exp,
                la=la_html,
                drop=drop_html,
                dgs=esc("／".join(e.get("dungeons", []))),
            )
        )

    chips = ['<button class="chip on" data-f="">全部弱点</button>']
    for el in elems:
        chips.append('<button class="chip" data-f="{0}" style="--c:{1}">{0}</button>'
                     .format(el, ELEM_COLOR.get(el, "#888")))
    chips.append('<button class="chip" data-f="__la">只看有 LA 掉落</button>')

    html = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>敌人图鉴排版预览 v1.9.0</title>
<style>
:root{--bg:#0e1116;--panel:#161b23;--hi:#1d232d;--line:#2a313c;
      --ink:#e8ecf3;--sub:#b8c0cd;--dim:#8b94a3;--faint:#6b7180;--gold:#e9c46a}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
     font-family:-apple-system,"PingFang SC","Noto Sans CJK SC","Hiragino Sans",sans-serif}
header{padding:18px 16px 6px}
h1{margin:0;font-size:19px;letter-spacing:.5px}
.sub{color:var(--faint);font-size:11.5px;letter-spacing:2px;margin-top:2px}
.note{margin:10px 16px 0;padding:9px 11px;border:1px solid var(--line);border-radius:9px;
      background:var(--panel);color:var(--dim);font-size:11.5px;line-height:1.65}
.note b{color:var(--gold);font-weight:600}
.chips{display:flex;gap:7px;overflow-x:auto;padding:12px 16px 4px}
.chip{flex:0 0 auto;padding:5px 11px;border-radius:999px;border:1px solid var(--line);
      background:transparent;color:var(--dim);font-size:11.5px;cursor:pointer}
.chip.on{background:var(--hi);color:var(--c,var(--ink));border-color:var(--c,var(--gold))}
input{display:block;width:calc(100% - 32px);margin:8px 16px;padding:10px 12px;
      border-radius:9px;border:1px solid var(--line);background:var(--panel);color:var(--ink);
      font-size:12.5px;outline:none}
input:focus{border-color:#3a4453}
.count{margin:4px 16px 8px;color:var(--faint);font-size:11px}
.list{padding:0 14px 40px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:11px;
      padding:11px 12px;margin-bottom:6px}
.card.has-la{border-color:rgba(233,196,106,.45)}
.head{display:flex;align-items:flex-start;gap:8px}
.names{flex:1;min-width:0}
.cn{font-size:14px;font-weight:700;line-height:1.3}
.cn.gold{color:var(--gold)}
.jp{font-size:9.5px;color:#6f7787;line-height:1.35;margin-top:1px;word-break:break-all}
.jp-la{padding-left:2.2em;font-size:9px;color:#666e7d}
.jp-drop{padding-left:2.9em;font-size:9px;color:#5f6674}
.hp{white-space:nowrap;font-size:11.5px;color:var(--dim)}
.kv{color:var(--faint);font-size:10px;margin-right:2px}
.row2{margin-top:4px;font-size:11.5px;color:var(--dim);display:flex;gap:10px;align-items:baseline}
.la{margin-top:5px;color:rgba(233,196,106,.92);font-size:11.5px;line-height:1.5}
.drop{margin-top:3px;color:#98a1b0;font-size:10.5px;line-height:1.55}
.dg{margin-top:5px;color:var(--dim);font-size:10px}
.hide{display:none}
</style></head><body>
<header>
  <h1>敌人图鉴</h1>
  <div class="sub">ENEMY · __N__</div>
</header>
<div class="note">
  排版预览（v1.9.0）。<b>中文为主、日文原名并列</b>：
  掉落里的武器／防具／饰品沿用装备 Tab 那套汉化版译名；
  <b>敌人名与素材名是直译参考</b>，不是汉化版原文，认不出时看下面那行日文。
</div>
<div class="chips">__CHIPS__</div>
<input id="q" placeholder="搜敌人 / LA / 掉落 / 迷宫（中日文都可，如 巴哈姆特、屠龙剑）">
<div class="count" id="cnt"></div>
<div class="list" id="list">__CARDS__</div>
<script>
var f="", q="";
var cards=[].slice.call(document.querySelectorAll(".card"));
var cnt=document.getElementById("cnt");
function apply(){
  var n=0;
  cards.forEach(function(c){
    var okEl = !f || (f==="__la" ? c.dataset.la==="1" : c.dataset.el.indexOf(f)>=0);
    var okQ = !q || c.dataset.k.indexOf(q)>=0;
    var show = okEl && okQ;
    c.classList.toggle("hide", !show);
    if(show) n++;
  });
  cnt.textContent = n + " 只 · 黄色名字＝有 LA 掉落";
}
document.querySelectorAll(".chip").forEach(function(b){
  b.onclick=function(){
    document.querySelectorAll(".chip").forEach(function(x){x.classList.remove("on")});
    b.classList.add("on"); f=b.dataset.f; apply();
  };
});
document.getElementById("q").oninput=function(e){q=e.target.value.trim().toLowerCase();apply();};
apply();
</script>
</body></html>"""

    html = html.replace("__N__", str(len(enemies))).replace(
        "__CHIPS__", "\n  ".join(chips)).replace("__CARDS__", "\n".join(cards))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote %s（%d 只敌人，%d 字节）" % (OUT, len(enemies), len(html)))


if __name__ == "__main__":
    main()
