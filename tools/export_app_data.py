# -*- coding: utf-8 -*-
"""从 build.py 的战魂/主角数据导出 Android App 用的 JSON（单一数据源）"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B   # 导入即会重新生成 HTML/CSV（幂等）
import enemy_cn as _ecn_get   # 入手途径里的日文怪物名 → 中文（武器导出时要用，提前导入）

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "app", "src", "main", "assets", "data"))
os.makedirs(OUT, exist_ok=True)

# ---------- 1. 英灵 ----------
einherjar = []
for i, d in enumerate(B.D, 1):
    einherjar.append({
        "id": i, "cn": d["cn"], "en": d["en"], "jp": d["jp"], "cls": d["cls"],
        "dungeon": d["dun"], "relic": d["relic"], "prob": d["prob"],
        "years": d["year"], "skill": d["skill"], "resist": d["resist"],
        "gm": d["gm"], "after": d["after"],
        "itemA": d["items"][0], "itemB": d["items"][1], "itemC": d["items"][2],
        "conv": d["conv"], "note": d["note"],
    })

# ---------- 2. 主角团 ----------
# skill＝初始技能（习得済スキル），取自 tools/raw/charactor.html 的青珠之星角色页；无则写「无初始技能」
# ── 译名统一到 VP2 汉化版写法（见 tools/name_map.py）─────────────
from name_map import RENAME as _NAME_RENAME, fix as _name_fix, CHAR_AKA

for _e in einherjar:
    _e["dungeon"] = _name_fix(_e["dungeon"])

# ── 英灵通常技（按职业通用，逐人习得 Lv 不同）────────────────────
import einherjar_moves as EM

_missing = []
for _e in einherjar:
    _ms = EM.moves_for(_e["cn"])
    if not _ms:
        _missing.append(_e["cn"])
    _e["moves"] = _ms
if _missing:
    raise SystemExit("英灵通常技缺数据：" + "、".join(_missing))

# ── 魔术师英灵的菜单魔法（其余职业为空表）─────────────────────
for _e in einherjar:
    _e["spells"] = EM.spells_for(_e["cn"])

def mv(lst):
    return [{"cn": m[0], "en": m[1], "ap": str(m[2]), "spec": m[3],
             "heat": str(B.heat_total(m[3])), "eff": m[4], "extra": m[5], "note": m[6]} for m in lst]

members = [
    {"cn": "阿莉夏／希尔梅利亚", "en": "Alicia / Silmeria", "cls": "轻战士（剑）",
     "join": "第 1 章开始", "leave": "不离队",
     "skill": "无初始技能（希尔梅利亚：再生治疗、真实之眼）",
     "sc": "尼伯龙根之裁·一（8 段／热量 +52，第 1～4 章）→ 尼伯龙根之裁·二（8 段／+58，第 5 章中段起）",
     "note": "输出中等，但功能无可替代：唯一能物质化英灵、唯一会用光子的人。最终形态「真·瓦尔基里」的尼伯龙根之裁·三（9 段／+64）无论排在连锁第几位都能把热量补回 100，是本作最强决之技。",
     "quote": "探索时把敌人结晶化后交换位置，可以当二段跳用，很多宝箱只能这样拿。",
     "moves": []},          # 招式统一由 party_moves.py 装配
    {"cn": "鲁法斯", "en": "Rufus", "cls": "弓战士（弓）",
     "join": "第 1 章　港镇佐鲁迪（Lv1，短弓／皮甲／皮手套，无初始技能）", "leave": "不离队",
     "skill": "无初始技能",
     "sc": "眩目烈焰·一（12 段／+66）→ 眩目烈焰·二（18 段／+76，第 5 章中段起）",
     "note": "公认本篇最强弓手。招式习得顺序极顺，18 段决之技＋高热量回复是无限连段的核心；唯一缺点是 Lv1 起步。",
     "quote": "半精灵，靠米德加德之戒不老不死——奥丁留着他只是为了当备用肉体。",
     "moves": []},
    {"cn": "迪兰", "en": "Dylan", "cls": "重战士（大剑）",
     "join": "第 1 章　王家地下道（物质化）", "leave": "第 4 章　与赫尔之战后（迪邦城）",
     "skill": "无初始技能（布拉姆斯会继承他习得的技能）",
     "sc": "狂暴怒击（6 段／+28）",
     "note": "前期会被英灵重战士压过，但高等级后是伤害最高的重战士。红莲迷宫再加入时等级＝离队时等级，提前练高他就是提前拿到最强重战。",
     "quote": "生前是 150 年前迪潘的重战士，对迪潘的忠诚近乎顽固；体内寄宿不死王布拉姆斯。",
     "moves": []},
    {"cn": "雷欧娜", "en": "Leone", "cls": "轻战士（剑）",
     "join": "第 3 章　塞尔德贝鲁克山岳遗迹", "leave": "第 3 章末（奉龙殿之后）",
     "skill": "紫炎控制（Spirit Control）",
     "sc": "崇高之角（16 段／+52）",
     "note": "10 招里 4 招 Lv1 就有（落日余晖／突进步／伏地斩／奇袭投掷），前期即战；但成长天花板低于塞蕾斯等英灵。真正价值在离队奖励——务必在第 3 章末前拉到 Lv40。",
     "quote": "真身是女武神赫尔，受奥丁之命跟踪希尔梅利亚找龙之宝珠。",
     "moves": []},
    {"cn": "亚琉哲", "en": "Arngrim", "cls": "重战士（大剑）",
     "join": "第 3 章　山岳遗迹 → 第 5 章末瓦尔哈拉再登场", "leave": "第 3 章末（红莲迷宫第 8 层可再加入）",
     "skill": "根性（Guts）",
     "sc": "终极爆裂（12 段／+46）",
     "note": "所有重战士中攻击成长最高，决之技也是重战士最强，适合决之技连携打法；单发倍率不如迪兰。离队前请练到 Lv40 拿 巴哈姆特之泪。",
     "quote": "狂野击破 对巨魔系特别有效，巨魔难打的时期几乎是解场神器。",
     "moves": []},
    {"cn": "雷扎德·瓦雷斯", "en": "Lezard Valeth", "cls": "魔术师（杖）",
     "join": "第 2 章　迪潘城脱出时", "leave": "第 4 章（与迪兰同时，赫尔之战后）",
     "skill": "无初始技能",
     "sc": "大地苏醒（炎属性・5 段／+35）",
     "note": "魔术师里菜单魔法最全（15 条：四属性范围＋强化＋即死＋全能力削弱），本篇唯一的成体系法师；离队奖励（贤者之石碎片／何蒙库鲁斯之种）也实用，值得练到 Lv45。",
     "quote": "本作登场的雷扎德来自未来，目的自始至终只有一个——蕾娜斯。",
     "moves": []},
    {"cn": "布拉姆斯", "en": "Brahms", "cls": "特殊（不死王）",
     "join": "第 5 章　由迪兰体内现身", "leave": "剧情后离队（红莲迷宫可再加入）",
     "skill": "强力打击、生命调整、断念、神杀＋继承迪兰已习得的技能",
     "sc": "血腥诅咒（21 段／+58）",
     "note": "全部招式以定点攻击为核心，「打上」特性极强，是唯一能把敌人稳定挑空反复追击的角色；出招普遍偏慢，按键不要连打。",
     "quote": "血雨是特殊攻击（暗属性魔法），伤害只吃 MAG 与等级——给他堆 MAG 比堆 ATK 更划算。",
     "moves": []},
    {"cn": "赫尔（阿莉）", "en": "Hrist", "cls": "枪兵（长枪）",
     "join": "第 6 章　雷扎德之塔（临时）", "leave": "打倒雷扎德后（红莲迷宫第 7 层可再加入）",
     "skill": "热度上升、快愈＋继承雷欧娜已习得的技能",
     "sc": "尼伯龙根之裁·二（8 段／+58）",
     "note": "唯一的枪兵，武器很长但只有枪尖有判定，敌人贴太近会打空。全角色 AGL 最高，闪避最优秀。",
     "quote": "浮空与吹飞招式多，所以「原力吸引」是必备的补救手段。",
     "moves": []},
    {"cn": "芙蕾", "en": "Freya", "cls": "特殊（战斗女神）",
     "join": "红莲迷宫（击破后加入）", "leave": "—",
     "skill": "英雄主义、真实之眼、巨人杀手",
     "sc": "以太突击（20 段／+46）",
     "note": "强不在单招伤害，而在「莫比乌斯滑行」几乎能接上任何招式的连协性，被公认为连击最强角色。",
     "quote": "「天罚」AP 42、16 段＝合计 160 点热量，是全游戏最贵的普通招式（他站作 14 段／140）。",
     "moves": []},
    {"cn": "蕾娜丝", "en": "Lenneth", "cls": "轻战士（剑）",
     "join": "红莲迷宫（击败奥丁后三女神分别加入）", "leave": "—",
     "skill": "英雄主义、HP 储备 1000",
     "sc": "尼伯龙根之裁·二（8 段／+58）",
     "note": "三女神中判定最优秀、出招最快，连段几乎无难点，还自带全部辅助魔法，实用性最高。",
     "quote": "「疾风猛禽」是她的最强招式，判定极高，几乎必定命中。",
     "moves": []},
]

# ── 招式：统一从 party_moves.py 装配 ────────────────────────────
#   10 人 × 通常技（每人 9~10 招，含习得 Lv / 属性 / 决之技槽增量）
#   + 菜单魔法·大魔法（阿莉夏 3 / 鲁法斯 6 / 雷扎德 15 / 蕾娜丝 10）
#   + 阿莉夏的「真·瓦尔基里」形态另存 altMoves（换形态后招式表不一样）
import party_moves as PM


def _pmv(rows):
    return [{"cn": m["cn"], "jp": m["jp"], "en": m["en"], "ap": m["ap"], "lv": m["lv"],
             "spec": m["spec"], "heat": m["heat"], "elem": m["elem"], "eff": m["eff"],
             "extra": m["extra"], "note": m["note"], "kind": m.get("kind", "通常技")}
            for m in rows]


_missing = []
for _m in members:
    _rows = PM.moves_for(_m["cn"])
    if not _rows:
        _missing.append(_m["cn"])
        continue
    _m["moves"] = _pmv(_rows)                       # 通常技（含 SG 宝箱技）
    _m["spells"] = _pmv(PM.spells_for(_m["cn"]))    # 菜单魔法 / 大魔法（没有就是空表）
    _alt, _at, _an = PM.alt_moves_for(_m["cn"])
    if _alt:
        _m["altTitle"], _m["altNote"], _m["altMoves"] = _at, _an, _pmv(_alt)
if _missing:
    raise SystemExit("主角团招式缺数据：" + "、".join(_missing))

_n_move = sum(len(_m["moves"]) for _m in members)
_n_spell = sum(len(_m["spells"]) for _m in members)
print("主角团：%d 人 / 通常技 %d 条 / 菜单魔法·大魔法 %d 条" % (len(members), _n_move, _n_spell))

rewards = [
    {"char": "雷欧娜", "when": "第 3 章末", "lv": "Lv35", "item": "裂刀·告别", "spec": "ATK210／HIT+30／攻击 3 回／决之技可／决之技伤害 +30%"},
    {"char": "雷欧娜", "when": "第 3 章末", "lv": "Lv40", "item": "女武神之眷", "spec": "ATK500／HIT+50／攻击 3 回／ATK+5%／决之技可"},
    {"char": "亚琉哲", "when": "第 3 章末", "lv": "Lv35", "item": "屠龙刀·改", "spec": "ATK200／攻击 3 回／对龙系特效／决之技可"},
    {"char": "亚琉哲", "when": "第 3 章末", "lv": "Lv40", "item": "巴哈姆特之泪", "spec": "ATK600／攻击 3 回／对龙系特效／决之技可"},
    {"char": "迪兰", "when": "第 4 章（赫尔战后）", "lv": "Lv40", "item": "不死者王之剑", "spec": "ATK260／攻击 2 回／攻击时一定几率吸收 HP"},
    {"char": "迪兰", "when": "第 4 章（赫尔战后）", "lv": "Lv45", "item": "被压迫者之剑", "spec": "ATK850／攻击 2 回／决之技可（布拉姆斯也能装备）"},
    {"char": "雷扎德", "when": "第 4 章（同上）", "lv": "Lv40", "item": "贤者之石碎片", "spec": "MAG100／攻击时一定几率把敌人传送出场外"},
    {"char": "雷扎德", "when": "第 4 章（同上）", "lv": "Lv45", "item": "何蒙库鲁斯之种", "spec": "全属性耐性 +20%"},
]

party = {"members": members, "rewards": rewards}

# ---------- 3. 指南（招式 / 机制） ----------
guide = {"sections": [
    {"key": "combat-rules", "group": "combat", "title": "战斗的四条底层规则", "sub": "BASICS", "blocks": [
        {"type": "kv", "items": [
            {"k": "AP 是队伍共享的", "v": "起始 100 点；招式 5～10 点、魔法 15～21 点、冲刺一次 15 点。一轮大概只能出 6～8 招，不是「四人各打三招」。回复：移动／待机、按 L3 蓄力、被攻击（一次回 60）、击倒敌人、紫炎石与辉炎石。"},
            {"k": "浮空 / 倒地 / 吹飞", "v": "浮空：敌人所有防御加成失效，可随意追打。倒地：方向修正全部失效——我方背击 1.5 倍也跟着失效，但敌人的方向性防御同样失效。吹飞：拉开距离，撞墙弹回的瞬间补刀伤害 ×1.5。"},
            {"k": "两种防御", "v": "格挡：伤害只剩 1/4，须先破坏格挡装备；部分招式与全部魔法无视格挡。力场：攻方攻击力 −3/4，只能靠连续攻击击破，背后攻击无视力场。所以「绕背＋无视格挡」是最强组合。"},
            {"k": "普通攻击 vs 特殊攻击", "v": "普通只看 ATK 与敌方 RDM；特殊同时吃 ATK 与 MAG，且 MAG 影响更大——这就是虚招、血雨、进阶狂怒在高 MAG 下伤害离谱的原因。"},
        ]},
    ]},
    {"key": "combat-chain", "group": "combat", "title": "决之技连锁：热度与顺位", "sub": "SOUL CRUSH CHAIN", "blocks": [
        {"type": "p", "text": "热量满 100 才能发动；每发之后热量降到 80 → 60 → 40 → 0。所以第 N 发要能接下去，该角色的决之技至少要把热量补回：第 1 发 +20、第 2 发 +40、第 3 发 +60、第 4 发 +100。"},
        {"type": "table", "headers": ["顺位", "需要补回", "推荐人选"], "rows": [
            ["第 1 发", "≥20", "法师 大地苏醒（+35）、迪兰 狂暴怒击（+28）、重战士英灵 唤魂击（+35）"],
            ["第 2 发", "≥40", "阿莉夏（+52／+58）、雷欧娜（+52）、亚琉哲（+46）、轻战士英灵（+46）、芙蕾（+46）"],
            ["第 3 发", "≥60", "鲁法斯（+66→+76）、布拉姆斯（+58）、真·瓦尔基里（+64）"],
            ["第 4 发", "≥100", "几乎不可能，除非叠加 热量提升（决之技槽增长↑）等技能"],
        ]},
        {"type": "bullets", "items": [
            "不是「按得快」就行：热量满了要立刻按，但按得太早（连段还在打）会浪费段数。",
            "决之技在连锁里越靠后伤害越高，所以最强的那个人要放在第 3 发。",
            "只有本轮参与连段（至少命中一次）且武器标着「决之技：可」的角色才能发动。",
        ]},
    ]},
    {"key": "combat-gems", "group": "combat", "title": "宝石：AP 与经验的续航", "sub": "GEMS", "blocks": [
        {"type": "bullets", "items": [
            "魔晶石：攻击浮空的敌人掉落，每个让该场战斗经验 +5%（20 个即双倍）。",
            "紫炎石：攻击倒地／浮空的敌人掉落，回复少量 AP。",
            "辉炎石：把空中的敌人砸到地面弹起时掉落，回复大量 AP。",
            "关键技巧：浮空后再把敌人打倒，AP 回复是平时的 4 倍。像「交叉斩」「血之瀑布」这种浮空＋倒地双效果的招式非常值钱。",
        ]},
    ]},
    {"key": "combat-combos", "group": "combat", "title": "连段模板（可照抄）", "sub": "COMBO TEMPLATES", "blocks": [
        {"type": "p", "text": "通用思路：①第一击务必命中（命中后敌人短时间无法防御，后续必中）→ ②用浮空技把敌人挑起来（防御加成全失效）→ ③空中用多段高判定招式 → ④热量满立刻按决之技，别等连段断。"},
        {"type": "kv", "items": [
            {"k": "阿莉夏（4 套）", "v": "① 幻影刺击→切入边缘→交叉斩（早期，起手破防）\n② 三重圣战→切入边缘→疾风窗（第三击等敌人完全落地再按）\n③ 疾风窗→交叉斩→螺旋刺击（中后期主力；首招对空中敌人无效，可换三重圣战）\n④ 螺旋刺击→三重圣战→高空刃（第三击难打全，需练）"},
            {"k": "蕾娜丝（3 套）", "v": "① 闪电斩→瞬间滑行→羽翼航行\n② 成长刺击→垂直突袭→多重攻击（第三击在敌人降到眼平线以上时按）\n③ 疾风猛禽→连续滑行→多重攻击（最强；想秒杂兵把代码破坏放首位）"},
            {"k": "赫尔（5 套）", "v": "① 存在试炼→侧挥斩（长按）→装甲破坏\n② 超弧斩→飓风弹→飓风突袭（三段全挑空）\n③ 下落斩→飓风突袭→存在试炼（未拿进阶狂怒前最优）\n④ 进阶狂怒→原力吸引→下落斩\n⑤ 下落斩→存在试炼→进阶狂怒（最强；第三击出招慢，热量会掉一格）"},
            {"k": "布拉姆斯（5 套）", "v": "① 后退流动→血腥指节→灵魂震动\n② 后退流动→致命突袭→超重锤（第二→三击在敌人到最高点时按，提升爆击）\n③ 后退流动→破坏锤→不朽打击（中后期标准）\n④ 血之钩爪→血雨→大地破坏（三「投」，适合混战）\n⑤ 血雨→不朽打击→超重锤（最强，很难连）"},
            {"k": "鲁法斯", "v": "绝对波动 → 雷霆坠落 → 雷霆破坏。雷霆坠落命中回 AP，是长连段的根本。"},
        ]},
    ]},
    {"key": "combat-extend", "group": "combat", "title": "把连段变长的六个手段", "sub": "EXTEND", "blocks": [
        {"type": "bullets", "items": [
            "Break Mode：破坏敌人部位会累计发动概率，装 Break Up 技能提升明显，迪兰的 High End Spark 破部位额外 +40%。发动后 AP 无限、时间变慢。注意敌人 HP < 50%、或剩余部位不足 75% 时无法发动，所以要先在杂兵战把概率攒起来。",
            "武器「攻击回数」是硬上限：回数 1 的角色一次最多 1 招，回数 3 才有 3 招。",
            "后期道具「渡时神器」可让角色在耗尽攻击回数后继续出招（AP 消耗递增）。",
            "技能搭配：热量提升（热量增长）、Spirit Control（紫炎石增量）、双刃／三刃（增加判定次数）、虚招（以 ATK+MAG 计算）。",
            "站位：背击 1.5 倍且无视力场；正面打会被格挡掉 3/4。开打前先冲刺绕到背后，是提升伤害最便宜的办法。",
            "AP 见底不等于不能行动，只是打不出招——留着 AP 给关键那一发，比乱按更有效。",
        ]},
    ]},
    {"key": "sys-einherjar", "group": "system", "title": "英灵系统：物质化与随机", "sub": "EINHERJAR", "blocks": [
        {"type": "bullets", "items": [
            "英灵之魂本就在希尔梅利亚体内，触碰迷宫中的「遗物」即可物质化加入；已加入的角色不会重复出现。",
            "每处遗物对应 2～3 名同职业英灵，只能随机得到其中 1 名。想要特定角色请先存档，调查后选「否」再重试。",
            "全游戏共 40 名英灵，单周目最多只能收 20 名。若全部遗物都拿到手：轻战士 4、重战士 4、弓战士 5、魔术师 7。",
            "必得角色只有 4 名，且都是法师：米特拉、卡农、塞尔维亚、伊吉斯。",
            "加入等级＝队伍等级最高的 6 人平均值 ±10%；技能与初始装备固定，招式与魔法按等级习得。",
        ]},
    ]},
    {"key": "sys-release", "group": "system", "title": "解放与回馈", "sub": "RELEASE", "blocks": [
        {"type": "p", "text": "练到「加入等级＋5」即可解放，让英灵作为人类重返人间。解放后离开队伍，本作内无法收回（红莲迷宫也不行）。装备（饰品除外）会被带走，但会留下强化道具。"},
        {"type": "p", "text": "解放后去哪里领回馈：到该英灵的「解放后所在」（见英灵详情页「解放回馈」顶部，如 港镇佐鲁迪・教会、柯里安托鲁村・民家）找到 TA 交谈。回馈按解放时所在的章节阶段给其中一栏（第 4 章前 / 第 5 章后 / 红莲迷宫开放后），同一阶段只能领一次；三栏都是「—」的英灵解放后不给东西。"},
        {"type": "kv", "items": [
            {"k": "能力结晶（按最高项判定，不含饰品）", "v": "ATK 最高 → 绯炎石（STR・DEX +20）\nMAG 最高 → 苍炎石（INT・CON +20）\nRDM 最高 → 翠炎石（HP +200、AGL +20）"},
            {"k": "知识类道具（按送出装备的强化值换算）", "v": "剑士知识（STR+5）、魔术师知识（INT+5）、弓斗士知识（DEX+5）、盗贼知识（AGL+5）、重战士知识（CON+5）、安布罗希亚（HP+100）。单项上限 99。"},
            {"k": "最值得解放的三人", "v": "克拉德 → 银之克拉德（ATK130 大剑）\n琪尔克 → 克拉德之铠（稀有防具）\n米特拉／卡农／塞尔维亚／伊吉斯 → 必得角色，回馈稳定"},
            {"k": "时机", "v": "越晚解放、装备越好，得到的结晶与知识越多。想最大化收益，可在第 4 章末（迪潘城下町商店）或红莲迷宫前统一解放。"},
        ]},
        {"type": "table", "headers": ["英灵", "解放后重逢地点", "第 4 章前", "第 5 章后", "红莲开放后"], "rows": [
            ["米特拉", "丧失之森", "米特拉圣水", "—", "米特拉圣水"],
            ["克拉德", "维尔诺亚・民家", "银之克拉德", "—", "—"],
            ["琪尔克", "卡尔斯塔德・民家", "克拉德之铠", "—", "—"],
            ["菲蕾丝", "港镇佐鲁迪・教会", "金之卵", "—", "300000 OTH"],
            ["塞蕾斯", "港町佐鲁迪", "—", "—", "300000 OTH"],
            ["赞德", "柯里安托鲁村・旅店", "—", "—", "战乙女吊坠"],
            ["塞尔维亚", "阿尔杜拉水上神殿", "—", "—", "炼金术之书"],
            ["伊吉斯", "港镇佐鲁迪・民家", "—", "炼金术之书", "—"],
        ]},
    ]},
    {"key": "sys-party", "group": "system", "title": "一周目要点", "sub": "FIRST RUN", "blocks": [
        {"type": "bullets", "items": [
            "第 3 章是最大分水岭：奉龙殿练级 → 雷欧娜／亚琉哲离队 → 领取 Lv40 奖励（女武神之眷、巴哈姆特之泪）。",
            "第 4 章末把迪兰、雷扎德推到 Lv45，可拿 ATK850 的被压迫者之剑与全属性抗性 +20%。",
            "二周目所有离队奖励门槛 +5 级（Lv40／45／50）。",
            "全部离队的剧情角色在红莲迷宫都会回来，等级＝离队时等级，所以「先练高再放走」不亏。",
            "常规四人：阿莉夏（功能＋收尾）／鲁法斯（AP 回复＋18 段决之技）／迪兰或亚琉哲（爆发）／一名法师。",
            "不要过度依赖主角团：迪兰、雷扎德第 4 章末会走，中期务必备好重战士与法师英灵。",
        ]},
    ]},
]}

def _deep_fix(o):
    """递归套用汉化版译名（幂等：只把旧写法换成新写法）"""
    if isinstance(o, str):
        return _name_fix(o)
    if isinstance(o, list):
        return [_deep_fix(x) for x in o]
    if isinstance(o, dict):
        return {k: _deep_fix(v) for k, v in o.items()}
    return o


def dump(name, obj):
    obj = _deep_fix(obj)
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print("wrote", path, os.path.getsize(path), "bytes")

for _m in members:
    _m["aka"] = CHAR_AKA.get(_m["cn"], [])

# 离队奖励并进各自的角色卡（原来单列在列表末尾，看不到人和奖励的关系）
_rew = party["rewards"] if isinstance(party, dict) else []
for _m in members:
    _short = _m["cn"].split("／")[0]
    _m["rewards"] = [r for r in _rew
                     if r["char"] == _short or _m["cn"].startswith(r["char"])]

_em_kinds, _em_pairs = EM.totals()

# ── 角色初始技能 → 技能表对齐（技能 Tab 用 skillRefs 指向 skills.json 的 jp）──
from skill_data import SKILLS as _SKILL_DEFS
_SK_CN2JP = {cn: jp for (_t, jp, cn, *_rest) in _SKILL_DEFS}
_SK_EN2JP = {
    "Break Up": "ブレイクアップ", "Free Item": "フリーアイテム",
    "Reflex Movement": "リフレックスムーブメント", "Heat Up": "ヒートアップ",
    "Spirit Control": "スピリットコントロール", "Iron Fist": "アイアンフィスト",
    "Body Passage": "ボディパッセージ", "Adversity": "アドヴァーシティ",
    "Overload": "オーバーロード", "Plant Killer": "プラントスレイヤー",
    "Lost Emotion": "ロストエモーション", "Protect Magic": "プロテクトマジック",
    "Vital Adjustment": "バイタルアジャストメント", "Demon Slayer": "デーモンスレイヤー",
    "Solitary Struggle": "ソリタリィストラグル", "Feint": "フェイント",
    "Magic Slayer": "マジックスレイヤー", "Mighty Blow": "マイトブロウ",
    "Regeneration Heal": "リジェネーションヒール", "Giant Killer": "ジャイアントキラー",
    "Heroism": "ヒロイズム", "Cure Condition": "キュアコンディション",
    "Mind Burst": "マインドバースト", "Resist Magic": "レジストマジック",
    "God Slayer": "ゴッドスレイヤー", "Observation": "オブサベイション",
    "Ghostbuster": "ゴーストバスター", "Guard Motion": "ガードモーション",
    "Hard Body": "ハードボディ", "Missile Protection": "ミサイルプロテクション",
    "True Seeing": "トゥルーシーイング", "Beast Slayer": "ビーストスレイヤー",
    "Magic Control": "マジックコントロール", "Insect Slayer": "インセクトスレイヤー",
    "Double Edge": "ダブルエッジ", "Toughness": "タフネス",
    "First Aid": "ファーストエイド", "Dragon Slayer": "ドラゴンスレイヤー",
    "Guts": "ガッツ", "Unholy Slayer": "アンホーリィスレイヤー",
    "Scale Slasher": "スケイルスラッシャー",
}


def _skill_refs(text):
    """把「紫炎控制（Spirit Control）」这类初始技能描述拆成 skills.json 的 jp 列表"""
    import re as _re
    if not text or text.startswith("无初始技能"):
        return []
    refs = []
    for part in _re.split(r"[、＋+]", text):
        part = part.strip()
        if not part or part.startswith("继承"):
            continue
        m = _re.search(r"[（(]([A-Za-z][A-Za-z ]*)[）)]", part)
        jp = _SK_EN2JP.get(m.group(1).strip()) if m else None
        base = _re.sub(r"[（(].*", "", part).strip()
        if not jp:
            jp = _SK_CN2JP.get(base)
        if jp:
            refs.append(jp)
    return refs


for _e in einherjar:
    _e["skillRefs"] = _skill_refs(_e.get("skill", ""))
for _m in members:
    _m["skillRefs"] = _skill_refs(_m.get("skill", ""))

dump("einherjar.json", einherjar)
dump("party.json", party)
dump("guide.json", guide)
print("einherjar:", len(einherjar), "members:", len(members), "sections:", len(guide["sections"]))
print("einherjar moves:", _em_kinds, "种 /", _em_pairs, "条")

# ─────────────────────────────────────────────────────────────
# 装备 / 技能：数据来自 tools/gear_weapons.py、gear_armor.py、
# accessory_data.py、skill_data.py（三者均为纯数据模块）
# ─────────────────────────────────────────────────────────────
from gear_weapons import WEAPONS, WEAPON_CATS
import item_shape as _ishape
from gear_armor import ARMOR, ARMOR_CATS
from accessory_data import ACCESSORIES
from han_item_cn import official_cn as _official_item_cn, CN_ALIAS as _ITEM_CN_ALIAS
from skill_data import SKILLS, SKILL_TYPES, CP_TABLE, SYSTEM

WEAPON_RUNE = {k: rune for k, _n, _s, _who, rune in WEAPON_CATS}

# 武器「决之技 可/不可」与攻击回数：来自天幻网武器快照（tools/raw/ffsky/weapon_*.htm）
import ffsky_weapons as _ffw
_FW = _ffw.load()

items = []
for cat, jp, cn, stats, eff, get in WEAPONS:
    _cnt, _sc = _FW.get(jp, ("", ""))
    # 入手途径「落：日文怪物名」翻成中文（与敌人图鉴同一套译名），方便直接看懂、也方便点进敌人详情
    get = _ecn_get.get_cn(get)
    items.append({"cat": cat, "jp": jp, "cn": _official_item_cn(jp, cn), "rune": WEAPON_RUNE[cat],
                  "shape": _ishape.shape_of(cat, jp, cn),
                  "stats": stats, "eff": eff, "get": get,
                  "soulCrush": _sc, "attacks": _cnt})
for cat, jp, cn, color, stats, eff, get in ARMOR:
    items.append({"cat": cat, "jp": jp, "cn": _official_item_cn(jp, cn), "rune": color,
                  "shape": _ishape.shape_of(cat, jp, cn),
                  "stats": stats, "eff": eff, "get": _ecn_get.get_cn(get)})
for jp, cn, rune, eff, get in ACCESSORIES:
    items.append({"cat": "acc", "jp": jp, "cn": _official_item_cn(jp, cn), "rune": rune,
                  "shape": _ishape.shape_of("acc", jp, cn),
                  "stats": "", "eff": eff, "get": _ecn_get.get_cn(get)})

cats = [{"key": k, "name": n, "sub": s, "note": who, "rune": rune}
        for k, n, s, who, rune in WEAPON_CATS]
cats += [{"key": k, "name": n, "sub": s, "note": "符文色见每件装备", "rune": ""}
         for k, n, s in ARMOR_CATS]
cats.append({"key": "acc", "name": "饰品", "sub": "ACCESSORY",
             "note": "符文组合的核心；无色饰品不吃 link", "rune": "任意色"})

equipment = {"cats": cats, "items": items}

skills = {
    "types": [{"key": k, "name": n, "sub": s, "note": note} for k, n, s, note in SKILL_TYPES],
    "cp": [{"k": k, "v": v} for k, v in CP_TABLE],
    "system": [{"k": k, "v": v} for k, v in SYSTEM],
    "skills": [{"type": t, "jp": jp, "cn": cn, "cp": str(cp), "ch": ch,
                "color": color, "runes": runes, "eff": eff, "tip": tip}
               for t, jp, cn, cp, ch, color, runes, eff, tip in SKILLS],
}

dump("equipment.json", equipment)
dump("skills.json", skills)
print("equipment:", len(items), "skills:", len(skills["skills"]))

# ── 封印石 ──────────────────────────────────────────────
from sealstone_data import STONES, SYSTEM as STONE_SYSTEM

origins = []
for _jp, _cn, _c, origin, _t, _e, _tip in STONES:
    if origin not in origins:
        origins.append(origin)

stones = [{"jp": jp, "cn": cn, "cost": str(cost), "origin": origin, "tag": tag, "eff": eff, "tip": tip}
          for jp, cn, cost, origin, tag, eff, tip in STONES]

sealstones = {"origins": origins,
              "system": [{"k": k, "v": v} for k, v in STONE_SYSTEM],
              "stones": stones}
dump("sealstones.json", sealstones)
print("sealstones:", len(stones), "origins:", len(origins))

# ── 迷宫清单 ────────────────────────────────────────────
# 英灵与封印石按「所在地」自动挂到迷宫上，避免同一份数据两处维护；
# dungeon_data.py 里的 aliases 用来吸收英灵表/封印石表的旧译名差异。
from dungeon_data import DUNGEONS, CHAPTERS, VERIFIED
_dun_alias = {}          # 旧译名 -> 迷宫正式中文名
_old_names = {}          # 汉化版名 -> [旧译名...]（仅供搜索命中）
for _old, _new in _NAME_RENAME.items():
    _old_names.setdefault(_new, []).append(_old)
for _jp, _cn, _ch, _kind, _shop, _boss, _ch1, _en, _tip, _al in DUNGEONS:
    for _a in list(_al) + _old_names.get(_cn, []):
        _dun_alias[_a] = _cn

_stones_by_origin = {}
for _s in stones:
    _o = _dun_alias.get(_s["origin"], _s["origin"])
    _stones_by_origin.setdefault(_o, []).append(
        {"jp": _s["jp"], "cn": _s["cn"], "cost": _s["cost"], "tag": _s["tag"]})

_ein_by_dun = {}
for _e in einherjar:
    _d = _dun_alias.get(_e["dungeon"], _e["dungeon"])
    _ein_by_dun.setdefault(_d, []).append(
        {"cn": _e["cn"], "en": _e["en"], "cls": _e["cls"], "relic": _e["relic"]})

import enemy_cn as _ecn   # 敌人名 / 掉落物的中文直译参考
import chest_cn as _ccn   # 关键宝箱清单的中文化
import dungeon_cn as _dcn  # 迷宫页的 Boss / 攻略要点 / 弱点中文化

from dungeon_tables import DUNGEON_TABLES
from dungeon_data import SITE_MAP

dungeons = []
for _jp, _cn, _ch, _kind, _shop, _boss, _chests, _ens, _tips, _al in DUNGEONS:
    _spec = SITE_MAP.get(_cn, {})
    _enemies, _items, _bosses = [], [], []
    _seen = set()
    for _key in _spec.get("primary", []):
        _t = DUNGEON_TABLES.get(_key)
        if not _t:
            continue
        for _e in _t["enemies"]:
            if _e["name"] in _seen:
                continue
            _seen.add(_e["name"])
            _enemies.append(_e)
        for _it in _t["items"]:
            if _it not in _items:
                _items.append(_it)
        if _key.startswith(("SG·", "塔·")) and _t["bosses"]:
            # 多层迷宫：把 Boss 标到层上（第一层：A、B）
            _layer = _key.split("·")[1].replace("第", "第").replace("層", "层")
            _bosses.append(_layer + "：" + "、".join(_t["bosses"]))
        else:
            for _b in _t["bosses"]:
                if _b not in _bosses:
                    _bosses.append(_b)

    # 复访 / 二周目变体的 Boss：只作提示，不把它的敌人数值混进本页
    _rev = []
    for _key in _spec.get("revisit", []):
        for _b in DUNGEON_TABLES.get(_key, {}).get("bosses", []):
            if _b not in _rev:
                _rev.append(_b)

    _tips_out = [_dcn.tip_cn(_t) for _t in _tips]
    if _rev:
        _tips_out.append("复访 / 二周目变体的 Boss：" + "、".join(_dcn.boss_cn(_b) for _b in _rev) +
                         "（该变体的敌人表与首轮不同，未并入本页数值）")

    import shop_data as _sdat
    _shops = _sdat.SHOPS.get(_cn, []) if _kind == "town" else []

    dungeons.append({
        "jp": _jp, "cn": _cn, "ch": _ch, "kind": _kind, "shop": _shop,
        # 城镇商店的交易品与合成品（数据源：天幻网，tools/shop_data.py）
        "shops": _shops,
        # 已核＝该地点的敌人表/宝箱清单确实来自站点（城镇本就没有敌人，也算已核）
        "verified": bool(_spec.get("primary")) and (bool(_enemies) or _kind == "town"),
        # Boss 名用敌人译名表换成中文；没有译名时保留日文（预检会报出来）
        "boss": _dcn.boss_line(" / ".join(_bosses) if _bosses else _boss),
        "bossJp": " / ".join(_bosses) if _bosses else _boss,
        "chests": _items if _items else _chests,
        # 宝箱的中文版：物品名有译名就换；「…」开头的走法说明用对照译文
        "chestsCn": [_ccn.chest_cn(_c)[0] for _c in (_items if _items else _chests)],
        "enemies": [{"name": e["name"], "cn": _ecn.enemy_cn(e["name"]),
                     "hp": str(e["hp"]), "weak": _dcn.weak_cn(e["weak"]), "weakJp": e["weak"],
                     "la": e.get("la", ""), "laCn": _ecn.drop_cn(e.get("la", ""))[0],
                     "drop": e.get("drop", ""), "dropCn": _ecn.drop_cn(e.get("drop", ""))[0],
                     "exp": e.get("exp", ""), "oth": e.get("oth", "")} for e in _enemies],
        "tips": _tips_out,
        "stones": _stones_by_origin.get(_cn, []),
        "einherjar": _ein_by_dun.get(_cn, []),
    })

# ── 敌人图鉴：把迷宫里的敌人聚合成可搜索、可按弱点/LA 反查的清单 ──
_dex = {}
for _d in dungeons:
    for _e in _d["enemies"]:
        _k = _e["name"]
        _row = _dex.get(_k)
        if _row is None:
            _row = dict(_e)
            # 敌人图鉴的属性筛选用的是日文元素名，这里保留一份原文给筛选用
            _row["dungeons"] = []
            _row["chapters"] = []
            _dex[_k] = _row
        if _d["cn"] not in _row["dungeons"]:
            _row["dungeons"].append(_d["cn"])
            _row["chapters"].append(_d["ch"])

def _hp_key(e):
    return int(e["hp"]) if str(e["hp"]).isdigit() else 0

enemy_dex = sorted(_dex.values(), key=lambda e: (-_hp_key(e), e["name"]))
_weak_elems = ["火", "冰", "雷", "土", "圣", "暗"]   # 与 weak 字段的中文写法一致（v1.12.0 起 weak 已中文化）
dump("enemies.json", {
    "elements": _weak_elems,
    "enemies": [{"name": e["name"], "cn": e["cn"], "hp": e["hp"], "weak": e["weak"],
                 "la": e["la"], "laCn": e["laCn"], "drop": e["drop"], "dropCn": e["dropCn"],
                 "exp": e["exp"], "oth": e["oth"],
                 "dungeons": e["dungeons"], "chapters": sorted(set(e["chapters"]))}
                for e in enemy_dex],
})
print("enemies.json:", len(enemy_dex), "条（去重后）")

# ── Boss 打法手册：按迷宫挂到每个 dungeons 条目（bossGuide），另存一份 bosses.json 供搜索用 ──
from boss_data import BOSSES as _BOSSES

for _d in dungeons:
    _d["bossGuide"] = [b for b in _BOSSES if _d["cn"] in b["dungeons"]]

dump("dungeons.json", {"chapters": [{"no": n, "name": nm, "en": en} for n, nm, en in CHAPTERS],
                       "dungeons": dungeons})
dump("bosses.json", {"bosses": _BOSSES})
print("bosses.json:", len(_BOSSES), "场（含打法的 Boss 手册）")
print("dungeons:", len(dungeons), "enemies:", sum(len(d["enemies"]) for d in dungeons),
      "stones:", sum(len(d["stones"]) for d in dungeons),
      "einherjar:", sum(len(d["einherjar"]) for d in dungeons))
_unmatched = [s["jp"] for s in stones if _dun_alias.get(s["origin"], s["origin"]) not in
              [d["cn"] for d in dungeons]]
print("未被迷宫收录的封印石产地:", sorted(set(_unmatched)) or "无")


# ── 物品索引：装备 597 件 + 消耗品/素材（掉落与宝箱里出现的非装备物品）──
# 界面点掉落品 / 宝箱物品时按中文名查这一份。
def _used_kind(jp, cn):
    if "招式书" in cn or any(k in jp for k in ("デッドエンド", "サンダーブレイク")):
        return "招式书"
    if any(k in jp for k in ("霊薬", "秘薬", "聖薬", "ポーション", "エリクサー", "アンブロシア")):
        return "药水"
    if any(k in jp for k in ("の書", "知識", "経験")):
        return "书卷"
    if any(k in jp for k in ("封陣器", "神器", "方位石", "鍵", "お守り")):
        return "关键道具"
    return "素材"

# 消耗品/素材的效果说明（主要来自 tools/raw/ffsky/item.htm；少量补充关键道具说明）
_CONSUMABLE_INFO = {
    "戦士の秘薬": {"eff": "我方单人回复 HP 300", "get": "全部商店、行商人"},
    "薬士の秘薬": {"eff": "我方单人回复 HP 1500", "get": "【店】克雷尔蒙费兰"},
    "魔女の秘薬": {"eff": "我方单人回复 HP 5000", "get": "【作】港町佐鲁迪；阿斯加德行商人"},
    "賢者の秘薬": {"eff": "我方单人 HP 全回复", "get": "【敌】特定敌人队长掉落"},
    "小人の霊薬": {"eff": "队伍全员回复 HP 300", "get": "全部商店（迪邦除外）、行商人"},
    "妖精の霊薬": {"eff": "队伍全员回复 HP 1500", "get": "【店】阿斯加德"},
    "精霊の霊薬": {"eff": "队伍全员回复 HP 5000", "get": "【作】港町佐鲁迪/阿斯加德；【敌】恶魔22式（队长掉落）"},
    "女神の霊薬": {"eff": "队伍全员 HP 全回复", "get": "【敌】背包客；克雷尔蒙费兰给狗喂 10 个带骨肉"},
    "エリクサー": {"eff": "我方单人解除毒、混乱、沉默、冻结、麻痹、石化、气绝状态", "get": "【作】港町佐鲁迪；【敌】克拉里奥涅（队长掉落）"},
    "プライムエリクサー": {"eff": "我方单人解除毒、混乱、沉默、冻结、麻痹、石化、气绝状态，并回复 HP 50%", "get": "【作】科里安多鲁村；【敌】巨型蜗牛；行商人"},
    "ノーブルエリクサー": {"eff": "我方单人解除毒、混乱、沉默、冻结、麻痹、石化、气绝状态，并回复 HP 99%", "get": "【宝】瓦尔哈拉宫殿；【敌】认真迪兰（队长掉落）"},
    "ユニオンプラム": {"eff": "战斗中复活并回复 HP 20%", "get": "全部商店、行商人"},
    "聖水": {"eff": "解除诅咒状态", "get": "全部商店、行商人"},
    "聖杯": {"eff": "解除诅咒状态（可重复使用）", "get": "【作】港町佐鲁迪"},
    "イズンの林檎": {"eff": "解除衰弱状态", "get": "全部商店、行商人"},
    "やわらかな石": {"eff": "解除衰弱状态（可重复使用）", "get": "【作】港町佐鲁迪；【宝】奉龙殿"},
    "方位石": {"eff": "解除团队传送状态", "get": "全部商店、行商人"},
    "星読みの石版": {"eff": "解除团队传送状态（可重复使用）", "get": "【作】港町佐鲁迪；【宝】炽天使之门"},
    "死灰": {"eff": "我方单人解毒（无法在战斗中使用）", "get": "【敌】骷髅军团（队长掉落）"},
    "骨付き肉": {"eff": "回复 HP 100（无法在战斗中使用）", "get": "【敌】恐狼 / 巨型蝙蝠"},
    "金銀花の露": {"eff": "我方单人解毒", "get": "全部商店、行商人"},
    "秩序の原理": {"eff": "我方单人解除混乱", "get": "全部商店、行商人"},
    "ブラギの詩篇": {"eff": "我方单人解除沉默", "get": "全部商店、行商人"},
    "雪解け水": {"eff": "我方单人解除冻结", "get": "全部商店、行商人"},
    "真珠草": {"eff": "我方单人解除麻痹", "get": "全部商店、行商人"},
    "コカトリスの卵": {"eff": "我方单人解除石化", "get": "全部商店、行商人"},
    "フレアクリスタル": {"eff": "炎属性范围攻击", "get": "【店】阿斯加德"},
    "アイスクリスタル": {"eff": "冰属性范围攻击", "get": "【店】阿斯加德"},
    "アースクリスタル": {"eff": "土属性范围攻击", "get": "【店】阿斯加德"},
    "サンダークリスタル": {"eff": "雷属性范围攻击", "get": "【店】阿斯加德"},
    "ホーリィクリスタル": {"eff": "圣属性范围攻击", "get": "【作】港町佐鲁迪；【敌】利刃剪刀（队长掉落）"},
    "シャドウクリスタル": {"eff": "暗属性范围攻击", "get": "【店】克雷尔蒙费兰"},
    "プリズムクリスタル": {"eff": "敌单体随机部位攻击", "get": "【店】克雷尔蒙费兰"},
    "フレアジェム": {"eff": "单体炎属性攻击", "get": "【店】克雷尔蒙费兰"},
    "アイスジェム": {"eff": "单体冰属性攻击", "get": "【店】克雷尔蒙费兰"},
    "アースジェム": {"eff": "单体土属性攻击", "get": "【店】克雷尔蒙费兰"},
    "サンダージェム": {"eff": "单体雷属性攻击", "get": "【店】克雷尔蒙费兰"},
    "ホーリィジェム": {"eff": "单体圣属性攻击", "get": "【店】克雷尔蒙费兰"},
    "シャドウジェム": {"eff": "单体暗属性攻击", "get": "【店】克雷尔蒙费兰"},
    "プリズムジェム": {"eff": "敌单体随机部位攻击", "get": "【店】克雷尔蒙费兰"},
    "ミトラの聖水": {"eff": "对敌造成 10000 点伤害", "get": "解放战魂米特拉时入手"},
    "混乱の書": {"eff": "敌单体一定几率混乱", "get": "【敌】土偶（队长掉落）"},
    "錬金術の書": {"eff": "范围内一定几率将敌变为魔晶石", "get": "【宝】世界树/瓦尔哈拉宫殿"},
    "耐炎の護符": {"eff": "我方单人一定时间内炎耐性上升", "get": "【店】港町佐鲁迪"},
    "防寒の護符": {"eff": "我方单人一定时间内冰耐性上升", "get": "【店】港町佐鲁迪"},
    "砕土の護符": {"eff": "我方单人一定时间内土耐性上升", "get": "【店】港町佐鲁迪"},
    "避雷の護符": {"eff": "我方单人一定时间内雷耐性上升", "get": "【店】港町佐鲁迪"},
    "無欠の護符": {"eff": "敌方一次攻击无效化", "get": "【作】阿斯加德；【敌】袋中拟态怪（队长掉落）"},
    "耐炎のタリスマン": {"eff": "我方全体一定时间内炎耐性上升", "get": "【敌】大地神族（队长掉落）"},
    "耐寒のタリスマン": {"eff": "我方全体一定时间内冰耐性上升", "get": "【敌】精灵犬（队长掉落）"},
    "砕土のタリスマン": {"eff": "我方全体一定时间内土耐性上升", "get": "【敌】陆地克拉肯（队长掉落）"},
    "避雷のタリスマン": {"eff": "我方全体一定时间内雷耐性上升", "get": "【敌】不洁聚合体（队长掉落）"},
    "無欠のタリスマン": {"eff": "我方全体敌方一次攻击无效化", "get": "【宝】瓦尔哈拉宫殿；【敌】乌尔（队长掉落）"},
    "リキュールポーション": {"eff": "一定时间内我方全体状态异常无效化", "get": "【店】阿斯加德 / 维尔诺亚"},
    "チャージブレイク": {"eff": "我方全体消耗 1/3 HP，回复全部 AP", "get": "【店】阿斯加德 / 维尔诺亚"},
    "マイトポーション": {"eff": "一定时间内我方单人 ATK 上升", "get": "【店】阿斯加德 / 维尔诺亚"},
    "ガードポーション": {"eff": "一定时间内我方单人 RDM·RST 上升", "get": "【店】阿斯加德 / 维尔诺亚"},
    "スペルポーション": {"eff": "一定时间内我方单人 MAG 上升", "get": "【店】阿斯加德 / 维尔诺亚"},
    "オーバードライブ": {"eff": "一定时间内 AP 消耗减少 20%", "get": "【店】阿斯加德 / 维尔诺亚"},
    "ダブルサーチ": {"eff": "战斗胜利时 EXP 与 OTH 双倍", "get": "【敌】深渊龙（队长掉落）"},
    "スペクタクルズ": {"eff": "查看敌人的能力与弱点", "get": "全部商店、行商人"},
    "幻視の珠": {"eff": "查看敌人的能力与弱点（可重复使用）", "get": "【作】港町佐鲁迪"},
    "神速の書": {"eff": "立即脱离战斗", "get": "【敌】巨型蝙蝠（队长掉落）"},
    "識者の経験": {"eff": "EXP +300000", "get": "战魂解放；【宝】瓦尔哈拉宫殿"},
    "アンブロシア": {"eff": "Max HP +100", "get": "战魂解放"},
    "剣士の知識": {"eff": "STR +5", "get": "战魂解放"},
    "魔術師の知識": {"eff": "INT +5", "get": "战魂解放"},
    "弓闘士の知識": {"eff": "DEX +5", "get": "战魂解放"},
    "盗賊の知識": {"eff": "AGL +5", "get": "战魂解放"},
    "重戦士の知識": {"eff": "CON +5", "get": "战魂解放"},
    "金の卵": {"eff": "STR·INT·DEX·AGL 随机上升 1～10 点", "get": "解放战魂菲蕾丝后，在科里安多鲁村与卡尔斯塔德的鸡处入手；【宝】昏暗妄执之馆 / 奉龙殿 / 瓦尔哈拉宫殿"},
    # 关键道具/素材的补充说明
    "時渡りの神器": {"eff": "用于穿越时空的神器（剧情关键道具）", "get": ""},
    "翠の封陣器": {"eff": "用于解除翠色封阵的封阵器（剧情关键道具）", "get": ""},
    "藍の封陣器": {"eff": "用于解除蓝色封阵的封阵器（剧情关键道具）", "get": ""},
    "鉱山の鍵": {"eff": "开启矿山相关通路的钥匙", "get": ""},
    "お守り": {"eff": "护身符（剧情/任务相关道具）", "get": ""},
    "防寒のタリスマン": {"eff": "我方全体一定时间内冰耐性上升", "get": "【敌】精灵犬（队长掉落）"},
    "砂土の護符": {"eff": "我方单人一定时间内土耐性上升", "get": "【店】港町佐鲁迪"},
}

_item_index = []
_seen_cn = set()
for _it in items:
    if _it["cn"] in _seen_cn:
        continue
    _seen_cn.add(_it["cn"])
    _item_index.append(dict(_it, kind="装备"))
for _jp, _cn in list(_ecn.ITEM_CN.items()) + list(_ecn.CHEST_ITEM_CN.items()):
    _cn = _ITEM_CN_ALIAS.get(_cn, _ecn.item_cn(_jp) or _cn)
    if _cn in _seen_cn:
        continue
    _seen_cn.add(_cn)
    _info = _CONSUMABLE_INFO.get(_jp, {})
    _item_index.append({"cn": _cn, "jp": _jp, "cat": _used_kind(_jp, _cn), "kind": "消耗品/素材",
                        "shape": _ishape.shape_of("acc", _jp, _cn),
                        "rune": "", "stats": "", "eff": _info.get("eff", ""), "get": _info.get("get", "")})
dump("items.json", {"items": _item_index})
print("items.json:", len(_item_index), "件（装备 + 消耗品/素材）")
