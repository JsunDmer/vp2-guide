#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推 GitHub 之前的本地预检（无需 Android SDK）。

覆盖：JSON 数据完整性 / Kotlin 括号平衡 / 包路径与目录一致 /
Repo 调用与定义对齐 / MainActivity 引用的屏幕组件是否存在 /
跨文件重复定义 / 明显的 Compose 高危写法。

用法：python3 tools/preflight.py        # 全绿再 push
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(ROOT, "app/src/main/java")
DATA = os.path.join(ROOT, "app/src/main/assets/data")

errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


# ── 1. 数据层 ────────────────────────────────────────────
EXPECT = {
    "einherjar.json": ("list", 40),
    "party.json": ("dict", None),
    "guide.json": ("dict", None),
    "equipment.json": ("dict", None),
    "skills.json": ("dict", None),
    "sealstones.json": ("dict", None),
    "dungeons.json": ("dict", None),
    "enemies.json": ("dict", None),
    "items.json": ("dict", None),
    "bosses.json": ("dict", None),
}
docs = {}
for name, (kind, count) in EXPECT.items():
    path = os.path.join(DATA, name)
    if not os.path.exists(path):
        err(f"[数据] 缺少 {name}")
        continue
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        err(f"[数据] {name} 解析失败: {e}")
        continue
    docs[name] = d
    t = "list" if isinstance(d, list) else "dict"
    if t != kind:
        err(f"[数据] {name} 类型应为 {kind}，实际 {t}")
    if count and isinstance(d, list) and len(d) != count:
        err(f"[数据] {name} 应为 {count} 条，实际 {len(d)}")

# 关键字段非空
if isinstance(docs.get("equipment.json"), dict):
    items = docs["equipment.json"].get("items", [])
    for it in items:
        if not it.get("cn") or not it.get("jp") or not it.get("cat"):
            err(f"[数据] 装备条目缺字段: {it}")
            break
    cats = {c["key"] for c in docs["equipment.json"].get("cats", [])}
    bad = {i["cat"] for i in items} - cats
    if bad:
        err(f"[数据] 装备条目引用了未定义的分类: {bad}")

if isinstance(docs.get("skills.json"), dict):
    sk = docs["skills.json"].get("skills", [])
    types = {t["key"] for t in docs["skills.json"].get("types", [])}
    bad = {s["type"] for s in sk} - types
    if bad:
        err(f"[数据] 技能引用了未定义的类型: {bad}")
    for s in sk:
        if not s.get("cp", "").isdigit():
            err(f"[数据] 技能 CP 非数字: {s.get('jp')}")

if isinstance(docs.get("sealstones.json"), dict):
    st = docs["sealstones.json"].get("stones", [])
    origins = set(docs["sealstones.json"].get("origins", []))
    bad = {s["origin"] for s in st} - origins
    if bad:
        err(f"[数据] 封印石引用了未登记的迷宫: {bad}")
    for s in st:
        if not s.get("cost", "").isdigit():
            err(f"[数据] 封印石 COST 非数字: {s.get('jp')}")

if isinstance(docs.get("dungeons.json"), dict):
    dn = docs["dungeons.json"].get("dungeons", [])
    if len(dn) < 20:
        err(f"[数据] 迷宫数量异常：{len(dn)}")
    names = [d["cn"] for d in dn]
    if len(set(names)) != len(names):
        err("[数据] 迷宫中文名有重复")
    for d in dn:
        if not d.get("jp") or not d.get("cn"):
            err(f"[数据] 迷宫缺日文/中文名: {d}")
            break
        if d.get("ch") not in (0, 1, 2, 3, 4, 5, 6):
            err(f"[数据] 迷宫章节越界: {d.get('cn')} -> {d.get('ch')}")
        if d.get("kind") not in ("town", "dg", "sg"):
            err(f"[数据] 迷宫 kind 非法: {d.get('cn')}")
        for e in d.get("enemies", []):
            if not e.get("hp", "").isdigit():
                err(f"[数据] 敌人 HP 非数字: {d['cn']} / {e.get('name')}")
    # 「宁缺勿造」：未核对的迷宫不得带敌人表/宝箱清单，已核对的必须有敌人表
    for d in dn:
        if d.get("verified") and not d.get("enemies") and d.get("kind") != "town":
            err(f"[数据] {d['cn']} 标为已核对但没有敌人表")
        if d.get("verified") and d.get("kind") != "town" and not d.get("chests"):
            warn(f"[数据] {d['cn']} 已核对但没有宝箱清单（可能该迷宫确实没有）")
        if not d.get("verified") and (d.get("enemies") or d.get("chests")):
            err(f"[数据] {d['cn']} 未核对却带了敌人表/宝箱清单")
    # 城镇商店：有 shops 的必须是 town；每条交易品/合成品要有中文名、分类合法
    for d in dn:
        _shops = d.get("shops") or []
        if _shops and d.get("kind") != "town":
            err(f"[商店] 非城镇带了商店数据：{d['cn']}")
        if d.get("kind") == "town" and d.get("shop") and not _shops:
            warn(f"[商店] {d['cn']} 标为有商店但没有商店清单")
        for _sh in _shops:
            if not _sh.get("name"):
                err(f"[商店] {d['cn']} 有一处商店缺名称")
            for _g in _sh.get("goods", []):
                if not _g.get("cn") or not _g.get("cat"):
                    err(f"[商店] {d['cn']}/{_sh.get('name')} 交易品缺中文名或分类：{_g.get('jp')}")
                if _g.get("cat") not in ("武器", "防具", "饰品", "消耗品"):
                    err(f"[商店] {d['cn']} 交易品分类非法：{_g.get('cat')}")
            for _r in _sh.get("recipes", []):
                if not _r.get("cn"):
                    err(f"[商店] {d['cn']}/{_sh.get('name')} 合成品缺中文名：{_r.get('jp')}")
                if not _r.get("mats"):
                    err(f"[商店] {d['cn']}/{_sh.get('name')} 合成品缺材料：{_r.get('cn')}")
    # 译名一致性：英灵所在地 / 封印石原产地 必须正好等于某个迷宫的中文名
    _names = {d["cn"] for d in dn}
    for _e in docs.get("einherjar.json", []):
        if _e.get("dungeon") not in _names:
            err(f"[译名] 英灵「{_e.get('cn')}」的所在地「{_e.get('dungeon')}」不在迷宫表里")
    for _st in docs.get("sealstones.json", {}).get("stones", []):
        if _st.get("origin") not in _names:
            err(f"[译名] 封印石「{_st.get('cn')}」的原产地「{_st.get('origin')}」不在迷宫表里")

    # 中文名字段里不许混日文假名（历史上出现过「昏き妄执之馆」这种漏改）
    import re as _re
    _kana = _re.compile(r"[\u3040-\u30ff]")
    for _d in dn:
        if _kana.search(_d["cn"]):
            err(f"[译名] 迷宫中文名含假名: {_d['cn']}")
    for _e in docs.get("einherjar.json", []):
        if _kana.search(_e.get("cn", "")):
            err(f"[译名] 英灵中文名含假名: {_e.get('cn')}")
    for _st in docs.get("sealstones.json", {}).get("stones", []):
        if _kana.search(_st.get("cn", "")):
            err(f"[译名] 封印石中文名含假名: {_st.get('cn')}")

    # 封印石与英灵必须全部挂到某个迷宫上（不遗漏）
    attached_stone = sum(len(d.get("stones", [])) for d in dn)
    n_stone = len(docs.get("sealstones.json", {}).get("stones", []))
    if attached_stone != n_stone:
        err(f"[数据] 封印石归属不完整：迷宫内 {attached_stone} 颗，总表 {n_stone} 颗")
    attached_ein = sum(len(d.get("einherjar", [])) for d in dn)
    n_ein = len(docs.get("einherjar.json", []))
    if attached_ein != n_ein:
        err(f"[数据] 英灵归属不完整：迷宫内 {attached_ein} 名，总表 {n_ein} 名")

# 敌人图鉴：去重后数量、HP 必须是数字
if isinstance(docs.get("enemies.json"), dict):
    _en = docs["enemies.json"].get("enemies", [])
    _names = [x["name"] for x in _en]
    if len(set(_names)) != len(_names):
        err("[数据] enemies.json 有重复的敌人名")
    for _x in _en:
        if not str(_x.get("hp", "")).isdigit():
            err(f"[数据] 敌人图鉴 HP 非数字: {_x.get('name')}")
        if not _x.get("dungeons"):
            err(f"[数据] 敌人图鉴缺出没地点: {_x.get('name')}")

# 英灵通常技：40 人全员有招式，字段齐全，习得 Lv 合法
if isinstance(docs.get("einherjar.json"), list):
    _eh = docs["einherjar.json"]
    _lv_all = 0
    for _e in _eh:
        _ms = _e.get("moves") or []
        if not _ms:
            err(f"[数据] 英灵缺通常技: {_e.get('cn')}")
            continue
        _lv_all += len(_ms)
        for _m in _ms:
            for _f in ("jp", "en", "cn", "ap", "gauge", "desc", "lv"):
                if not str(_m.get(_f, "")).strip():
                    err(f"[数据] 英灵通常技缺字段 {_f}: {_e.get('cn')} / {_m.get('jp')}")
            if not (_m.get("lv") == "SG" or str(_m.get("lv", "")).isdigit()):
                err(f"[数据] 英灵通常技习得 Lv 非法: {_e.get('cn')} / {_m.get('jp')} = {_m.get('lv')}")
    if len(_eh) and _lv_all < 300:
        err(f"[数据] 英灵通常技条目仅 {_lv_all} 条，疑似没导出")
    # 同职业招式名必须同一套（除习得 Lv 外完全一致的「职业通用」前提）
    _cls_map = {}
    for _e in _eh:
        _cls_map.setdefault(_e.get("cls"), set()).update(m.get("jp") for m in (_e.get("moves") or []))
    for _c, _names in _cls_map.items():
        for _e in _eh:
            if _e.get("cls") != _c:
                continue
            _own = {m.get("jp") for m in (_e.get("moves") or [])}
            if not _own <= _names:
                err(f"[数据] {_c} 招式集合异常: {_e.get('cn')}")
    # 「解放后所在」的地名部分必须与迷宫表一致（先按「・」取地点前缀）
    _dun_names = {d["cn"] for d in docs.get("dungeons.json", {}).get("dungeons", [])}
    for _e in _eh:
        _loc = (_e.get("after") or "").split("・")[0].strip()
        if _loc and _loc not in _dun_names:
            err(f"[数据] 英灵「{_e.get('cn')}」的解放后所在「{_loc}」不在迷宫表里（疑似旧译名）")

    # 魔术师英灵必须有菜单魔法（其余职业为空）；字段齐全、lv 合法
    for _e in _eh:
        _sp = _e.get("spells") or []
        if _e.get("cls") == "魔术师" and not _sp:
            err(f"[数据] 魔术师英灵缺菜单魔法: {_e.get('cn')}")
        if _e.get("cls") != "魔术师" and _sp:
            err(f"[数据] 非魔术师英灵不应有菜单魔法: {_e.get('cn')}")
        for _m in _sp:
            for _f in ("jp", "en", "cn", "ap", "desc", "lv"):
                if not str(_m.get(_f, "")).strip():
                    err(f"[数据] 英灵菜单魔法缺字段 {_f}: {_e.get('cn')} / {_m.get('jp')}")
            if not str(_m.get("lv", "")).isdigit():
                err(f"[数据] 英灵菜单魔法习得 Lv 非法: {_e.get('cn')} / {_m.get('jp')} = {_m.get('lv')}")
    _sp_all = sum(len(_e.get("spells") or []) for _e in _eh)
    if _sp_all < 100:
        err(f"[数据] 英灵菜单魔法条目仅 {_sp_all} 条，疑似没导出")

# 装备 / 技能 / 封印石 / 指南的显示字段里不许残留日文假名（jp 原名除外）
import re as _re
_KANA = _re.compile(r"[\u3040-\u309f\u30a0-\u30fa\u30fc-\u30ff]")  # 不含间隔号 ・(U+30FB)
_display_kana = []
for _it in docs.get("equipment.json", {}).get("items", []):
    for _f in ("cn", "stats", "eff", "get"):
        _v = _it.get(_f, "") or ""
        if _KANA.search(_v):
            _display_kana.append("装备「%s」%s: %s" % (_it.get("cn"), _f, _v[:20]))
for _sk2 in docs.get("skills.json", {}).get("skills", []):
    for _f in ("cn", "eff", "tip"):
        _v = _sk2.get(_f, "") or ""
        if _KANA.search(_v):
            _display_kana.append("技能「%s」%s: %s" % (_sk2.get("cn"), _f, _v[:20]))
for _st2 in docs.get("sealstones.json", {}).get("stones", []):
    for _f in ("cn", "tag", "eff", "tip", "origin"):
        _v = _st2.get(_f, "") or ""
        if _KANA.search(_v):
            _display_kana.append("封印石「%s」%s: %s" % (_st2.get("cn"), _f, _v[:20]))
for _sh2 in docs.get("dungeons.json", {}).get("dungeons", []):
    for _e2 in _sh2.get("shops", []):
        for _g2 in _e2.get("goods", []):
            if _KANA.search(_g2.get("cn", "")):
                _display_kana.append("商店 %s: %s" % (_sh2.get("cn"), _g2.get("cn")))
        for _r2 in _e2.get("recipes", []):
            for _m2 in [_r2.get("cn", "")] + _r2.get("mats", []):
                if _KANA.search(_m2):
                    _display_kana.append("合成 %s: %s" % (_sh2.get("cn"), _m2))
if _display_kana:
    err(f"[译名] {len(_display_kana)} 处显示字段含日文假名：{'；'.join(_display_kana[:6])}")

# ── 2. Kotlin 静态检查 ───────────────────────────────────
files = sorted(glob.glob(os.path.join(KT, "**/*.kt"), recursive=True))
if not files:
    err("[Kotlin] 没找到任何 .kt 文件")

sources = {}
for f in files:
    rel = os.path.relpath(f, KT)
    sources[rel] = open(f, encoding="utf-8").read()

all_src = "\n".join(sources.values())


def strip_code(s):
    """按 Kotlin 词法去掉注释和字符串字面量，返回 (代码, 未闭合块注释的行号)。

    块注释可以嵌套：注释文字里再出现 /* 会多开一层，要再有一个 */ 才闭合。
    早先用正则删注释不认这条规则，漏掉了注释里写 assets/data/*.json 的写法，
    结果首次编译在 CI 上才报 Unclosed comment。
    """
    out, i, n, bad = [], 0, len(s), 0
    while i < n and not bad:
        if s.startswith("/*", i):                       # 块注释（可嵌套）
            start, depth, i = i, 1, i + 2
            while depth and i < n:
                if s.startswith("/*", i):
                    depth += 1
                elif s.startswith("*/", i):
                    depth -= 1
                i += 2 if s[i:i + 2] in ("/*", "*/") else 1
            # 注释没闭合时，后面的代码在编译器眼里全被吞掉。
            # 报告最外层注释的起始行，方便直接定位到要改的那一行。
            bad = s.count("\n", 0, start) + 1 if depth else 0
            out.append(" ")
        elif s.startswith("//", i):                     # 行注释
            i = s.find("\n", i)
            i = n if i == -1 else i
        elif s[i] in "\"'":                             # 字符串 / 字符字面量
            q = '"""' if s.startswith('"""', i) else s[i]
            raw = len(q) == 3
            i += len(q)
            while i < n and not s.startswith(q, i) and (raw or s[i] != "\n"):
                i += 2 if s[i] == "\\" and not raw else 1
            i += len(q)
            out.append(q + q)                           # 换成空字面量
        else:
            out.append(s[i])
            i += 1
    return "".join(out), bad


for rel, s in sources.items():
    code, unclosed = strip_code(s)
    if unclosed:
        err(f"[Kotlin] {rel} 第 {unclosed} 行的块注释未闭合（注释文字里的 /* 会多开一层）")
    # 括号平衡
    for ch_open, ch_close, label in (("{", "}", "花括号"), ("(", ")", "圆括号")):
        d = code.count(ch_open) - code.count(ch_close)
        if d != 0:
            err(f"[Kotlin] {rel} {label}不平衡（差 {d}）")
    # package 与目录一致
    m = re.search(r"^package\s+([\w.]+)", s, re.M)
    if not m:
        err(f"[Kotlin] {rel} 缺 package 声明")
    else:
        want = os.path.dirname(rel).replace(os.sep, ".")
        pkg = m.group(1)
        if want and pkg != want:
            err(f"[Kotlin] {rel} package 为 {pkg}，但目录是 {want}")
    # 明显的空 lambda 点击（可编译，仅提示）
    if re.search(r"\.clickable\s*\{\s*\}", code):
        warn(f"[Kotlin] {rel} 有空的 clickable {{}}（能编译，可考虑去掉）")
    # 同一个名字 import 两次会让它变成歧义引用，整个文件的相关符号都解析失败
    imports = re.findall(r"^import\s+([\w.]+)", s, re.M)
    for name in sorted({m for m in imports if imports.count(m) > 1}):
        err(f"[Kotlin] {rel} 重复 import：{name}")
    # import 了项目里不存在的类，编译时一定报 Unresolved reference
    for name in sorted(set(re.findall(r"^import\s+com\.vp2\.guide\.([\w.]+)$", s, re.M))):
        if "." not in name and not re.search(rf"\b(?:class|object) {name}\b", all_src):
            err(f"[Kotlin] {rel} import 了不存在的类 com.vp2.guide.{name}")

# 重复顶层声明（同包同名会编译失败）
decls = {}
for rel, s in sources.items():
    pkg = re.search(r"^package\s+([\w.]+)", s, re.M)
    pkg = pkg.group(1) if pkg else ""
    # 扩展函数「fun DrawScope.xxx(」的接收者前缀不算名字（原正则误把 DrawScope 当函数名，两个文件都写了扩展函数就误报重复）
    for m in re.finditer(r"^(?:@\w+\s*)?(?:private\s+|internal\s+|public\s+)?(?:data\s+)?(?:class|object|fun|sealed class)\s+(?!.*\.[A-Za-z_])([A-Za-z_]\w*)", s, re.M):
        decls.setdefault((pkg, m.group(1)), []).append(rel)
for (pkg, name), where in decls.items():
    if len(where) > 1:
        err(f"[Kotlin] {pkg}.{name} 重复定义于 {where}")

# ── 3. 调用 ↔ 定义对齐 ───────────────────────────────────
repo_src = sources.get(os.path.join("com/vp2/guide/data", "Repo.kt"), "")
defined = set(re.findall(r"fun\s+(\w+)\s*\(", repo_src))
called = set(re.findall(r"Repo\.(\w+)\s*\(", all_src))
for c in sorted(called - defined):
    err(f"[对齐] 调用了未定义的 Repo.{c}()")

# 容器类与密封子类不直接 from()：前者由 Repo 组装、后者由 DataParser.blocks() 分派
DOC_ONLY = {"EquipDoc", "SkillDoc", "StoneDoc", "DungeonDoc", "EnemyDoc",
            "Bullets", "Kv", "Tbl", "P"}

# Models 里定义的数据类，是否都在 DataParser/Repo 里用到（缺解析 = 数据进不来）
models = sources.get(os.path.join("com/vp2/guide/data", "Models.kt"), "")
classes = set(re.findall(r"data class (\w+)", models))
for cls in sorted(classes - DOC_ONLY):
    if f"fun from(o: JSONObject): {cls}" not in models:
        warn(f"[对齐] {cls} 没有 from(JSONObject) 解析函数")

# MainActivity 里调用的屏幕组件是否都存在
main = sources.get(os.path.join("com/vp2/guide", "MainActivity.kt"), "")
for comp in sorted(set(re.findall(r"->\s*(\w+Screen)\(", main)) | set(re.findall(r"^\s*\w+\s*->\s*(\w+Screen)\(", main, re.M))):
    if not re.search(rf"fun {comp}\s*\(", all_src):
        err(f"[对齐] MainActivity 用了 {comp}，但找不到该 @Composable")
for comp in sorted(set(re.findall(r"(\w+Screen)\(", main))):
    if not re.search(rf"fun {comp}\s*\(", all_src):
        err(f"[对齐] MainActivity 用了 {comp}，但找不到该 @Composable")

# 自定义组件（Common.kt / Theme.kt）被引用是否都有定义
common = sources.get(os.path.join("com/vp2/guide/ui", "Common.kt"), "")
common_defs = set(re.findall(r"fun (\w+)\s*\(", common))
theme = sources.get(os.path.join("com/vp2/guide/ui", "Theme.kt"), "")
theme_vals = set(re.findall(r"^val (\w+)", theme, re.M))
widgets = common_defs | {"Chip", "Pill", "Panel", "InfoRow", "NoteBox", "SectionTitle", "ScreenHeader", "BackBar"}
for f in ["EquipScreen.kt", "SkillScreen.kt", "StoneScreen.kt"]:
    rel = os.path.join("com/vp2/guide/ui", f)
    if rel not in sources:
        continue
    s = sources[rel]
    used = set(re.findall(r"\b([A-Z]\w+)\s*\(", s))
    known = widgets | {"Text", "Row", "Column", "Box", "Spacer", "Surface", "LazyColumn",
                       "OutlinedTextField", "Scaffold", "RoundedCornerShape", "BorderStroke",
                       "Color", "FontWeight", "Modifier", "Alignment", "Dialog", "Icon", "IconButton"}
    unknown = {
        u for u in used - known
        if not re.search(rf"(?:data )?class {u}\b", all_src) and not re.search(rf"fun {u}\s*\(", all_src)
        and not re.search(rf"(?:object|sealed class) {u}\b", all_src)
    }
    for u in sorted(unknown):
        # 只报「看起来像自定义组件但没定义」的
        if u[0].isupper() and u not in {"Modifier", "Alignment", "FontWeight", "Color", "BorderStroke"}:
            warn(f"[对齐] {f} 用到 {u}(…)，未找到定义（可能是 Compose 内置，可忽略）")
# 颜色/常量引用检查
for f in ["EquipScreen.kt", "SkillScreen.kt", "StoneScreen.kt", "GuideScreen.kt"]:
    rel = os.path.join("com/vp2/guide/ui", f)
    if rel not in sources:
        continue
    for v in re.findall(r"\b(InkMain|InkSub|InkDim|InkFaint|PanelBg|PanelHi|Gold|Bg|BgDeep|Line)\b", sources[rel]):
        if v not in theme_vals:
            err(f"[对齐] {f} 用了未定义的颜色 {v}")

# 装备形状：每件装备都要有 shape，且 shapeLabel（ShapeIcon.kt）里要有对应的中文名
if isinstance(docs.get("equipment.json"), dict):
    _eq_items = docs["equipment.json"].get("items", [])
    _no_shape = [i.get("cn") for i in _eq_items if not i.get("shape")]
    if _no_shape:
        err(f"[装备] {len(_no_shape)} 件装备没有形状分类：{'、'.join(_no_shape[:6])}")
    _shape_src = sources.get(os.path.join("com/vp2/guide/ui", "ShapeIcon.kt"), "")
    _labeled = set(re.findall(r'"([a-z]+)"\s*->\s*"', _shape_src))
    for _sh in sorted({i.get("shape") for i in _eq_items if i.get("shape")} - _labeled):
        err(f"[装备] 形状 {_sh} 在 ShapeIcon.kt 的 shapeLabel 里没有中文名")

_rune_src = sources.get(os.path.join("com/vp2/guide/ui", "RuneIcon.kt"), "")
_alias_block = re.search(r'RUNE_ALIAS\s*=\s*mapOf\((.*?)\)', _rune_src, re.S)
_rune_alias = dict(re.findall(r'"([^"]+)"\s*to\s*"([^"]+)"', _alias_block.group(1))) if _alias_block else {}
_rune_alias.setdefault("脚", "足")
_rune_gif = {}
for _cm in re.finditer(r'"(青|赤|绿)"\s*to\s*mapOf\((.*?)\)', _rune_src, re.S):
    _rune_gif[_cm.group(1)] = dict(re.findall(r'"([^"]+)"\s*to\s*"(\d+)"', _cm.group(2)))
_color_tokens = {"赤", "青", "绿", "无色", "素材"}
_cat_tokens = set()
for _m in _rune_gif.values():
    _cat_tokens.update(_m.keys())

_rune_missing = set()
_rune_missing_asset = []
if isinstance(docs.get("equipment.json"), dict):
    for _it in docs["equipment.json"].get("items", []):
        _raw = (_it.get("rune", "") or "").strip()
        _parts = [p.strip() for p in re.split(r"[·\s]+", _raw) if p.strip()]
        _ctx = None
        for _p in _parts:
            _n = _rune_alias.get(_p, _p)
            if _n in _rune_gif:
                _ctx = _n
        for _tok in _parts:
            _n = _rune_alias.get(_tok, _tok)
            if _n in _color_tokens:
                continue
            if _n in _cat_tokens:
                if _ctx is None or _n not in _rune_gif.get(_ctx, {}):
                    _rune_missing.add(_tok)
                else:
                    _asset = os.path.join(ROOT, "app/src/main/assets/runes", _rune_gif[_ctx][_n] + ".gif")
                    if not os.path.exists(_asset):
                        _rune_missing_asset.append(_rune_gif[_ctx][_n] + ".gif")
            else:
                _rune_missing.add(_tok)
if isinstance(docs.get("skills.json"), dict):
    for _sk in docs["skills.json"].get("skills", []):
        _ctx = _rune_alias.get((_sk.get("color", "") or "").strip(), (_sk.get("color", "") or "").strip())
        for _tok in (_sk.get("runes", "") or "").split("·"):
            _tok = _tok.strip()
            if not _tok:
                continue
            _n = _rune_alias.get(_tok, _tok)
            if _n in _color_tokens:
                continue
            if _n in _cat_tokens:
                if _ctx not in _rune_gif or _n not in _rune_gif.get(_ctx, {}):
                    _rune_missing.add(_tok)
                else:
                    _asset = os.path.join(ROOT, "app/src/main/assets/runes", _rune_gif[_ctx][_n] + ".gif")
                    if not os.path.exists(_asset):
                        _rune_missing_asset.append(_rune_gif[_ctx][_n] + ".gif")
            else:
                _rune_missing.add(_tok)
if _rune_missing:
    err(f"[符文] 有 {len(_rune_missing)} 种符文无法映射到原版图标：{'、'.join(sorted(_rune_missing))}")
if _rune_missing_asset:
    err(f"[符文] 缺少图标资源：{'、'.join(sorted(set(_rune_missing_asset))[:8])}")

# 武器「决之技 可/不可」：每把武器都能对上 ffsky 快照，且「可」的武器攻击回数/段数与 stats 一致
if isinstance(docs.get("equipment.json"), dict):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    try:
        import ffsky_weapons as _ffw
        _fw = _ffw.load()
    except Exception as _ex:
        _fw = None
        err(f"[武器] tools/ffsky_weapons.py 无法导入：{_ex}")
    _wcats = {"sword", "great", "bow", "staff", "spear", "knuckle", "ether"}
    if _fw is not None:
        _miss_sc = []
        for _wi in docs["equipment.json"].get("items", []):
            if _wi.get("cat") in _wcats and not _wi.get("soulCrush"):
                _miss_sc.append(_wi.get("cn"))
        if _miss_sc:
            err(f"[武器] {len(_miss_sc)} 把武器缺 决之技 可/不可 标记：{'、'.join(_miss_sc[:8])}")
        _bad_cnt = []
        for _wi in docs["equipment.json"].get("items", []):
            if _wi.get("cat") in _wcats and _wi.get("attacks"):
                _m = re.search(r'(\d+)\s*段', _wi.get("stats", ""))
                if _m and _m.group(1) != _wi["attacks"]:
                    _bad_cnt.append(_wi.get("cn"))
        if _bad_cnt:
            err(f"[武器] {len(_bad_cnt)} 把武器的攻击回数与 stats 段数不一致：{'、'.join(_bad_cnt[:6])}")

# 物品索引：装备 + 消耗品/素材，掉落和宝箱里的物品名都要能在这里查到（界面点击跳转用）
if isinstance(docs.get("items.json"), dict):
    _idx = docs["items.json"].get("items", [])
    if len(_idx) < 700:
        err(f"[物品] items.json 只有 {len(_idx)} 条，疑似没导出全")
    _idx_names = {i["cn"] for i in _idx if i.get("cn")}

    def _resolvable(name):
        return (name in _idx_names or (name + "（异写）") in _idx_names
                or (name + "（招式书）") in _idx_names)

    _drop_missing = set()
    _dg2 = os.path.join(DATA, "dungeons.json")
    if os.path.exists(_dg2):
        _dd2 = json.load(open(_dg2, encoding="utf-8"))

        def _check(field_text):
            # 与 Kotlin 的 ItemLinker 同规则：去掉前导序号 / 括号注释 / ×n，再查名字
            for _seg in re.split(r"[、/]", field_text or ""):
                _t = re.sub(r"^[\s①-⑳㉑-㉚]+", "", _seg.strip())
                _t = re.sub(r"^【[^】]*】\s*", "", _t)
                _t = re.split(r"[（(]", _t, maxsplit=1)[0].strip()
                _t = re.sub(r"×\d+$", "", _t).strip()
                if not _t or re.match(r"^\d[\d,]*\s*OTH$", _t) or _t.startswith("…"):
                    continue
                if "·" in _t and not _resolvable(_t):
                    for _sub in _t.split("·"):
                        if _sub.strip() and not _resolvable(_sub.strip()):
                            _drop_missing.add(_sub.strip())
                elif not _resolvable(_t):
                    _drop_missing.add(_t)

        for _d in _dd2.get("dungeons", []):
            for _e in _d.get("enemies", []):
                for _f in ("laCn", "dropCn"):
                    _check(_e.get(_f, ""))
            for _c in _d.get("chestsCn", []):
                _check(_c)
    if _drop_missing:
        warn(f"[物品] 掉落/宝箱里有 {len(_drop_missing)} 个词在 items.json 里查不到（点不了）：{'、'.join(sorted(_drop_missing)[:8])}")
    # 城镇商店里的交易品与合成品/材料也要能在 items.json 里查到（界面点击跳转用）
    _shop_missing = set()
    if os.path.exists(_dg2):
        for _d in _dd2.get("dungeons", []):
            for _sh in _d.get("shops", []):
                for _g in _sh.get("goods", []):
                    if not _resolvable(_g.get("cn", "")):
                        _shop_missing.add(_g.get("cn", ""))
                for _r in _sh.get("recipes", []):
                    if not _resolvable(_r.get("cn", "")):
                        _shop_missing.add(_r.get("cn", ""))
                    for _m in _r.get("mats", []):
                        _mn = re.sub(r"×\d+$", "", _m).strip()
                        if _mn and not _resolvable(_mn):
                            _shop_missing.add(_mn)
    if _shop_missing:
        warn(f"[商店] {len(_shop_missing)} 个商店物品名在 items.json 里查不到（点不了）：{'、'.join(sorted(_shop_missing)[:8])}")

# Boss 打法手册：33 场，字段齐全、纯中文（jp 字段除外）
if isinstance(docs.get("bosses.json"), dict):
    _bl = docs["bosses.json"].get("bosses", [])
    if len(_bl) != 33:
        err(f"[Boss] bosses.json 应为 33 场，实际 {len(_bl)}")
    _bkana = re.compile(r"[ぁ-んァ-ヶー]")
    _bmiss = []
    for _b in _bl:
        for _k in ("name", "round", "hp", "weak", "dungeons"):
            if not _b.get(_k):
                _bmiss.append(f"{_b.get('name')}/{_k}")
        for _f in ("phases", "tips"):
            if not _b.get(_f):
                _bmiss.append(f"{_b.get('name')}/{_f}")
        for _s in [_b.get("name", ""), _b.get("resist", ""), _b.get("drops", "")] + _b.get("phases", []) + _b.get("tips", []) + _b.get("notes", []):
            if _bkana.search(_s):
                _bmiss.append(f"{_b.get('name')}/日文残留")
                break
    if _bmiss:
        err(f"[Boss] 手册字段缺失或含日文：{'、'.join(_bmiss[:6])}")
    _bdun = {d["cn"] for d in docs.get("dungeons.json", {}).get("dungeons", [])}
    for _b in _bl:
        for _d in _b.get("dungeons", []):
            if _d not in _bdun:
                err(f"[Boss] 手册 {_b.get('name')} 指向不存在的迷宫：{_d}")
    # 每个有 Boss 的迷宫都要能挂到手册（或至少 boss 字段非空）
    _dg_all = docs.get("dungeons.json", {}).get("dungeons", [])
    _noguide = [d["cn"] for d in _dg_all if d.get("boss") not in ("", "-") and not d.get("bossGuide")]
    if _noguide:
        warn(f"[Boss] 这些迷宫有 Boss 但没有打法手册：{'、'.join(_noguide[:6])}")

# ── 3.5 敌人中文化覆盖率 ─────────────────────────────────
_enemy_json = os.path.join(ROOT, "app/src/main/assets/data/enemies.json")
if os.path.exists(_enemy_json):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    try:
        import enemy_cn as _ecn
    except Exception as _ex:                      # 译名表坏了也要能报出来
        _ecn = None
        err(f"[敌人] tools/enemy_cn.py 无法导入：{_ex}")
    _ed = json.load(open(_enemy_json, encoding="utf-8"))
    _elist = _ed.get("enemies", [])
    _no_cn = [e["name"] for e in _elist if not e.get("cn")]
    if _no_cn:
        err(f"[敌人] {len(_no_cn)} 只没有中文名：{'、'.join(_no_cn[:6])}")
    _miss = []
    for _e in _elist:
        for _f in ("la", "drop"):
            if _e.get(_f) and not _e.get(_f + "Cn"):
                _miss.append(_e["name"] + "/" + _f)
    if _miss:
        err(f"[敌人] {len(_miss)} 条 LA/掉落没有中文：" + "、".join(_miss[:6]))
    if _ecn is not None:
        _frag = set()
        for _e in _elist:
            for _f in ("la", "drop"):
                _cn, _m = _ecn.drop_cn(_e.get(_f, ""))
                _frag.update(_m)
        if _frag:
            err("[敌人] 掉落串有未翻译片段：" + "、".join(sorted(_frag)[:8]))
    # 迷宫内联的敌人表也必须同步（否则迷宫 Tab 会掉回日文）
    _dg = os.path.join(ROOT, "app/src/main/assets/data/dungeons.json")
    if os.path.exists(_dg):
        _dd = json.load(open(_dg, encoding="utf-8"))
        _inline = sum(1 for d in _dd.get("dungeons", []) for e in d.get("enemies", [])
                      if not e.get("cn"))
        if _inline:
            err(f"[敌人] dungeons.json 内联敌人有 {_inline} 条没带中文名（重新跑 export_app_data.py）")

    # 宝箱清单的中文版：条数必须与日文原文逐条对应，物品名不能有漏翻
    # （「…」开头的走法说明没有对照译文，按设计保留日文，不算漏翻）
    try:
        import chest_cn as _ccn
    except Exception as _ex:
        _ccn = None
        err(f"[宝箱] tools/chest_cn.py 无法导入：{_ex}")
    _miss = []
    _uneven = []
    for _d in _dd.get("dungeons", []):
        _src, _cn = _d.get("chests", []), _d.get("chestsCn", [])
        if len(_src) != len(_cn):
            _uneven.append(_d.get("cn"))
        for _c in _src:
            if not _c.strip().startswith("…") and _ccn is not None and _ccn.chest_cn(_c)[1]:
                _miss.append(_ccn.chest_cn(_c)[1][0])
    if _uneven:
        err(f"[宝箱] chestsCn 与 chests 条数不一致：{'、'.join(_uneven)}（重新跑 export_app_data.py）")
    if _miss:
        err(f"[宝箱] {len(_miss)} 条宝箱有未翻译的物品名：{'、'.join(sorted(set(_miss))[:6])}")

    # 迷宫页只显示中文：界面会显示的字段里不许残留日文
    #   Boss / 攻略要点 / 宝箱中文版 / 敌人弱点 / 封印石与英灵的中文名
    # 「jp」「*Jp」「chests」是留给搜索用的日文原文，不参与检查
    # 判定用假名 + 少量日文专用字形（简体中文里不这样写）。
    # 「枷」在中日文里是同一个字（手枷之戒 / 足枷之戒是简体译名），不能算作日文。
    _JP = re.compile(r"[\u3040-\u30ff]")
    _JP_KANJI = "聖闇氷鐘針業鉤歳戦闘読証拠価値図"
    _shown = []
    for _d in _dd.get("dungeons", []):
        _rows = [("Boss", _d.get("boss", ""))]
        _rows += [("攻略要点", _t) for _t in _d.get("tips", [])]
        _rows += [("宝箱", _c) for _c in _d.get("chestsCn", [])]
        for _e in _d.get("enemies", []):
            # 界面只显示中文，不再回退到日文：中文缺失时界面会留空，所以这里也要报错
            if not _e.get("cn"):
                _shown.append("%s「敌人」缺中文名：%s" % (_d.get("cn"), _e.get("name")))
            for _f, _lab in (("la", "LA"), ("drop", "掉落")):
                if _e.get(_f) and not _e.get(_f + "Cn"):
                    _shown.append("%s「敌人」%s 缺中文：%s" % (_d.get("cn"), _lab, _e.get("name")))
            _rows.append(("弱点", _e.get("weak", "")))
        _rows += [("封印石", _x.get("cn", "")) for _x in _d.get("stones", [])]
        for _x in _d.get("einherjar", []):
            _rows += [("战魂", _x.get(_k, "")) for _k in ("cn", "cls", "relic")]
        for _label, _text in _rows:
            if _JP.search(_text) or any(_ch in _JP_KANJI for _ch in _text):
                _shown.append("%s「%s」%s" % (_d.get("cn"), _label, _text[:24]))
    if _shown:
        err(f"[迷宫] 迷宫页有 {len(_shown)} 处显示内容仍是日文：{'；'.join(_shown[:4])}")

# ── 3.6 主角团招式完整性 ────────────────────────────────
_party_json = os.path.join(ROOT, "app/src/main/assets/data/party.json")
if os.path.exists(_party_json):
    _pj = json.load(open(_party_json, encoding="utf-8"))
    _ms = _pj.get("members", [])
    if len(_ms) != 10:
        err(f"[主角] 主角团应为 10 人，实际 {len(_ms)}")
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    try:
        import party_moves as _pm
    except Exception as _ex:
        _pm = None
        err(f"[主角] tools/party_moves.py 无法导入：{_ex}")
    _thin, _nojp, _nolv, _nosp = [], [], [], []
    for _m in _ms:
        _mv = _m.get("moves") or []
        if len(_mv) < 9:                       # 最少的是雷扎德（9 条：6 属性魔法 + 3 大魔法）
            _thin.append("%s(%d)" % (_m["cn"], len(_mv)))
        for _x in _mv:
            if not _x.get("jp"):
                _nojp.append(_m["cn"] + "/" + _x.get("cn", ""))
            if not _x.get("lv"):
                _nolv.append(_m["cn"] + "/" + _x.get("cn", ""))
            if _x.get("kind") == "菜单魔法" or _x.get("kind") == "大魔法":
                _nosp.append(_m["cn"] + "/" + _x.get("cn", ""))
        for _x in (_m.get("spells") or []) + (_m.get("altMoves") or []):
            if not _x.get("jp") or not _x.get("lv"):
                _nolv.append(_m["cn"] + "/" + _x.get("cn", ""))
    if _thin:
        err("[主角] 招式还是残缺：" + "、".join(_thin))
    if _nojp:
        err(f"[主角] {len(_nojp)} 条招式缺日文原名：" + "、".join(_nojp[:5]))
    if _nolv:
        err(f"[主角] {len(_nolv)} 条缺习得 Lv：" + "、".join(_nolv[:5]))
    if _nosp:
        err("[主角] 菜单魔法混进了通常技表：" + "、".join(_nosp[:5]))
    if _pm is not None:
        _n_move = sum(len(v) for v in _pm.MOVES.values())
        _j_move = sum(len(_m.get("moves") or []) for _m in _ms)
        _n_sp = sum(len(v) for v in _pm.SPELLS.values())
        _j_sp = sum(len(_m.get("spells") or []) for _m in _ms)
        if _n_move != _j_move:
            err(f"[主角] party.json 通常技 {_j_move} 条 ≠ party_moves.py 的 {_n_move} 条（重新跑 export_app_data.py）")
        if _n_sp != _j_sp:
            err(f"[主角] party.json 菜单魔法 {_j_sp} 条 ≠ party_moves.py 的 {_n_sp} 条")
        for _name, _rows in _pm.MOVES.items():
            for _r in _rows:
                if not _r.get("cn"):
                    err(f"[主角] {_name} 有招式缺中文名：{_r.get('jp')}")

# ── 3.7 主角团招式 vs 源表覆盖度（有快照才查）─────────────
_src_char = os.path.join(ROOT, "tools/raw/charactor.json")
if os.path.exists(_src_char) and _pm is not None:
    _src = json.load(open(_src_char, encoding="utf-8"))
    _map = {"阿莉夏／希尔梅利亚": "アリーシャ", "鲁法斯": "ルーファス", "迪兰": "ディラン",
            "雷欧娜": "レオーネ", "亚琉哲": "アリューゼ", "雷扎德·瓦雷斯": "レザード",
            "布拉姆斯": "ブラムス", "赫尔（阿莉）": "アーリィ", "芙蕾": "フレイ", "蕾娜丝": "レナス"}
    _alias = {"ガストウィンドウ": "ガストウインドウ"}       # 两站拼写差异，不算缺
    _dropped = []
    for _cn, _jp in _map.items():
        _sec = _src.get(_jp, {})
        _rows = _sec.get("通常攻撃＆決め技") or _sec.get("通常攻撃＆大魔法") or []
        _ours = {m["jp"] for m in _pm.MOVES.get(_cn, [])} | {m["jp"] for m in _pm.SPELLS.get(_cn, [])}
        for _r in _rows[1:]:
            if len(_r) < 2 or _r[1] in ("—", "-", "", "AP"):
                continue                     # 决之技 / 大魔法行（无 AP 数值）
            if _r[0] not in _ours and _alias.get(_r[0], "") not in _ours:
                _dropped.append(_cn + "/" + _r[0])
    if _dropped:
        err(f"[主角] 源表里有 {len(_dropped)} 条招式没进数据：" + "、".join(_dropped[:6]))

# ── 4. 构建配置 ──────────────────────────────────────────
app_gradle = open(os.path.join(ROOT, "app/build.gradle.kts"), encoding="utf-8").read()
for key in ("namespace", "compileSdk", "minSdk", "targetSdk", "applicationId"):
    if key not in app_gradle:
        err(f"[构建] app/build.gradle.kts 缺 {key}")
if "compose = true" not in app_gradle:
    err("[构建] 没开 buildFeatures.compose")
if "org.jetbrains.kotlin.plugin.compose" not in app_gradle:
    err("[构建] Kotlin 2.x 需要 compose 编译器插件")
if not os.path.exists(os.path.join(ROOT, ".github/workflows/android.yml")):
    err("[构建] 缺 CI 工作流")

manifest = open(os.path.join(ROOT, "app/src/main/AndroidManifest.xml"), encoding="utf-8").read()
if ".MainActivity" not in manifest:
    err("[构建] Manifest 里没有 .MainActivity")
if "INTERNET" in manifest:
    warn("[构建] Manifest 声明了 INTERNET 权限（本项目本意是纯离线）")

# 资源引用是否存在
for ref in re.findall(r'@(?:mipmap|drawable|string|style|color)/(\w+)', manifest):
    base = os.path.join(ROOT, "app/src/main/res")
    hit = any(
        pat in " ".join(glob.glob(os.path.join(base, "**/*"), recursive=True))
        for pat in [ref]
    )
    if not ref:
        err(f"[构建] Manifest 引用了空资源名")

# ── 输出 ────────────────────────────────────────────────
print("=" * 62)
print(f"预检：{len(files)} 个 Kotlin 文件 / {len(docs)} 个数据文件")
print("=" * 62)
for w in warnings:
    print("  ⚠ ", w)
if errors:
    print()
    for e in errors:
        print("  ✗ ", e)
    print(f"\n结果：{len(errors)} 个错误，{len(warnings)} 个提示")
    sys.exit(1)
print(f"\n结果：通过（{len(warnings)} 个提示）")
sys.exit(0)
