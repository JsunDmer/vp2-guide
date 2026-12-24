# -*- coding: utf-8 -*-
"""英灵（战魂）通常技数据 —— 按职业通用，只有习得等级因人而异。

为什么是「按职业」而不是「按角色」：
    本作英灵 40 人里，四种职业各自的通常技表完全一样，只有习得 Lv 不同
    （例外是 SG 里取得的「ソニックエッジ／セカンドルイーン／バスターシュート」，
    全职业全员都是 SG）。决之技同理，轻战士全员「ウィーリングリッパー」、
    重战士全员「ソウルエボケーション」、弓闘士全员「クランブルガスト」。
    魔術師的通常攻撃就是四属性魔法，大魔法按属性分四组共用。

数据源
    主表（习得 Lv，全 40 人逐人）：青珠之星
        https://www.seiju.info/vp2/chara/einherjar.html
    交叉核对（AP / Hit 数 / 效果文）：VP2 シルメリア 攻略wiki
        http://gamekouryaku.com/vp2/41.html
    官方英译名：Valkyrie Profile Wiki 英文版 Attack / Magic 分类页
        https://valkyrieprofile.fandom.com/wiki/Category:Attack
        https://valkyrieprofile.fandom.com/wiki/Category:Magic
    两站数值有出入的招式，在 note 里标明「他站作 X」，不擅自取平均。
"""

CLASSES = ["轻战士", "重战士", "弓战士", "魔术师"]

# ══════════════════════════════════════════════════════════════════
# 招式定义（按职业，顺序＝原站表顺序，与游戏内菜单顺序一致）
#   jp   日文原名（游戏内显示）
#   en   官方英文名（北美版）
#   cn   中文直译参考（本作无官方中文名）
#   ap   AP 消耗
#   elem 属性（空＝无属性，「聖」等为技能自带属性，与武器属性分开算）
#   gauge 决之技槽增加量（"3×2" ＝ 3% × 2 段）
#   desc 中文说明
#   note 数值存疑/补充
# ══════════════════════════════════════════════════════════════════
MOVES = {
    "轻战士": [
        dict(jp="アサルトステップ", en="Assault Step", cn="突进刺", ap="5", elem="",
             gauge="3×2", desc="压低身位的快速突刺。", note=""),
        dict(jp="エナジースティール", en="Energy Steal", cn="夺力一击", ap="8", elem="闇",
             gauge="6×2", desc="夺走对手活力的一击。", note="自带闇属性"),
        dict(jp="オーバースピン", en="Overspin", cn="回旋踢", ap="6", elem="",
             gauge="13×1", desc="加力回旋踢，低几率使敌气绝。", note=""),
        dict(jp="サプライズスロー", en="Sneaky Throw", cn="暗器突袭", ap="6", elem="",
             gauge="6×2", desc="用暗藏的飞刀奇袭。", note=""),
        dict(jp="サンセットラスター", en="Sunset Luster", cn="斜落斩", ap="6", elem="",
             gauge="9×1", desc="自上段挥落的袈裟斩。", note=""),
        dict(jp="シャドウスナップ", en="Shadow Snap", cn="影缚", ap="7", elem="",
             gauge="5×2", desc="射穿影子以束缚敌人行动。", note=""),
        dict(jp="ソウルピアシング", en="Soul Pierce", cn="灵魂穿刺", ap="8", elem="",
             gauge="8×1", desc="瞄准要害的一击，低几率即死。", note=""),
        dict(jp="ダブルウインド", en="Double Wind", cn="双风斩", ap="8", elem="",
             gauge="5×2", desc="自中段连续斩落的攻击。", note="他站作 4×2 Hit"),
        dict(jp="トライクルセイド", en="Tri Crusade", cn="三连圣战斩", ap="8", elem="",
             gauge="3×3", desc="跃向空中的斩击。", note=""),
        dict(jp="ホーリィスマイト", en="Holy Smite", cn="圣光重击", ap="9", elem="聖",
             gauge="5×2", desc="注入圣力的一击。", note="自带聖属性"),
        dict(jp="マジックロック", en="Magic Lock", cn="封魔击", ap="7", elem="",
             gauge="5×2", desc="阻断魔力流动的攻击。", note=""),
        dict(jp="ミスティファントム", en="Mist Phantom", cn="幻影连击", ap="9", elem="",
             gauge="2×4", desc="目不可及的高速连击。", note=""),
        dict(jp="レイアップソード", en="Ascending Sword", cn="上撩斩", ap="8", elem="",
             gauge="2×4", desc="破势后自下撩起，多段且末段浮空，适合接空中连段。", note=""),
        dict(jp="レイダウンソード", en="Descending Sword", cn="下劈斩", ap="7", elem="",
             gauge="2×4", desc="破势后自上劈落，段数多、收招慢。", note=""),
        dict(jp="レゾネイトペイン", en="Resonating Pain", cn="共鸣痛击", ap="9", elem="",
             gauge="2×4", desc="加力强突，移动距离远。", note="青珠之星作 AP 7"),
        dict(jp="セカンドルイーン", en="Second Ruin", cn="二重破灭", ap="9", elem="",
             gauge="2×6", desc="以剑压形成的连续攻击。", note="红莲迷宫取得同名道具后全员习得"),
    ],
    "重战士": [
        dict(jp="アームドブレイク", en="Arm Breaker", cn="断臂击", ap="7", elem="",
             gauge="9×1", desc="瞄准肌腱的横殴。", note=""),
        dict(jp="アイアンバッシュ", en="Iron Bash", cn="铁剑击飞", ap="6", elem="",
             gauge="12×1", desc="以剑身拍飞敌人。", note="长按攻击键可吹飞"),
        dict(jp="オーバーレフト", en="Overhand Left", cn="上段重殴", ap="6", elem="",
             gauge="14×1", desc="自上而下的重殴，低几率使敌气绝。", note="长按可吹飞"),
        dict(jp="カーレントスパイン", en="Spinal Current", cn="贯体突刺", ap="8", elem="",
             gauge="3×3", desc="贯穿敌体的重突。", note=""),
        dict(jp="クイックスタップ", en="Quick Stab", cn="快速突刺", ap="5", elem="",
             gauge="8×1", desc="迅捷的一击。", note="长按可吹飞"),
        dict(jp="サイドスイングカット", en="Sideswiper", cn="横斩", ap="7", elem="",
             gauge="12×1", desc="自侧面的横斩。", note="长按可吹飞"),
        dict(jp="スウィープダイブ", en="Sweep Dive", cn="俯冲突袭", ap="9", elem="",
             gauge="15×1", desc="自上空俯冲的急袭，打大型敌人头部时最常用。", note="他站作 AP 8"),
        dict(jp="ストラクチャーシュート", en="Structural Shot", cn="挑空击", ap="8", elem="",
             gauge="11×1", desc="将敌挑向空中的攻击。", note=""),
        dict(jp="ドレイディッドラディアス", en="Dreaded Radius", cn="恐惧半径", ap="9", elem="",
             gauge="16×1", desc="横挥的强力一击。", note="长按可吹飞"),
        dict(jp="バスタースイング", en="Smashing Swing", cn="蛮力横扫", ap="8", elem="",
             gauge="14×1", desc="凭力气的巨挥。", note="长按可吹飞"),
        dict(jp="フォービッドノイズ", en="Forbid Sound", cn="禁声击", ap="7", elem="",
             gauge="9×1", desc="封印咒文的攻击，低几率使敌沉默。", note=""),
        dict(jp="ブラストキック", en="Blast Kick", cn="爆裂踢", ap="7", elem="",
             gauge="12×1", desc="把敌人大幅踢飞的横踢。", note=""),
        dict(jp="ブラッディカスケード", en="Bloody Cascade", cn="血色连锁", ap="13", elem="",
             gauge="4×2", desc="如流水般的连续斩，兼具浮空与倒地效果。", note="浮空后再倒地，AP 回复量是平时的 4 倍"),
        dict(jp="リムーブハード", en="Disassemble", cn="拆甲击", ap="7", elem="",
             gauge="9×1", desc="剥除敌人装甲的攻击。", note=""),
        dict(jp="ロウアースプリット", en="Lower Split", cn="下段两断", ap="8", elem="",
             gauge="5×2", desc="似要两断的攻击。", note=""),
        dict(jp="ソニックエッジ", en="Sonic Edge", cn="音速刃", ap="9", elem="",
             gauge="7×2", desc="横殴的攻击。", note="红莲迷宫取得后全员习得；他站作 AP 10"),
    ],
    "弓战士": [
        dict(jp="ウェイブモーション", en="Wave Motion", cn="波动射击", ap="7", elem="",
             gauge="9×2", desc="释放收束之力的射击。", note=""),
        dict(jp="ウェザリングオーダー", en="Stony Decree", cn="石化之令", ap="7", elem="",
             gauge="9×1", desc="使敌石化的魔法箭，低几率石化。", note=""),
        dict(jp="エイミングウィスプ", en="Aiming Wisp", cn="瞄准光灵", ap="7", elem="聖",
             gauge="4×3", desc="放出光线状的诱导弹，专门打头部。", note="自带聖属性"),
        dict(jp="シングルショット", en="Single Shot", cn="单发射击", ap="4", elem="",
             gauge="7×1", desc="瞄准好的一击，耗 AP 最少。", note=""),
        dict(jp="スターダスト", en="Stardust", cn="星尘", ap="7", elem="",
             gauge="3×4", desc="放出承载星光的冲击波。", note=""),
        dict(jp="スリーウェイ", en="Three-way Attack", cn="三方向射击", ap="6", elem="",
             gauge="5×3", desc="毫无空隙的三方向攻击。", note=""),
        dict(jp="スロートシュート", en="Target Throat", cn="咽喉狙击", ap="6", elem="",
             gauge="10×1", desc="瞄准咽喉的一击，低几率使敌沉默。", note="他站作 AP 7"),
        dict(jp="デュアルタスク", en="Twin Shot", cn="双发速射", ap="6", elem="",
             gauge="6×2", desc="高速放出的神速二连射。", note=""),
        dict(jp="フレークプラップ", en="Shrapnel Shatter", cn="散弹爆裂", ap="9", elem="炎",
             gauge="3×8", desc="正面射出无数散弹，抢 HIT 数的主力。", note="他站写作「フレールクラップ」"),
        dict(jp="フレアシュート", en="Flare Shot", cn="炎矢", ap="6", elem="炎",
             gauge="10×1", desc="裹着火焰的一击。", note="自带炎属性"),
        dict(jp="フレイムシュート", en="Flame Shot", cn="爆炎箭", ap="9", elem="炎",
             gauge="16×1", desc="命中后爆裂的箭。", note="自带炎属性"),
        dict(jp="ポイズンシュート", en="Poison Shot", cn="毒箭", ap="6", elem="土",
             gauge="9×1", desc="带猛毒的一击，低几率中毒。", note="自带土属性"),
        dict(jp="ライジングウィスプ", en="Rising Wisp", cn="升腾光灵", ap="8", elem="聖",
             gauge="7×2", desc="放出冲天而起的诱导弹。", note="自带聖属性"),
        dict(jp="リストリクトディストーション", en="Binding Distortion", cn="束缚扭曲", ap="8",
             elem="", gauge="3×HIT数", desc="以空间扭曲拘束敌人，段数随命中数增长。", note=""),
        dict(jp="バスターシュート", en="Smashing Shot", cn="冲击射击", ap="9", elem="",
             gauge="18×1", desc="伴随冲击波的强力一击。", note="红莲迷宫取得后全员习得"),
    ],
    "魔术师": [
        dict(jp="バーンストーム", en="Fire Storm", cn="炎爆风暴", ap="18", elem="炎",
             gauge="25 Hit", desc="炎属性单体魔法，伤害取术者 MAG 与对象 RST。", note=""),
        dict(jp="クールダンセル", en="Frigid Damsel", cn="冰刃贵妇", ap="16", elem="氷",
             gauge="25 Hit（8+7+9）", desc="氷属性魔法，一定几率冻结；伤害取术者 Lv。", note=""),
        dict(jp="ライトニングボルト", en="Lightning Bolt", cn="雷光击", ap="17", elem="雷",
             gauge="4×6", desc="雷属性魔法，一定几率麻痹，暴击率偏高。", note=""),
        dict(jp="ポイズンブロウ", en="Poison Blow", cn="毒雾吐息", ap="17", elem="土",
             gauge="28 Hit", desc="土属性魔法，一定几率中毒，伤害稳定。", note=""),
        dict(jp="プリズミックミサイル", en="Prismatic Missile", cn="棱镜飞弹", ap="21", elem="聖",
             gauge="5×7", desc="聖属性魔法，一定几率附加异常，伤害大幅依赖术者 Lv。", note=""),
        dict(jp="ダークセイヴァー", en="Dark Savior", cn="暗黑救主", ap="21", elem="闇",
             gauge="29 Hit（9+6+14）", desc="闇属性魔法，伤害大幅依赖术者 Lv。", note=""),
    ],
}

# ══════════════════════════════════════════════════════════════════
# 各职业登场英灵（顺序＝青珠之星表列顺序）与逐招习得 Lv
#   0 / 空字符串 ＝ 该角色不习得（不会出现在该角色的招式表里）
#   "SG"     ＝ 红莲迷宫（セラフィックゲート）取得同名道具后习得
# ══════════════════════════════════════════════════════════════════
LEARN = {
    "轻战士": {
        "chars": ["杰西卡", "希尔菲德", "莉雪露", "塞蕾斯", "缇莉丝", "琪尔克", "弗劳迪尔", "拉希卡", "克雷森特", "露茵"],
        "levels": {
            "アサルトステップ":  [1, 1, 6, 38, 1, 8, 0, 1, 7, 1],
            "エナジースティール": [43, 0, 0, 45, 0, 1, 0, 32, 0, 30],
            "オーバースピン":    [0, 0, 31, 23, 16, 32, 40, 1, 1, 1],
            "サプライズスロー":   [1, 9, 0, 15, 8, 0, 0, 0, 0, 8],
            "サンセットラスター": [1, 1, 1, 0, 1, 1, 1, 0, 0, 0],
            "シャドウスナップ":   [0, 0, 0, 0, 0, 0, 24, 16, 1, 17],
            "ソウルピアシング":   [0, 0, 0, 1, 24, 40, 0, 0, 38, 38],
            "ダブルウインド":    [7, 1, 1, 30, 40, 1, 32, 8, 0, 0],
            "トライクルセイド":   [35, 17, 14, 0, 32, 16, 8, 24, 30, 12],
            "ホーリィスマイト":   [0, 34, 40, 0, 48, 48, 48, 0, 0, 0],
            "マジックロック":    [0, 26, 23, 0, 0, 0, 0, 0, 1, 0],
            "ミスティファントム": [52, 0, 0, 1, 0, 0, 16, 40, 46, 22],
            "レイアップソード":   [16, 0, 1, 7, 1, 0, 1, 1, 22, 0],
            "レイダウンソード":   [0, 43, 0, 1, 0, 24, 0, 0, 14, 1],
            "レゾネイトペイン":   [25, 51, 48, 0, 0, 0, 1, 48, 0, 0],
            "セカンドルイーン":   ["SG"] * 10,
        },
    },
    "重战士": {
        "chars": ["克拉德", "罗兰德", "亚伦", "赞德", "迪恩", "阿多尼斯", "法尔克斯", "埃伦", "基尔姆", "杰拉德"],
        "levels": {
            "アームドブレイク":        [0, 0, 0, 0, 6, 1, 0, 0, 17, 1],
            "アイアンバッシュ":        [8, 0, 23, 0, 14, 31, 0, 0, 9, 16],
            "オーバーレフト":          [1, 16, 0, 1, 0, 15, 15, 0, 1, 40],
            "カーレントスパイン":       [0, 48, 0, 0, 40, 0, 48, 32, 0, 0],
            "クイックスタップ":        [16, 0, 1, 23, 1, 7, 7, 0, 42, 1],
            "サイドスイングカット":     [1, 1, 1, 14, 0, 0, 1, 8, 0, 0],
            "スウィープダイブ":        [1, 0, 14, 1, 31, 23, 0, 48, 50, 24],
            "ストラクチャーシュート":    [0, 1, 1, 40, 0, 0, 0, 1, 0, 0],
            "ドレイディッドラディアス":  [24, 24, 31, 1, 48, 48, 32, 1, 1, 32],
            "バスタースイング":        [0, 1, 6, 31, 23, 0, 1, 1, 29, 8],
            "フォービッドノイズ":      [0, 40, 0, 0, 0, 0, 23, 16, 0, 0],
            "ブラストキック":          [40, 8, 40, 3, 0, 1, 0, 24, 34, 0],
            "ブラッディカスケード":     [48, 32, 48, 48, 1, 40, 40, 40, 0, 48],
            "リムーブハード":          [32, 0, 0, 0, 0, 1, 0, 0, 1, 0],
            "ロウアースプリット":       [0, 0, 0, 0, 1, 0, 1, 0, 0, 1],
            "ソニックエッジ":          ["SG"] * 10,
        },
    },
    "弓战士": {
        "chars": ["克莉丝蒂", "纱绀", "艾尔德", "菲蕾丝", "米莉蒂亚", "莉莉亚", "阿尔卡纳", "索菲拉", "阿特蕾西娅", "莉迪亚"],
        "levels": {
            "ウェイブモーション":          [24, 46, 0, 0, 0, 42, 1, 16, 0, 8],
            "ウェザリングオーダー":        [0, 31, 32, 15, 9, 0, 1, 8, 8, 1],
            "エイミングウィスプ":          [0, 17, 0, 45, 0, 1, 40, 40, 0, 0],
            "シングルショット":            [1, 0, 9, 0, 1, 1, 0, 0, 0, 0],
            "スターダスト":                [8, 0, 40, 37, 43, 25, 1, 48, 32, 1],
            "スリーウェイ":                [1, 0, 0, 0, 0, 0, 7, 1, 16, 0],
            "スロートシュート":            [16, 0, 16, 22, 17, 33, 32, 24, 0, 16],
            "デュアルタスク":              [1, 1, 1, 0, 1, 8, 0, 1, 1, 1],
            "フレークプラップ":            [0, 24, 0, 1, 35, 0, 24, 0, 1, 23],
            "フレアシュート":              [0, 8, 0, 1, 26, 17, 16, 0, 1, 0],
            "フレイムシュート":            [32, 39, 1, 1, 52, 0, 0, 0, 24, 46],
            "ポイズンシュート":            [0, 1, 1, 7, 1, 0, 0, 1, 0, 0],
            "ライジングウィスプ":          [40, 0, 48, 0, 0, 1, 0, 0, 40, 31],
            "リストリクトディストーション": [48, 1, 24, 30, 0, 50, 48, 32, 48, 38],
            "バスターシュート":            ["SG"] * 10,
        },
    },
    "魔术师": {
        "chars": ["米特拉", "阿尔姆", "沃尔塔", "卡农", "普索隆", "法兰特", "塞尔维亚", "泽农", "魔智", "伊吉斯"],
        "levels": {
            "バーンストーム":        [16, 28, 8, 8, 1, 16, 8, 1, 8, 28],
            "クールダンセル":        [1, 8, 28, 28, 28, 8, 16, 27, 28, 1],
            "ライトニングボルト":    [8, 1, 16, 16, 16, 1, 1, 15, 16, 16],
            "ポイズンブロウ":        [28, 16, 1, 1, 8, 28, 28, 6, 1, 8],
            "プリズミックミサイル":  [43, 45, 45, 55, 55, 45, 45, 54, 48, 45],
            "ダークセイヴァー":      [55, 43, 48, 45, 45, 48, 55, 42, 45, 48],
        },
    },
}


def _lv_key(lv):
    """习得顺序：数字由小到大，SG 排最后。"""
    if lv == "SG":
        return 9999
    return int(lv)


def moves_for(cn):
    """返回某位英灵的通常技列表（按习得 Lv 升序，SG 在最后）。

    每项：{jp, en, cn, ap, elem, gauge, desc, note, lv}
    """
    for cls, table in LEARN.items():
        chars = table["chars"]
        if cn not in chars:
            continue
        idx = chars.index(cn)
        out = []
        for mv in MOVES[cls]:
            lv = table["levels"].get(mv["jp"], [0] * len(chars))[idx]
            if not lv:
                continue
            out.append({
                "jp": mv["jp"], "en": mv["en"], "cn": mv["cn"], "ap": mv["ap"],
                "elem": mv["elem"], "gauge": mv["gauge"], "desc": mv["desc"],
                "note": mv["note"], "lv": str(lv),
            })
        out.sort(key=lambda m: _lv_key(m["lv"]))
        return out
    return []


def cls_moves(cls):
    """返回某职业的完整通常技表（不含习得 Lv）。"""
    return [dict(m) for m in MOVES.get(cls, [])]


def totals():
    """返回 (招式种类总数, 角色-招式 条目总数)。"""
    kinds = sum(len(v) for v in MOVES.values())
    pairs = sum(
        1
        for table in LEARN.values()
        for i in range(len(table["chars"]))
        for jp in table["levels"]
        for lv in [table["levels"][jp][i]]
        if lv
    )
    return kinds, pairs



# ══════════════════════════════════════════════════════════════════
# 魔术师菜单魔法（辅助・回复系；只有魔术师英灵能学，逐人习得 Lv 不同）
#   来源：青珠之星 各英灵页；lv 0 ＝ 加入时已习得（导出时记为 1）
# ══════════════════════════════════════════════════════════════════
MENU_SPELLS = [
    dict(en='Might Reinforce', jp='マイトレインフォース', cn='力量强化', ap='18', elem='', desc='我方一人 STR ×1.5', note='不可叠加'),
    dict(en='Guard Reinforce', jp='ガードレインフォース', cn='守护强化', ap='15', elem='', desc='我方一人 RDM・RST ×1.5', note='不可叠加'),
    dict(en='Spell Reinforce', jp='スペルレインフォース', cn='法术强化', ap='18', elem='', desc='我方一人 MAG ×1.5', note='不可叠加'),
    dict(en='Sap Power', jp='レデュースパワー', cn='削弱力量', ap='15', elem='', desc='以目标为中心范围内敌人 ATK 下降', note=''),
    dict(en='Sap Guard', jp='レデュースガード', cn='削弱防御', ap='15', elem='', desc='范围内敌人 RDM 下降', note=''),
    dict(en='Prevent Sorcery', jp='プリベントソーサリー', cn='封咒', ap='15', elem='', desc='封住敌人咏唱（一定几率沉默）', note=''),
    dict(en='Reflect Sorcery', jp='リフレクトソーサリー', cn='反射术法', ap='22', elem='', desc='把魔法反射回施术者', note='只反射一次'),
    dict(en='Heal', jp='キュアプラムス', cn='治愈之泉', ap='35', elem='', desc='回复我方一人 HP（最大值的 80%）', note=''),
    dict(en='Invoke Feather', jp='エヴォークフェザー', cn='唤魂之羽', ap='40', elem='', desc='复活我方一人', note=''),
    dict(en='Glacial Blizzard', jp='グラシアルブリザード', cn='冰河暴雪', ap='20', elem='氷', desc='范围内敌人冰属性伤害', note='吃术者 Lv'),
    dict(en='Thunder Storm', jp='サンダーストーム', cn='雷暴', ap='20', elem='雷', desc='范围内敌人雷属性伤害', note='会心率高'),
    dict(en='Explosion', jp='エクスプロージョン', cn='爆裂', ap='20', elem='炎', desc='范围内敌人炎属性伤害', note='吃 MAG 与目标 RST'),
    dict(en='Earth Grave', jp='アースグレイブ', cn='大地之墓', ap='20', elem='土', desc='范围内敌人土属性伤害', note='伤害稳定'),
    dict(en='Normalize', jp='オーディナリーシェイプ', cn='复原', ap='12', elem='', desc='解除我方一人全部状态异常', note=''),
    dict(en='Astral Maze', jp='アストラルメイズ', cn='星界迷宫', ap='24', elem='', desc='把范围内敌人传送出场（从战斗中消失）', note=''),
    dict(en='Spiritual Thorn', jp='スピリテュアルソーン', cn='灵魂荆棘', ap='28', elem='', desc='单体即死', note=''),
    dict(en='Chaotic Rune', jp='カオティックルーン', cn='混沌符文', ap='24', elem='', desc='范围内敌人 ATK・MAG・HIT・AVD・RDM・RST 全部 −20%', note=''),
]

MENU_LEARN = {
    '米特拉': {'Normalize': 5, 'Glacial Blizzard': 10, 'Might Reinforce': 12, 'Thunder Storm': 18, 'Heal': 20, 'Sap Power': 22, 'Guard Reinforce': 25, 'Invoke Feather': 30, 'Spell Reinforce': 32, 'Explosion': 34, 'Prevent Sorcery': 36, 'Sap Guard': 38, 'Earth Grave': 41, 'Astral Maze': 45, 'Spiritual Thorn': 48, 'Reflect Sorcery': 51},
    '阿尔姆': {'Sap Power': 0, 'Thunder Storm': 10, 'Sap Guard': 12, 'Explosion': 18, 'Guard Reinforce': 20, 'Spell Reinforce': 22, 'Might Reinforce': 25, 'Normalize': 30, 'Heal': 32, 'Earth Grave': 34, 'Prevent Sorcery': 36, 'Chaotic Rune': 38, 'Glacial Blizzard': 41, 'Spiritual Thorn': 48, 'Reflect Sorcery': 51, 'Astral Maze': 55},
    '沃尔塔': {'Normalize': 5, 'Earth Grave': 10, 'Heal': 12, 'Thunder Storm': 18, 'Spell Reinforce': 20, 'Guard Reinforce': 22, 'Might Reinforce': 25, 'Invoke Feather': 30, 'Sap Power': 32, 'Explosion': 34, 'Prevent Sorcery': 36, 'Sap Guard': 38, 'Glacial Blizzard': 41, 'Astral Maze': 43, 'Reflect Sorcery': 51, 'Spiritual Thorn': 55},
    '卡农': {'Guard Reinforce': 5, 'Earth Grave': 10, 'Sap Power': 12, 'Explosion': 18, 'Heal': 20, 'Spell Reinforce': 22, 'Sap Guard': 25, 'Might Reinforce': 30, 'Normalize': 32, 'Glacial Blizzard': 34, 'Prevent Sorcery': 36, 'Chaotic Rune': 38, 'Thunder Storm': 41, 'Spiritual Thorn': 43, 'Astral Maze': 48, 'Reflect Sorcery': 51},
    '普索隆': {'Guard Reinforce': 0, 'Explosion': 10, 'Sap Guard': 12, 'Earth Grave': 18, 'Sap Power': 20, 'Might Reinforce': 22, 'Heal': 25, 'Normalize': 30, 'Spell Reinforce': 32, 'Thunder Storm': 34, 'Invoke Feather': 38, 'Prevent Sorcery': 40, 'Glacial Blizzard': 41, 'Astral Maze': 43, 'Spiritual Thorn': 48, 'Reflect Sorcery': 55},
    '法兰特': {'Normalize': 5, 'Explosion': 10, 'Guard Reinforce': 12, 'Glacial Blizzard': 18, 'Heal': 20, 'Sap Power': 22, 'Sap Guard': 25, 'Might Reinforce': 30, 'Spell Reinforce': 32, 'Earth Grave': 34, 'Prevent Sorcery': 36, 'Invoke Feather': 38, 'Thunder Storm': 41, 'Astral Maze': 43, 'Reflect Sorcery': 51, 'Spiritual Thorn': 55},
    '塞尔维亚': {'Normalize': 5, 'Explosion': 10, 'Heal': 12, 'Thunder Storm': 18, 'Guard Reinforce': 20, 'Invoke Feather': 22, 'Sap Power': 25, 'Might Reinforce': 30, 'Spell Reinforce': 32, 'Glacial Blizzard': 34, 'Prevent Sorcery': 36, 'Sap Guard': 38, 'Earth Grave': 41, 'Astral Maze': 43, 'Spiritual Thorn': 48, 'Reflect Sorcery': 51},
    '泽农': {'Heal': 5, 'Explosion': 9, 'Normalize': 12, 'Earth Grave': 17, 'Guard Reinforce': 20, 'Might Reinforce': 22, 'Spell Reinforce': 25, 'Invoke Feather': 30, 'Sap Power': 32, 'Thunder Storm': 33, 'Prevent Sorcery': 35, 'Sap Guard': 38, 'Glacial Blizzard': 40, 'Spiritual Thorn': 44, 'Astral Maze': 47, 'Reflect Sorcery': 50, 'Chaotic Rune': 52},
    '魔智': {'Sap Guard': 5, 'Earth Grave': 10, 'Sap Power': 12, 'Glacial Blizzard': 18, 'Spell Reinforce': 20, 'Heal': 22, 'Normalize': 25, 'Guard Reinforce': 30, 'Might Reinforce': 32, 'Explosion': 34, 'Prevent Sorcery': 36, 'Chaotic Rune': 38, 'Thunder Storm': 41, 'Spiritual Thorn': 43, 'Reflect Sorcery': 51, 'Astral Maze': 55},
    '伊吉斯': {'Normalize': 5, 'Thunder Storm': 10, 'Guard Reinforce': 12, 'Glacial Blizzard': 18, 'Heal': 20, 'Sap Power': 22, 'Sap Guard': 25, 'Spell Reinforce': 30, 'Might Reinforce': 32, 'Explosion': 34, 'Prevent Sorcery': 36, 'Invoke Feather': 38, 'Earth Grave': 41, 'Astral Maze': 43, 'Reflect Sorcery': 51, 'Spiritual Thorn': 55},
}


def spells_for(cn):
    """返回某位英灵的菜单魔法列表（仅魔术师有），按习得 Lv 升序；lv=1 表示加入时已习得。"""
    lvmap = MENU_LEARN.get(cn)
    if not lvmap:
        return []
    out = []
    for mv in MENU_SPELLS:
        if mv['en'] not in lvmap:
            continue
        lv = lvmap[mv['en']]
        out.append({
            'jp': mv['jp'], 'en': mv['en'], 'cn': mv['cn'], 'ap': mv['ap'],
            'elem': mv['elem'], 'desc': mv['desc'], 'note': mv['note'],
            'lv': '1' if lv == 0 else str(lv),  # 0＝加入时已习得，统一记作 1（与主角团 spells 一致）
        })
    out.sort(key=lambda m: (int(m['lv']) if m['lv'].isdigit() else 9999))
    return out

if __name__ == "__main__":
    k, p = totals()
    print("职业数 %d / 招式种类 %d / 角色-招式条目 %d" % (len(MOVES), k, p))
    for cls, table in LEARN.items():
        print("\n== %s ==" % cls)
        for cn in table["chars"]:
            ms = moves_for(cn)
            lvs = " ".join("%s%d" % (m["jp"][:6], _lv_key(m["lv"]) if m["lv"] != "SG" else 0) for m in ms)
            print("%-6s %2d 招" % (cn, len(ms)))
