# -*- coding: utf-8 -*-
"""主角团 10 人的通常技 / 决之技 / 菜单魔法 —— 逐人完整表。

为什么单独一个文件
    英灵（战魂）的通常技「按职业通用」，所以放在 einherjar_moves.py（53 种 × 40 人）；
    但主角团 10 人是**人手一套、互不通用**，而且每人还有专属 Soul Crush（决之技）、
    部分人另有菜单魔法。两边数据结构完全不同，硬塞一个文件只会互相拖累。

数据源（三站交叉，冲突一律写进 note，不取平均、不静默择一）
    主表（习得 Lv / 属性 / 决之技槽增量 / 效果文）：青珠の星々「メインキャラクター」
        https://www.seiju.info/vp2/chara/charactor.html
    交叉核对（AP / 段数）：VP2 シルメリア 攻略wiki「通常攻撃技」
        http://gamekouryaku.com/vp2/41.html
    官方英译名（北美版招式名）：Valkyrie Profile Wiki 英文版 Attack / Magic 分类
        https://valkyrieprofile.fandom.com/wiki/Category:Attack
        https://valkyrieprofile.fandom.com/wiki/Category:Magic
        ※ 英文维基没收录的招式一律留空 en（不自己造英文名），UI 会自动省略那一行。

字段
    jp    日文原名（游戏内显示，主表拼写）
    en    官方英文名；"" ＝ 英文维基未收，不敢自造
    cn    中文直译参考（本作无官方中文名）
    ap    AP 消耗（"—" ＝ 该招式不吃 AP，如决之技/宝箱技）
    lv    习得 Lv；"SG" ＝ 红莲迷宫（セラフィックゲート）宝箱技
    spec  决之技槽增加量的「每段×段数」写法，与英灵侧同一口径
    heat  合计热量（由 spec 算出；"Hit数" 类招式无法预估，记 "—"）
    elem  自带属性（"" ＝ 无属性）
    eff   效果（浮空/倒地/吹飞/气绝/石化…）；"—" ＝ 无
    extra 附加特性（长按吹飞、格挡无视、几率即死…）
    note  用法备注 / 他站数值差异
"""

# ══════════════════════════════════════════════════════════════════
# 通常技（顺序＝主表顺序，游戏内菜单亦按假名排序）
# ══════════════════════════════════════════════════════════════════
MOVES = {

    # ── 阿莉夏／希尔梅利亚（轻战士・剑）─────────────────────────────
    "阿莉夏／希尔梅利亚": [
        dict(jp="ミラージュピアス", en="Mirage Pierce", cn="幻影刺击", ap="8", lv="1",
             spec="12×1", heat="12", elem="", eff="—", extra="格挡无视",
             note="初期就有的强力招，前期清怪神器。"),
        dict(jp="カッティングエッジ", en="Cutting Edge", cn="切入边缘", ap="6", lv="1",
             spec="10×1", heat="10", elem="", eff="—", extra="—",
             note="低 AP 的万能垫招，1ST 位放它连段最顺。"),
        dict(jp="インプライリアクト", en="", cn="上挑反应", ap="7", lv="1",
             spec="9×1", heat="9", elem="", eff="浮空", extra="下段起手",
             note="早期唯一的浮空起手。英文名英文维基未收。"),
        dict(jp="ターンアラウンド", en="Turnaround", cn="回身斩", ap="5", lv="8",
             spec="12×1", heat="12", elem="", eff="—", extra="低几率气绝",
             note="最便宜的起手；旋转扫腿，注意浮游敌人可能扫空。"),
        dict(jp="クロスラッシュ", en="Cross Slash", cn="交叉斩", ap="7", lv="14",
             spec="3×3", heat="9", elem="", eff="浮空＋倒地", extra="—",
             note="一刀挑起、二刀斩落：浮空后再打倒，AP 回复是平时 4 倍。"),
        dict(jp="トライクルセイド", en="Tri Crusade", cn="三重圣战", ap="8", lv="20",
             spec="3×3", heat="9", elem="", eff="浮空", extra="—",
             note="空中也能发，能把敌人挑得很高。"),
        dict(jp="ディープインパクト", en="Deep Impact", cn="深冲击", ap="6", lv="30",
             spec="4×2", heat="8", elem="", eff="—", extra="长按吹飞",
             note="稳定多段，横薙。"),
        dict(jp="ガストウィンドウ", en="", cn="疾风窗", ap="8", lv="38",
             spec="5×3", heat="15", elem="", eff="—", extra="足部判定",
             note="真空波扫脚，判定极低——绝不要接在浮空之后。他站拼作「ガストウインドウ」。"),
        dict(jp="スパイラルピアス", en="Spiral Pierce", cn="螺旋刺击", ap="9", lv="49",
             spec="5×3", heat="15", elem="", eff="—", extra="低几率气绝",
             note="主力输出，伤害集中在第 3 击，别按太快。"),
        dict(jp="スカイハイエッジ", en="Sky-high Edge", cn="高空刃", ap="9", lv="SG",
             spec="4×3", heat="12", elem="", eff="—", extra="—",
             note="红莲迷宫宝箱技。判定跨度大，接浮空后较好打全。"),
    ],

    # ── 鲁法斯（弓战士・弓）────────────────────────────────────────
    "鲁法斯": [
        dict(jp="スリーウェイ", en="Three-way Attack", cn="三向射", ap="6", lv="1",
             spec="5×3", heat="15", elem="", eff="—", extra="—",
             note="无死角的三方向射击，开局三招之一。"),
        dict(jp="サンダーアロー", en="Thunder Arrow", cn="雷光箭", ap="7", lv="1",
             spec="6×2", heat="12", elem="雷", eff="—", extra="—",
             note="附雷的单发箭，序盘主力。"),
        dict(jp="アブソリュートウェイブ", en="Absolute Wave", cn="绝对波动", ap="8", lv="1",
             spec="5×4", heat="20", elem="", eff="—", extra="—",
             note="把蓄起的力一次放出，四段判定都宽，连段主力。"),
        dict(jp="ウェザリングオーダー", en="Weathering Order", cn="风化敕令", ap="7", lv="6",
             spec="9×1", heat="9", elem="", eff="石化", extra="高几率石化",
             note="高几率石化——早期抓稀有敌人、拖住难缠 Boss 的实用招。"),
        dict(jp="エイミングウィスプ", en="Aiming Wisp", cn="瞄准鬼火", ap="7", lv="12",
             spec="4×3", heat="12", elem="聖", eff="—", extra="—",
             note="光线状诱导弹，会自己拐弯追人。"),
        dict(jp="フリージングランサー", en="Freezing Lance", cn="冰结长枪", ap="8", lv="17",
             spec="3×Hit数", heat="—", elem="氷", eff="冻结", extra="低几率冻结",
             note="冰枪连击，段数随命中数变化，热量无法预估。"),
        dict(jp="レイティングソーン", en="", cn="裂空荆棘", ap="7", lv="25",
             spec="2×Hit数", heat="—", elem="", eff="—", extra="—",
             note="残留冲击波追打，专门刷 HIT 数（小体型敌人打不中）。英文名他站作 Rating Zone。"),
        dict(jp="フレークプラップ", en="Flake Flap", cn="散弹拍翅", ap="9", lv="34",
             spec="3×8", heat="24", elem="炎", eff="—", extra="—",
             note="正面八连散弹，热量极高；他站拼作「フレークフラップ」。"),
        dict(jp="サンダーフォール", en="Thunder Fall", cn="雷光落下", ap="8", lv="44",
             spec="5×3", heat="15", elem="雷", eff="—", extra="—",
             note="上空落下的三连击；一说命中回 AP（本站表未载，仅作参考）。"),
        dict(jp="サンダーブレイク", en="Thunder Break", cn="雷光破", ap="9", lv="SG",
             spec="6×3", heat="18", elem="雷", eff="—", extra="—",
             note="红莲迷宫宝箱技，雷属性三连射，收尾用。"),
    ],

    # ── 迪兰（重战士・大剑）────────────────────────────────────────
    "迪兰": [
        dict(jp="ヘビーウェイト", en="Heavyweight", cn="重压", ap="6", lv="1",
             spec="11×1", heat="11", elem="", eff="—", extra="长按吹飞",
             note="势大力沉的一击，长按可吹飞。"),
        dict(jp="ダブルスイング", en="Double Swing", cn="双重挥击", ap="7", lv="1",
             spec="6×2", heat="12", elem="", eff="—", extra="—",
             note="左右两连斩，稳定的垫招。"),
        dict(jp="アブソリュートグランス", en="", cn="绝对一闪", ap="8", lv="1",
             spec="14×1", heat="14", elem="", eff="—", extra="低几率气绝",
             note="浑身力气的振り下ろし，单段热量全角色前三。他站拼作「アブソリュートランス」。"),
        dict(jp="ハイエンドスパイク", en="High Spike", cn="高端践踏", ap="6", lv="7",
             spec="10×1", heat="10", elem="", eff="—", extra="低几率气绝、破部位 Break +40%",
             note="破部位时 Break 概率额外 +40%，是开局抢进 Break Mode 的关键。"),
        dict(jp="グランドエッジ", en="Ground Edge", cn="大地之刃", ap="6", lv="13",
             spec="10×1", heat="10", elem="", eff="—", extra="—",
             note="扫脚的横斩，被围住时好用。"),
        dict(jp="ブラストキック", en="Blast Kick", cn="爆破踢", ap="7", lv="19",
             spec="12×1", heat="12", elem="", eff="吹飞", extra="—",
             note="一脚踢飞，把人踢到墙边弹回来的瞬间补刀伤害 ×1.5。"),
        dict(jp="ツイスタースイング", en="Twister Swing", cn="旋风挥击", ap="7", lv="28",
             spec="5×2", heat="10", elem="", eff="浮空", extra="—",
             note="挑起后横斩；他站 AP 作 8。"),
        dict(jp="スピンエッジ", en="Spin Edge", cn="旋转刃", ap="7", lv="36",
             spec="10×1", heat="10", elem="", eff="—", extra="—",
             note="借离心力的回旋斩，范围比看上去大。"),
        dict(jp="フルスイング", en="Full Swing", cn="全力挥击", ap="9", lv="46",
             spec="15×1", heat="15", elem="", eff="—", extra="长按吹飞",
             note="单段热量最高的普通技之一，适合当收尾。"),
        dict(jp="ディスメンバーレギオン", en="Dismember Legion", cn="肢解军团", ap="8", lv="SG",
             spec="4×8", heat="32", elem="", eff="—", extra="—",
             note="红莲迷宫宝箱技，靠巨体冲撞的 8 段，热量全角色最高。"),
    ],

    # ── 雷欧娜（轻战士・剑，第 3 章末离队）──────────────────────────
    "雷欧娜": [
        dict(jp="サンセットラスター", en="Sunset Luster", cn="落日余晖", ap="6", lv="1",
             spec="9×1", heat="9", elem="", eff="—", extra="—",
             note="上段振り下ろし，开局最稳的一刀。"),
        dict(jp="アサルトステップ", en="Assault Step", cn="突进步", ap="5", lv="1",
             spec="3×2", heat="6", elem="", eff="—", extra="—",
             note="压低身位的快速突刺，最便宜的起手。"),
        dict(jp="レイダウンソード", en="", cn="伏地斩", ap="7", lv="1",
             spec="2×4", heat="8", elem="", eff="倒地", extra="—",
             note="先破势再从上斩下，四段但单段热量低。"),
        dict(jp="サプライズスロー", en="Sneaky Throw", cn="奇袭投掷", ap="6", lv="1",
             spec="6×2", heat="12", elem="", eff="—", extra="—",
             note="藏刀偷袭，起手快。"),
        dict(jp="オーバースピン", en="Overspin", cn="过旋踢", ap="6", lv="12",
             spec="13×1", heat="13", elem="", eff="—", extra="低几率气绝",
             note="带势的回旋踢，单段热量不错。"),
        dict(jp="ダブルウインド", en="Double Wind", cn="双风斩", ap="8", lv="20",
             spec="5×2", heat="10", elem="", eff="—", extra="—",
             note="上段两连斩。"),
        dict(jp="ソウルピアシング", en="Soul Pierce", cn="灵魂穿刺", ap="8", lv="27",
             spec="8×1", heat="8", elem="", eff="—", extra="低几率即死",
             note="瞄准要害，低概率即死——清杂兵时偶尔一步到位。"),
        dict(jp="トライクルセイド", en="Tri Crusade", cn="三重圣战", ap="8", lv="35",
             spec="3×3", heat="9", elem="", eff="浮空", extra="—",
             note="与阿莉夏同名的挑空三连。"),
        dict(jp="ミスティファントム", en="Mist Phantom", cn="雾幻连击", ap="9", lv="42",
             spec="2×4", heat="8", elem="", eff="—", extra="—",
             note="快到看不清的四连击，段数多适合刷 HIT。"),
        dict(jp="セカンドルイーン", en="Second Ruin", cn="二度破灭", ap="9", lv="SG",
             spec="2×6", heat="12", elem="", eff="—", extra="—",
             note="红莲迷宫宝箱技，剑压六连击——轻战士英灵的 SG 招也是它。"),
    ],

    # ── 亚琉哲（重战士・大剑）──────────────────────────────────────
    "亚琉哲": [
        dict(jp="ハイウインド", en="High Wind", cn="高风斩", ap="7", lv="1",
             spec="10×1", heat="10", elem="", eff="—", extra="—",
             note="上段大振り，从 VP1 沿用的老招牌。"),
        dict(jp="レンチングスイング", en="Wrenching Swing", cn="扭转挥击", ap="6", lv="1",
             spec="9×1", heat="9", elem="", eff="—", extra="长按吹飞",
             note="水平横扫，长按可吹飞；他站拼作「レンングスイング」。"),
        dict(jp="スピニングバックナックル", en="Spinning Back-Knuckle", cn="旋身背拳", ap="6", lv="1",
             spec="12×1", heat="12", elem="", eff="—", extra="低几率气绝、长按吹飞",
             note="护手背拳，起手热量高。"),
        dict(jp="インクレブルエイク", en="", cn="惊异重击", ap="7", lv="8",
             spec="11×1", heat="11", elem="", eff="—", extra="必定衰弱",
             note="必ず衰弱させる＝必定附加衰弱，对高攻 Boss 很有用。"),
        dict(jp="トータルエンド", en="Total End", cn="终焉一击", ap="5", lv="13",
             spec="8×1", heat="8", elem="", eff="—", extra="—",
             note="打近处脚下，最便宜的收尾。"),
        dict(jp="ダブルウインド", en="Double Wind", cn="双风斩", ap="8", lv="19",
             spec="5×2", heat="10", elem="", eff="—", extra="—",
             note="上段两连斩。"),
        dict(jp="ロストライフ", en="Lost Life", cn="失魂斩", ap="6", lv="28",
             spec="10×1", heat="10", elem="", eff="—", extra="追击倒地",
             note="对倒地敌人的追击，倒地连段里很值。"),
        dict(jp="ストリームエッジ", en="", cn="疾流刃", ap="8", lv="36",
             spec="5×2", heat="10", elem="", eff="—", extra="—",
             note="疾风般的连续攻击。英文名英文维基未收。"),
        dict(jp="ストームエッジ", en="Storm Edge", cn="暴风刃", ap="9", lv="46",
             spec="6×2", heat="12", elem="", eff="—", extra="—",
             note="比疾流刃更重的两连斩；他站 AP 作 8。"),
        dict(jp="デッドエンド", en="Dead End", cn="死路", ap="8", lv="SG",
             spec="13×1", heat="13", elem="", eff="—", extra="长按吹飞",
             note="红莲迷宫宝箱技，全力一击，重战士里单段伤害最高之一。"),
    ],

    # ── 雷扎德·瓦雷斯（魔术师・杖）──────────────────────────────────
    # 魔术师的「通常攻撃」就是属性魔法，另外还有大魔法与菜单魔法（见 SPELLS）
    "雷扎德·瓦雷斯": [
        dict(jp="バーンストーム", en="Fire Storm", cn="炎爆风暴", ap="18", lv="1",
             spec="25 Hit", heat="—", elem="炎", eff="—", extra="吃 MAG 与目标 RST",
             note="炎属性单体魔法，序盘主力。"),
        dict(jp="ポイズンブロウ", en="Poison Blow", cn="毒雾", ap="17", lv="7",
             spec="28 Hit", heat="—", elem="土", eff="毒", extra="稳定伤害",
             note="土属性毒雾，一定几率中毒。"),
        dict(jp="クールダンセル", en="Frigid Damsel", cn="冷酷少女", ap="16", lv="12",
             spec="25 Hit（8+7+9）", heat="—", elem="氷", eff="冻结", extra="吃术者 Lv",
             note="冰精三段连击，伤害只吃等级不吃 MAG。"),
        dict(jp="ライトニングボルト", en="Lightning Bolt", cn="雷霆电击", ap="17", lv="23",
             spec="4×6", heat="24", elem="雷", eff="麻痺", extra="会心率高",
             note="雷属性直线电光，6 段且会心率高。"),
        dict(jp="ダークセイヴァー", en="Dark Savior", cn="暗黑救主", ap="21", lv="30",
             spec="29 Hit（9+6+14）", heat="—", elem="闇", eff="—", extra="吃术者 Lv",
             note="巨大剑刺击，伤害大幅依赖等级。"),
        dict(jp="プリズミックミサイル", en="Prismatic Missile", cn="棱镜飞弹", ap="21", lv="55",
             spec="5×7", heat="35", elem="聖", eff="低几率状态异常", extra="吃术者 Lv",
             note="圣属性 7 段，热量 35 是普通技里最高一档。"),
        dict(jp="グランドトリガー", en="", cn="大地扳机", ap="—", lv="1",
             spec="35 Hit", heat="—", elem="炎", eff="—", extra="大魔法（决之技位）",
             note="炎属性大魔法，35 段；热量满时按决之技发动。"),
        dict(jp="ペイルフレアー", en="Pale Flare", cn="苍白耀斑", ap="—", lv="—",
             spec="44 Hit", heat="—", elem="闇", eff="—", extra="需装魔杖アポカリプス（SG）",
             note="换武器就换大魔法：红莲迷宫拿到魔杖「アポカリプス」后才会出现。"),
        dict(jp="ファントムディストラクション", en="Phantom Destruction", cn="幻影破坏", ap="—", lv="—",
             spec="65 Hit", heat="—", elem="聖", eff="—", extra="需装聖杖ミリオンテラー（SG）",
             note="装圣杖「ミリオンテラー」后的 65 段大魔法，全角色段数最高。"),
    ],

    # ── 布拉姆斯（特殊・不死王）────────────────────────────────────
    "布拉姆斯": [
        dict(jp="ブラッディナックル", en="Bloody Knuckle", cn="血腥指节", ap="6", lv="1",
             spec="10×1", heat="10", elem="", eff="—", extra="低几率气绝",
             note="从头顶砸下的单手拳。"),
        dict(jp="バックワードフロウ", en="", cn="后退流动", ap="7", lv="1",
             spec="10×1", heat="10", elem="", eff="—", extra="背击",
             note="钻进怀里再打，自带背击判定，倍率低但通用。"),
        dict(jp="デッドリーレイド", en="Deadly Raid", cn="致命突袭", ap="8", lv="1",
             spec="4×3", heat="12", elem="", eff="浮空", extra="—",
             note="向上挑的 3 段，把敌人挑到空中反复追击的起点。"),
        dict(jp="ソウルシェイカー", en="Soul Shaker", cn="灵魂震动", ap="8", lv="49",
             spec="4×3", heat="12", elem="", eff="—", extra="—",
             note="左右 3 连击，判定极广：站着、爬着、飞着都打得到，但出招慢。"),
        dict(jp="オーバーハンマー", en="Overhammer", cn="超重锤", ap="7", lv="51",
             spec="11×1", heat="11", elem="", eff="—", extra="低几率气绝",
             note="从天砸下的重锤；他站表记作 1×1（本站从青珠之星作 11×1）。"),
        dict(jp="アースブレイク", en="Earth Break", cn="大地破坏", ap="8", lv="55",
             spec="4×3", heat="12", elem="", eff="—", extra="—",
             note="压缩魔力砸地，地面崩坏。"),
        dict(jp="ブラッドハーケン", en="", cn="血之钩爪", ap="9", lv="58",
             spec="4×3", heat="12", elem="", eff="—", extra="—",
             note="投掷魔力块。英文名英文维基未收（他站作 Blood Chisel）。"),
        dict(jp="バスターハンマー", en="Buster Hammer", cn="破坏锤", ap="8", lv="61",
             spec="6×2", heat="12", elem="", eff="倒地", extra="第 2 击难命中",
             note="跳起双拳砸地，接不朽打击的标准前置；第 2 击判定小，实用度不如超重锤。"),
        dict(jp="イモータルブロウ", en="Immortal Blow", cn="不朽打击", ap="10", lv="65",
             spec="2×8", heat="16", elem="", eff="浮空", extra="—",
             note="后期主力，8 段把人打到天上，起跳点低，须由锤地技接。"),
        dict(jp="ブラッドレイン", en="Blood Rain", cn="血雨", ap="9", lv="SG",
             spec="4×3", heat="12", elem="闇", eff="—", extra="特殊攻击：吃 MAG 与等级",
             note="红莲迷宫宝箱技，也是他最强招——堆 MAG 比堆 ATK 划算。"),
    ],

    # ── 赫尔（阿莉）（枪兵・长枪）──────────────────────────────────
    "赫尔（阿莉）": [
        dict(jp="サイドスイングカット", en="Sideswiper", cn="侧挥斩", ap="6", lv="1",
             spec="9×1", heat="9", elem="", eff="—", extra="长按吹飞",
             note="横向切り払い，长按可吹飞。"),
        dict(jp="イグジスタンストライアル", en="Trial of Existence", cn="存在试炼", ap="8", lv="1",
             spec="3×3", heat="9", elem="", eff="—", extra="—",
             note="初始 3 连突，判定高，最稳的起手。"),
        dict(jp="フォースアトラクター", en="", cn="原力吸引", ap="5", lv="1",
             spec="7×1", heat="7", elem="", eff="—", extra="拉近敌人",
             note="把被打远的敌人拉回来，速度快、AP 低——枪兵必备的补救手段。"),
        dict(jp="ハリケーンボルト", en="Hurricane Bolt", cn="飓风弹", ap="7", lv="46",
             spec="10×1", heat="10", elem="", eff="浮空", extra="—",
             note="从怀里向上挑。"),
        dict(jp="オーバーアーク", en="Over Arc", cn="超弧斩", ap="6", lv="50",
             spec="10×1", heat="10", elem="", eff="浮空", extra="—",
             note="由下往上挑的弧斩。"),
        dict(jp="アーマーブレイク", en="Armor Break", cn="装甲破坏", ap="7", lv="54",
             spec="10×1", heat="10", elem="", eff="倒地", extra="低几率斩断",
             note="斩断对任何敌人都有效，刷掉落装备时好用。"),
        dict(jp="クライムアトラクター", en="", cn="攀爬吸引", ap="7", lv="58",
             spec="4×2", heat="8", elem="", eff="—", extra="拉近敌人",
             note="比原力吸引慢且贵，一般不用。"),
        dict(jp="ハリケーンレイド", en="Hurricane Raid", cn="飓风突袭", ap="8", lv="62",
             spec="6×2", heat="12", elem="", eff="浮空", extra="—",
             note="卷住敌人向上突的两段。"),
        dict(jp="スプリットダウン", en="Downward Split", cn="下落斩", ap="8", lv="66",
             spec="3×4", heat="12", elem="", eff="倒地", extra="—",
             note="前 3 击判定小，敌人得在胸口～腹部高度才打得全。"),
        dict(jp="アドヴァンスフューリアス", en="Furious Advance", cn="进阶狂怒", ap="10", lv="SG",
             spec="18×1", heat="18", elem="", eff="吹飞", extra="格挡无视、会心上升、魔力 +25%",
             note="红莲迷宫宝箱技，本作三大 BT 招式之一；自带吹飞，常把敌人打太远。"),
    ],

    # ── 芙蕾（特殊・战斗女神）──────────────────────────────────────
    "芙蕾": [
        dict(jp="サンダーストライク", en="Thunder Strike", cn="雷霆一击", ap="8", lv="1",
             spec="3×3", heat="9", elem="雷光", eff="—", extra="2/3 攻击力受 MAG 影响",
             note="右腕放出圣雷，雷光双属性。"),
        dict(jp="バーストショット", en="Burst Shot", cn="爆裂射击", ap="8", lv="1",
             spec="3×4", heat="12", elem="炎", eff="—", extra="落地炸裂",
             note="着弹点会爆炸，扫群体方便。"),
        dict(jp="ビクトリーソード", en="Victory Sword", cn="胜利之剑", ap="10", lv="1",
             spec="2×6", heat="12", elem="", eff="—", extra="—",
             note="在敌人周围生出一排刀，6 段。"),
        dict(jp="サイドフラップ", en="Side Flap", cn="侧翼拍击", ap="7", lv="51",
             spec="12×1", heat="12", elem="", eff="—", extra="背击",
             note="绕到背后回旋踢，自带背击。"),
        dict(jp="ルージュストライク", en="Rouge Strike", cn="绯红一击", ap="8", lv="54",
             spec="3×3", heat="9", elem="炎光", eff="—", extra="—",
             note="右腕放出裁罚之炎。"),
        dict(jp="スラップビート", en="Slap Beat", cn="拍击节拍", ap="9", lv="57",
             spec="2×5", heat="10", elem="", eff="—", extra="—",
             note="正面连续拍打 5 段。"),
        dict(jp="ミスティックチェイン", en="Mystic Chain", cn="神秘连锁", ap="9", lv="60",
             spec="3×5", heat="15", elem="", eff="—", extra="—",
             note="5 段连击，热量不错。"),
        dict(jp="ヘブンリィパニッシュメント", en="Heavenly Punishment", cn="天罚", ap="42", lv="63",
             spec="10×16", heat="160", elem="", eff="—", extra="会心上升",
             note="AP 42、16 段——全游戏最贵的普通技；他站作 14 段（本站从青珠之星作 16 段）。"),
        dict(jp="クライシスポイント", en="Crisis Point", cn="危机点", ap="8", lv="66",
             spec="2×5", heat="10", elem="", eff="倒地", extra="格挡无视、会心上升",
             note="最实用的起手：格挡无视＋倒地＋会心上升三合一。"),
        dict(jp="メビウスライド", en="", cn="莫比乌斯滑行", ap="10", lv="69",
             spec="13×1", heat="13", elem="", eff="—", extra="背击",
             note="绕背重击，且几乎能接上任何招式——连协万能的起手。"),
    ],

    # ── 蕾娜丝（轻战士・剑）────────────────────────────────────────
    "蕾娜丝": [
        dict(jp="ボルトスラッシュ", en="Bolt Slash", cn="闪电斩", ap="6", lv="1",
             spec="10×1", heat="10", elem="", eff="倒地", extra="—",
             note="起手；倒地后方向修正全失效。"),
        dict(jp="モーメントスライド", en="Moment Slide", cn="瞬间滑行", ap="5", lv="1",
             spec="12×1", heat="12", elem="", eff="—", extra="低几率气绝",
             note="最便宜的扫脚滑铲。"),
        dict(jp="バーティカルレイド", en="Vertical Raid", cn="垂直突袭", ap="7", lv="1",
             spec="6×2", heat="12", elem="", eff="浮空", extra="—",
             note="下段两段上挑。"),
        dict(jp="グリムフォース", en="", cn="冷酷之力", ap="6", lv="51",
             spec="9×1", heat="9", elem="", eff="—", extra="长按吹飞",
             note="水平两断的一击；他站 AP 作 9。"),
        dict(jp="フェザーセイル", en="", cn="羽翼航行", ap="7", lv="54",
             spec="12×1", heat="12", elem="", eff="浮空", extra="低几率气绝",
             note="由下往上的回旋踢，把敌人从脚底踢上天。"),
        dict(jp="グロウイングピアス", en="", cn="成长刺击", ap="8", lv="57",
             spec="5×3", heat="15", elem="", eff="—", extra="低几率气绝",
             note="三击威力平均，判定优于螺旋刺击，倒地敌人也打得到。"),
        dict(jp="マルチプルアタック", en="", cn="多重攻击", ap="9", lv="60",
             spec="3×4", heat="12", elem="", eff="—", extra="—",
             note="伤害集中在第 1 击，后 3 段判定极小。"),
        dict(jp="サクセッションスライド", en="", cn="连续滑行", ap="7", lv="63",
             spec="4×4", heat="16", elem="", eff="—", extra="—",
             note="四连铲，对飞行敌人无效。"),
        dict(jp="ハイウインドラプター", en="", cn="疾风猛禽", ap="8", lv="66",
             spec="13×1", heat="13", elem="", eff="—", extra="—",
             note="蕾娜丝最强招式，体重压上去的一击，判定极高几乎必中。"),
        dict(jp="コードブレイク", en="", cn="代码破坏", ap="8", lv="SG",
             spec="9×1", heat="9", elem="", eff="—", extra="低几率即死（约 25%）",
             note="红莲迷宫宝箱技，把灵魂与肉体切开——杂兵杀手。"),
    ],
}

# ══════════════════════════════════════════════════════════════════
# 菜单魔法 / 大魔法（只有 4 个人有：阿莉夏、鲁法斯、雷扎德、蕾娜丝）
#   kind＝"菜单魔法"（战斗中从菜单施放）或 "大魔法"（魔术师的决之技位）
# ══════════════════════════════════════════════════════════════════
SPELLS = {
    "阿莉夏／希尔梅利亚": [
        dict(jp="キュアプラムス", en="Heal", cn="治愈之泉", ap="35", lv="7", elem="",
             spec="", heat="—", eff="回复我方一人 HP（最大值的 80%）", extra="—",
             note="主角团里只有她会这招，是前期唯一的奶妈。"),
        dict(jp="オーディナリーシェイプ", en="Normalize", cn="复原", ap="12", lv="14", elem="",
             spec="", heat="—", eff="解除我方一人全部状态异常", extra="—",
             note="毒/混乱/沉默/冻结/麻痹/石化/气绝一次全解。"),
        dict(jp="エヴォークフェザー", en="Invoke Feather", cn="唤魂之羽", ap="40", lv="40", elem="",
             spec="", heat="—", eff="复活我方一人", extra="—",
             note="AP 40 很贵，但复活只有这招与本作道具两条路。"),
    ],
    "鲁法斯": [
        dict(jp="レデュースパワー", en="Sap Power", cn="削弱力量", ap="15", lv="10", elem="",
             spec="", heat="—", eff="以目标为中心范围内敌人 ATK 下降", extra="—",
             note="对高攻 Boss 常驻的先手削弱。"),
        dict(jp="レデュースガード", en="Sap Guard", cn="削弱防御", ap="15", lv="23", elem="",
             spec="", heat="—", eff="范围内敌人 RDM 下降", extra="—",
             note="降防后再开连段，物理队收益明显。"),
        dict(jp="プリベントソーサリー", en="Prevent Sorcery", cn="封咒", ap="15", lv="30", elem="",
             spec="", heat="—", eff="封住敌人咏唱（一定几率沉默）", extra="—",
             note="对会大魔法的 Boss 实用。"),
        dict(jp="ガードレインフォース", en="Guard Reinforce", cn="守护强化", ap="15", lv="38", elem="",
             spec="", heat="—", eff="我方一人 RDM・RST ×1.5", extra="不可叠加",
             note="—"),
        dict(jp="スペルレインフォース", en="Spell Reinforce", cn="法术强化", ap="18", lv="50", elem="",
             spec="", heat="—", eff="我方一人 MAG ×1.5", extra="不可叠加",
             note="给雷扎德/芙蕾用。"),
        dict(jp="マイトレインフォース", en="Might Reinforce", cn="力量强化", ap="18", lv="60", elem="",
             spec="", heat="—", eff="我方一人 STR ×1.5", extra="不可叠加",
             note="物理主攻手开连段前挂一下。"),
    ],
    "雷扎德·瓦雷斯": [
        dict(jp="サンダーストーム", en="Thunder Storm", cn="雷暴", ap="20", lv="1", elem="雷",
             spec="", heat="—", eff="范围内敌人雷属性伤害", extra="会心率高",
             note="范围魔法，序盘就能用。"),
        dict(jp="ガードレインフォース", en="Guard Reinforce", cn="守护强化", ap="15", lv="10", elem="",
             spec="", heat="—", eff="我方一人 RDM・RST ×1.5", extra="不可叠加", note="—"),
        dict(jp="エクスプロージョン", en="Explosion", cn="爆裂", ap="20", lv="15", elem="炎",
             spec="", heat="—", eff="范围内炎属性伤害", extra="吃 MAG 与目标 RST", note="—"),
        dict(jp="アースグレイブ", en="Earth Grave", cn="大地之墓", ap="20", lv="18", elem="土",
             spec="", heat="—", eff="范围内土属性伤害", extra="伤害稳定", note="—"),
        dict(jp="スペルレインフォース", en="Spell Reinforce", cn="法术强化", ap="18", lv="20", elem="",
             spec="", heat="—", eff="我方一人 MAG ×1.5", extra="不可叠加", note="—"),
        dict(jp="エヴォークフェザー", en="Invoke Feather", cn="唤魂之羽", ap="40", lv="26", elem="",
             spec="", heat="—", eff="复活我方一人", extra="—", note="—"),
        dict(jp="ダークセイヴァー", en="Dark Savior", cn="暗黑救主", ap="21", lv="30", elem="闇",
             spec="", heat="—", eff="单体闇属性伤害", extra="吃术者 Lv",
             note="与通常技同一招，菜单里也能放。"),
        dict(jp="プリベントソーサリー", en="Prevent Sorcery", cn="封咒", ap="15", lv="34", elem="",
             spec="", heat="—", eff="封住敌人咏唱", extra="—", note="—"),
        dict(jp="スピリテュアルソーン", en="Spiritual Thorn", cn="灵魂荆棘", ap="28", lv="38", elem="",
             spec="", heat="—", eff="单体即死", extra="—",
             note="即死魔法，对杂兵与部分 Boss 有效。"),
        dict(jp="カオティックルーン", en="Chaotic Rune", cn="混沌符文", ap="24", lv="40", elem="",
             spec="", heat="—", eff="范围内敌人 ATK・MAG・HIT・AVD・RDM・RST 全部 −20%", extra="—",
             note="全能力削弱，打长期战极强。"),
        dict(jp="グラシアルブリザード", en="Glacial Blizzard", cn="冰河暴雪", ap="20", lv="43", elem="氷",
             spec="", heat="—", eff="范围内冰属性伤害", extra="吃术者 Lv", note="—"),
        dict(jp="リフレクトソーサリー", en="Reflect Sorcery", cn="反射术法", ap="22", lv="47", elem="",
             spec="", heat="—", eff="把魔法反射回施术者", extra="只反射一次",
             note="对爱放魔法的 Boss 是保命符。"),
        dict(jp="アストラルメイズ", en="Astral Maze", cn="星界迷宫", ap="24", lv="52", elem="",
             spec="", heat="—", eff="把范围内敌人传送出场（从战斗中消失）", extra="—",
             note="不是打死而是送走——不给经验，但能救命。"),
        dict(jp="プリズミックミサイル", en="Prismatic Missile", cn="棱镜飞弹", ap="21", lv="55", elem="聖",
             spec="", heat="—", eff="单体聖属性 7 段", extra="低几率状态异常", note="—"),
        dict(jp="マイトレインフォース", en="Might Reinforce", cn="力量强化", ap="18", lv="60", elem="",
             spec="", heat="—", eff="我方一人 STR ×1.5", extra="不可叠加", note="—"),
    ],
    "蕾娜丝": [
        dict(jp="キュアプラムス", en="Heal", cn="治愈之泉", ap="35", lv="1", elem="",
             spec="", heat="—", eff="回复我方一人 HP（最大值的 80%）", extra="—",
             note="加入时（Lv50）已全部习得，等于自带一套辅助魔法。"),
        dict(jp="オーディナリーシェイプ", en="Normalize", cn="复原", ap="12", lv="1", elem="",
             spec="", heat="—", eff="解除我方一人全部状态异常", extra="—", note="—"),
        dict(jp="エヴォークフェザー", en="Invoke Feather", cn="唤魂之羽", ap="40", lv="1", elem="",
             spec="", heat="—", eff="复活我方一人", extra="—", note="—"),
        dict(jp="マイトレインフォース", en="Might Reinforce", cn="力量强化", ap="18", lv="1", elem="",
             spec="", heat="—", eff="我方一人 STR ×1.5", extra="不可叠加", note="—"),
        dict(jp="ガードレインフォース", en="Guard Reinforce", cn="守护强化", ap="15", lv="1", elem="",
             spec="", heat="—", eff="我方一人 RDM・RST ×1.5", extra="不可叠加", note="—"),
        dict(jp="レデュースパワー", en="Sap Power", cn="削弱力量", ap="15", lv="53", elem="",
             spec="", heat="—", eff="范围内敌人 ATK 下降", extra="—", note="—"),
        dict(jp="スペルレインフォース", en="Spell Reinforce", cn="法术强化", ap="18", lv="56", elem="",
             spec="", heat="—", eff="我方一人 MAG ×1.5", extra="不可叠加", note="—"),
        dict(jp="プリベントソーサリー", en="Prevent Sorcery", cn="封咒", ap="15", lv="58", elem="",
             spec="", heat="—", eff="封住敌人咏唱", extra="—", note="—"),
        dict(jp="レデュースガード", en="Sap Guard", cn="削弱防御", ap="15", lv="62", elem="",
             spec="", heat="—", eff="范围内敌人 RDM 下降", extra="—", note="—"),
        dict(jp="リフレクトソーサリー", en="Reflect Sorcery", cn="反射术法", ap="22", lv="64", elem="",
             spec="", heat="—", eff="把魔法反射回施术者", extra="只反射一次", note="—"),
    ],
}

# ══════════════════════════════════════════════════════════════════
# 阿莉夏的「真·瓦尔基里」形态（第 5 章末觉醒后）
#   同一套招式，但全属性变聖、每段热量 −1、习得 Lv 另算（部分原本 Lv1 的招要重新学）
#   玩家最常问的就是「变身后招式表变了吗」——变了，数值在这里
# ══════════════════════════════════════════════════════════════════
ALT = {
    "阿莉夏／希尔梅利亚": dict(
        title="真·瓦尔基里形态",
        note="第 5 章末觉醒后的形态：全部招式自带聖属性、每段热量 −1，"
             "但「幻影刺击／回身斩／疾风窗／交叉斩」要重新练到 Lv56～64 才会回来。"
             "决之技换成 Nibelung Valesti Three（9 段／+64），无论排在连锁第几位都能把热量补回 100。",
        moves=[
            dict(jp="カッティングエッジ", en="Cutting Edge", cn="切入边缘", ap="6", lv="1",
                 spec="10×1", heat="10", elem="聖", eff="—", extra="—", note="—"),
            dict(jp="インプライリアクト", en="", cn="上挑反应", ap="7", lv="1",
                 spec="9×1", heat="9", elem="聖", eff="浮空", extra="—", note="—"),
            dict(jp="スパイラルピアス", en="Spiral Pierce", cn="螺旋刺击", ap="9", lv="1",
                 spec="5×3", heat="15", elem="聖", eff="—", extra="低几率气绝", note="变身后反而一开始就会。"),
            dict(jp="ミラージュピアス", en="Mirage Pierce", cn="幻影刺击", ap="8", lv="56",
                 spec="12×1", heat="12", elem="聖", eff="—", extra="格挡无视", note="要重新习得。"),
            dict(jp="ターンアラウンド", en="Turnaround", cn="回身斩", ap="5", lv="59",
                 spec="12×1", heat="12", elem="聖", eff="—", extra="低几率气绝", note="要重新习得。"),
            dict(jp="ガストウィンドウ", en="", cn="疾风窗", ap="8", lv="61",
                 spec="5×3", heat="15", elem="聖", eff="—", extra="足部判定", note="要重新习得。"),
            dict(jp="クロスラッシュ", en="Cross Slash", cn="交叉斩", ap="7", lv="64",
                 spec="3×3", heat="9", elem="聖", eff="浮空＋倒地", extra="—", note="要重新习得。"),
            dict(jp="トライクルセイド", en="Tri Crusade", cn="三重圣战", ap="8", lv="67",
                 spec="3×3", heat="9", elem="聖", eff="浮空", extra="—", note="—"),
            dict(jp="ディープインパクト", en="Deep Impact", cn="深冲击", ap="6", lv="69",
                 spec="4×2", heat="8", elem="聖", eff="—", extra="长按吹飞", note="—"),
            dict(jp="スカイハイエッジ", en="Sky-high Edge", cn="高空刃", ap="9", lv="SG",
                 spec="4×3", heat="12", elem="聖", eff="—", extra="—", note="红莲迷宫宝箱技。"),
        ],
    ),
}


# ── 供外部调用的取值函数 ─────────────────────────────────────────
def moves_for(name):
    """返回该角色的通常技列表（已补 kind 字段），无数据返回 []。"""
    out = []
    for m in MOVES.get(name, []):
        row = dict(m)
        row.setdefault("kind", "通常技")
        out.append(row)
    return out


def spells_for(name):
    """菜单魔法 / 大魔法。"""
    out = []
    for m in SPELLS.get(name, []):
        row = dict(m)
        row.setdefault("kind", "大魔法" if "大魔法" in row.get("extra", "") else "菜单魔法")
        out.append(row)
    return out


def alt_moves_for(name):
    a = ALT.get(name)
    if not a:
        return None, "", ""
    return [dict(m, kind="通常技") for m in a["moves"]], a["title"], a["note"]


def totals():
    """自检用：(角色数, 通常技总数, 菜单魔法总数, 决之技槽/合计热量异常条数)"""
    n_move = sum(len(v) for v in MOVES.values())
    n_spell = sum(len(v) for v in SPELLS.values())
    bad = []
    for name, rows in MOVES.items():
        for m in rows:
            if m["spec"] and "Hit" not in m["spec"] and "×" in m["spec"]:
                seg, cnt = m["spec"].split("×")
                if seg.isdigit() and cnt.isdigit() and int(seg) * int(cnt) != int(m["heat"] or 0):
                    bad.append((name, m["cn"], m["spec"], m["heat"]))
    return len(MOVES), n_move, n_spell, bad


if __name__ == "__main__":
    chars, n_move, n_spell, bad = totals()
    print("主角团 %d 人 / 通常技 %d 条 / 菜单魔法·大魔法 %d 条" % (chars, n_move, n_spell))
    for name in MOVES:
        lvs = [m["lv"] for m in MOVES[name]]
        print("  %-16s %2d 招  Lv %s" % (name, len(MOVES[name]), "/".join(lvs)))
    print("决之技槽×段数 与合计热量不一致：", bad if bad else "无")
    miss_en = sum(1 for v in MOVES.values() for m in v if not m["en"])
    print("英文名留空（英文维基未收）：%d 条" % miss_en)
    for name in SPELLS:
        print("  [魔法] %-16s %d 条" % (name, len(SPELLS[name])))
