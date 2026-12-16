# -*- coding: utf-8 -*-
"""从「青珠の星々」VP2 攻略チャート页解析每个迷宫的：宝箱清单 / 可招战魂 / Boss / 敌人表。

页面里的表格是「未闭合标签」写法（<tr><td>a<td>b 而不是 </td></tr>），
HTMLParser 会吃不到行，所以这里直接按 <tr>/<td> 切分。

用法：
    mkdir -p tools/raw
    for i in 1 2 3 4 5; do curl -sS -o tools/raw/chart$i.html \
        https://www.seiju.info/vp2/chart/chart$i.html; done
    curl -sS -o tools/raw/seraphic.html https://www.seiju.info/vp2/chart/seraphic.html
    python3 tools/parse_dungeons.py          # 写出 tools/dungeon_tables.py
"""
import html as htmlmod
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
PAGES = ["chart1.html", "chart2.html", "chart3.html", "chart4.html", "chart5.html", "seraphic.html"]

TAG = re.compile(r"<[^>]+>")


def text(s):
    s = re.sub(r"<img[^>]*>", "", s)          # 掉落表里的属性图标
    s = TAG.sub(" / ", s)
    s = htmlmod.unescape(s)
    s = s.replace("\u3000", " ")
    s = re.sub(r"[ \t]*\n[ \t]*", " ", s)
    s = re.sub(r"(\s*/\s*)+", " / ", s)
    return s.strip(" /").strip()


def cells(row_html):
    return [text(c) for c in re.split(r"<t[dh][^>]*>", row_html)[1:]]


def rows(table_html):
    return [cells(r) for r in re.split(r"<tr[^>]*>", table_html)[1:]]


def parse_page(path):
    src = open(path, encoding="utf-8-sig").read()
    # 去掉脚本/注释，避免广告串进正文
    src = re.sub(r"<script.*?</script>", "", src, flags=re.S | re.I)
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)

    marks = [(m.start(), m.group(1)) for m in
             re.finditer(r"<h3[^>]*>(.*?)</h3>", src, flags=re.S)]
    out = []
    for i, (pos, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(src)
        jp = re.sub(r"\s+", "", text(name))
        if not jp or jp.startswith(("Chapter", "攻略チャート")):
            continue
        body = src[pos:end]
        rec = {"jp": jp, "items": [], "einherjar": [], "boss": [], "enemies": []}

        # ── 敌人表：站内表格是「嵌套 + 不闭合」的，不能按 </table> 切；
        #    改为「找到表头 <tr><th>名前<th>HP<th>弱点，再逐行往后读到不像数据行为止」
        for m in re.finditer(r"<tr><th>\s*名前\s*<th>\s*HP\s*<th>\s*弱点", body):
            got = 0
            for r in rows(body[m.start():]):
                if len(r) < 3:
                    continue
                hp = r[1].replace(",", "")
                if not hp.isdigit():
                    if got == 0:
                        continue             # 表头行本身
                    break                    # 表结束（下一张表 / 标签行）
                got += 1
                rec["enemies"].append({
                    "name": re.sub(r"\s*/\s*", " ", r[0]).strip(),
                    "hp": hp,
                    "weak": r[2] if r[2] else "-",
                    "la": r[3] if len(r) > 3 and r[3] != "-" else "",
                    "drop": r[4] if len(r) > 4 and r[4] != "-" else "",
                    "exp": r[5] if len(r) > 5 else "",
                    "oth": r[6] if len(r) > 6 else "",
                })

        # ── 概略表：标签行（アイテム / エインフェリア / BOSS）的下一行才是内容 ──
        for t in re.findall(r'<table[^>]*class="t_f1"[^>]*>(.*?)</table>', body, flags=re.S):
            rs = rows(t)
            for i, r in enumerate(rs):
                if not r:
                    continue
                label = r[0].strip()
                vals = r[1:]
                if len(r) == 1 and i + 1 < len(rs):      # 标签独占一行
                    vals = rs[i + 1]
                if label == "アイテム":
                    for c in vals:
                        for part in re.split(r"/|／", c):
                            p = part.strip().lstrip("、・,，").strip()
                            if p and not p.startswith("※") and p not in rec["items"]:
                                rec["items"].append(p)
                elif label == "エインフェリア":
                    for c in vals:
                        for part in re.split(r"/|／", c):
                            p = part.strip()
                            if p and p not in rec["einherjar"]:
                                rec["einherjar"].append(p)
                elif label.upper().startswith("BOSS") or label == "ボス":
                    for c in vals:
                        for part in re.split(r"/|／", c):
                            p = part.strip()
                            if p and p not in rec["boss"]:
                                rec["boss"].append(p)
        # ── BOSS：内联写法 <span class="re">BOSS</span>　バリスティックライノ ──
        plain = htmlmod.unescape(TAG.sub("", re.sub(r"<img[^>]*>", "", body)))
        for m in re.finditer(r"BOSS[\s\u3000]*([ァ-ヴーA-Za-z0-9・＋+ー]{2,30})", plain):
            nm = m.group(1).strip()
            if nm and nm not in rec["boss"]:
                rec["boss"].append(nm)
        out.append(rec)
    return out


def qualify(page, jp):
    """同名楼层消歧：第 X 層 在「第 6 章塔」与「炽天使之门」里都有"""
    if jp.startswith(("第一層", "第二層", "第三層", "第四層", "第五層", "エントランス", "事前準備")):
        return ("塔·" if page == "chart5.html" else "SG·") + jp
    return jp


def main():
    if not os.path.isdir(RAW):
        sys.exit("缺少 tools/raw/ 下的原始 HTML，先按文件头的 curl 命令下载")
    allrows, total = [], 0
    for name in PAGES:
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            print("跳过（缺文件）:", name)
            continue
        recs = parse_page(path)
        for _r in recs:
            _r["jp"] = qualify(name, _r["jp"])
        ne = sum(len(r["enemies"]) for r in recs)
        total += ne
        print(f"{name}: {len(recs)} 处地点 / {ne} 条敌人")
        allrows += recs

    # 同名合并（同一地点在不同章节重复出现时，敌人数往往互补）
    merged = {}
    for r in allrows:
        cur = merged.setdefault(r["jp"], {"jp": r["jp"], "boss": [], "einherjar": [],
                                          "items": [], "enemies": []})
        for k in ("boss", "einherjar", "items"):
            for v in r[k]:
                if v not in cur[k]:
                    cur[k].append(v)
        seen = {e["name"] for e in cur["enemies"]}
        for e in r["enemies"]:
            if e["name"] not in seen:
                cur["enemies"].append(e)
                seen.add(e["name"])
    allrows = list(merged.values())

    with open(os.path.join(HERE, "dungeon_tables.py"), "w", encoding="utf-8") as f:
        f.write('# -*- coding: utf-8 -*-\n"""自动生成，勿手改：tools/parse_dungeons.py 解析「青珠の星々」VP2 战略チャート页。\n')
        f.write("数据源（抓取日期 2026-12-16）：\n")
        for i in (1, 2, 3, 4, 5):
            f.write(f"  https://www.seiju.info/vp2/chart/chart{i}.html\n")
        f.write("  https://www.seiju.info/vp2/chart/seraphic.html\n")
        f.write('每个地点：bosses 击败目标 / einherjar 可招战魂 / items 宝箱 / enemies 敌人表（HP・弱点・LA・通常掉落・EXP・OTH）\n"""\n\n')
        f.write("DUNGEON_TABLES = {\n")
        for r in allrows:
            f.write(f'    {r["jp"]!r}: {{\n')
            f.write(f'        "bosses": {r["boss"]!r},\n')
            f.write(f'        "einherjar": {r["einherjar"]!r},\n')
            f.write(f'        "items": {r["items"]!r},\n')
            f.write('        "enemies": [\n')
            for e in r["enemies"]:
                f.write(f"            {e!r},\n")
            f.write("        ],\n    },\n")
        f.write("}\n")
    print("写出 tools/dungeon_tables.py，地点", len(allrows), "敌人", total)


if __name__ == "__main__":
    main()
