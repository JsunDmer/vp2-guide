package com.vp2.guide.data

import org.json.JSONObject

/** 英灵（战魂） */
data class Einherjar(
    val id: Int = 0,
    val cn: String = "",
    val en: String = "",
    val jp: String = "",
    val cls: String = "",
    val dungeon: String = "",
    val relic: String = "",
    val prob: String = "",
    val years: String = "",
    val skill: String = "",
    /** 初始技能在 skills.json 里对应的日文名（可点/可展示详情） */
    val skillRefs: List<String> = emptyList(),
    val resist: String = "",
    val gm: String = "",
    val after: String = "",
    val itemA: String = "",
    val itemB: String = "",
    val itemC: String = "",
    val conv: String = "",
    val note: String = "",
    val moves: List<AtkMove> = emptyList(),
    /** 魔术师英灵的菜单魔法（其余职业为空）；结构与通常技一致，gauge 留空 */
    val spells: List<AtkMove> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): Einherjar = Einherjar(
            id = o.optInt("id"),
            cn = o.optString("cn"),
            en = o.optString("en"),
            jp = o.optString("jp"),
            cls = o.optString("cls"),
            dungeon = o.optString("dungeon"),
            relic = o.optString("relic"),
            prob = o.optString("prob"),
            years = o.optString("years"),
            skill = o.optString("skill"),
            skillRefs = DataParser.stringList(o.optJSONArray("skillRefs")),
            resist = o.optString("resist"),
            gm = o.optString("gm"),
            after = o.optString("after"),
            itemA = o.optString("itemA"),
            itemB = o.optString("itemB"),
            itemC = o.optString("itemC"),
            conv = o.optString("conv"),
            note = o.optString("note"),
            moves = DataParser.atkMoves(o.optJSONArray("moves")),
            spells = DataParser.atkMoves(o.optJSONArray("spells"))
        )
    }
}

/** 英灵的通常技（按职业通用，逐人习得 Lv 不同） */
data class AtkMove(
    val jp: String = "",
    val en: String = "",
    val cn: String = "",
    val ap: String = "",
    val elem: String = "",
    val gauge: String = "",
    val desc: String = "",
    val note: String = "",
    val lv: String = ""
) {
    companion object {
        fun from(o: JSONObject): AtkMove = AtkMove(
            jp = o.optString("jp"),
            en = o.optString("en"),
            cn = o.optString("cn"),
            ap = o.optString("ap"),
            elem = o.optString("elem"),
            gauge = o.optString("gauge"),
            desc = o.optString("desc"),
            note = o.optString("note"),
            lv = o.optString("lv")
        )
    }
}

/** 招式 */
data class Move(
    val cn: String = "",
    val en: String = "",
    val ap: String = "",
    val spec: String = "",
    val heat: String = "",
    val eff: String = "",
    val extra: String = "",
    val note: String = "",
    // 以下四个字段是主角团招式补全时加的；英灵招式（AtkMove）走自己的数据类
    val jp: String = "",           // 日文原名
    val lv: String = "",           // 习得 Lv；SG ＝ 红莲迷宫（炽天使之门）宝箱技
    val elem: String = "",         // 自带属性
    val kind: String = ""          // 通常技 / 菜单魔法 / 大魔法
) {
    companion object {
        fun from(o: JSONObject): Move = Move(
            cn = o.optString("cn"),
            en = o.optString("en"),
            ap = o.optString("ap"),
            spec = o.optString("spec"),
            heat = o.optString("heat"),
            eff = o.optString("eff"),
            extra = o.optString("extra"),
            note = o.optString("note"),
            jp = o.optString("jp"),
            lv = o.optString("lv"),
            elem = o.optString("elem"),
            kind = o.optString("kind")
        )
    }
}

/** 主角团成员 */
data class PartyMember(
    val cn: String = "",
    val en: String = "",
    val cls: String = "",
    val join: String = "",
    val leave: String = "",
    val skill: String = "",
    val skillRefs: List<String> = emptyList(),
    val sc: String = "",
    val note: String = "",
    val quote: String = "",
    val aka: List<String> = emptyList(),
    val rewards: List<Reward> = emptyList(),
    val moves: List<Move> = emptyList(),
    /** 菜单魔法 / 大魔法（只有部分角色有） */
    val spells: List<Move> = emptyList(),
    /** 变身形态（目前只有阿莉夏的「真·瓦尔基里」）另存一张表 */
    val altTitle: String = "",
    val altNote: String = "",
    val altMoves: List<Move> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): PartyMember = PartyMember(
            cn = o.optString("cn"),
            en = o.optString("en"),
            cls = o.optString("cls"),
            join = o.optString("join"),
            leave = o.optString("leave"),
            skill = o.optString("skill"),
            skillRefs = DataParser.stringList(o.optJSONArray("skillRefs")),
            sc = o.optString("sc"),
            note = o.optString("note"),
            quote = o.optString("quote"),
            aka = DataParser.stringList(o.optJSONArray("aka")),
            rewards = DataParser.rewards(o.optJSONArray("rewards")),
            moves = DataParser.moves(o.optJSONArray("moves")),
            spells = DataParser.moves(o.optJSONArray("spells")),
            altTitle = o.optString("altTitle"),
            altNote = o.optString("altNote"),
            altMoves = DataParser.moves(o.optJSONArray("altMoves"))
        )
    }
}

/** 离队奖励 */
data class Reward(
    val char: String = "",
    val whenText: String = "",
    val lv: String = "",
    val item: String = "",
    val spec: String = ""
) {
    companion object {
        fun from(o: JSONObject): Reward = Reward(
            char = o.optString("char"),
            whenText = o.optString("when"),
            lv = o.optString("lv"),
            item = o.optString("item"),
            spec = o.optString("spec")
        )
    }
}

/** 指南段落 */
sealed class Block {
    data class P(val text: String) : Block()
    data class Bullets(val items: List<String>) : Block()
    data class Kv(val items: List<Pair<String, String>>) : Block()
    data class Tbl(val headers: List<String>, val rows: List<List<String>>) : Block()
}

/** 指南章节 */
data class Section(
    val key: String = "",
    val group: String = "",
    val title: String = "",
    val sub: String = "",
    val blocks: List<Block> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): Section = Section(
            key = o.optString("key"),
            group = o.optString("group"),
            title = o.optString("title"),
            sub = o.optString("sub"),
            blocks = DataParser.blocks(o.optJSONArray("blocks"))
        )
    }
}

/** 装备分类 */
data class EquipCat(
    val key: String = "",
    val name: String = "",
    val sub: String = "",
    val note: String = "",
    val rune: String = ""
) {
    companion object {
        fun from(o: JSONObject): EquipCat = EquipCat(
            key = o.optString("key"),
            name = o.optString("name"),
            sub = o.optString("sub"),
            note = o.optString("note"),
            rune = o.optString("rune")
        )
    }
}

/** 装备（武器 / 防具 / 饰品） */
data class EquipItem(
    val cat: String = "",
    val jp: String = "",
    val cn: String = "",
    val rune: String = "",
    // 实物形态（戒指 / 护符吊坠 / 宝珠矿石 …），由 tools/item_shape.py 在导出时生成
    val shape: String = "",
    val stats: String = "",
    val eff: String = "",
    val get: String = "",
    /** 是否可放决之技：可 / 不可 / 空（非武器） */
    val soulCrush: String = "",
    /** 攻击回数（武器） */
    val attacks: String = ""
) {
    companion object {
        fun from(o: JSONObject): EquipItem = EquipItem(
            cat = o.optString("cat"),
            jp = o.optString("jp"),
            cn = o.optString("cn"),
            rune = o.optString("rune"),
            shape = o.optString("shape"),
            stats = o.optString("stats"),
            eff = o.optString("eff"),
            get = o.optString("get"),
            soulCrush = o.optString("soulCrush"),
            attacks = o.optString("attacks")
        )
    }
}

/** 装备图鉴整包 */
data class EquipDoc(
    val cats: List<EquipCat> = emptyList(),
    val items: List<EquipItem> = emptyList()
)

/** 技能 */
data class Skill(
    val type: String = "",
    val jp: String = "",
    val cn: String = "",
    val cp: String = "",
    val ch: String = "",
    val color: String = "",
    val runes: String = "",
    val eff: String = "",
    val tip: String = ""
) {
    companion object {
        fun from(o: JSONObject): Skill = Skill(
            type = o.optString("type"),
            jp = o.optString("jp"),
            cn = o.optString("cn"),
            cp = o.optString("cp"),
            ch = o.optString("ch"),
            color = o.optString("color"),
            runes = o.optString("runes"),
            eff = o.optString("eff"),
            tip = o.optString("tip")
        )
    }
}

/** 技能类型 */
data class SkillType(
    val key: String = "",
    val name: String = "",
    val sub: String = "",
    val note: String = ""
) {
    companion object {
        fun from(o: JSONObject): SkillType = SkillType(
            key = o.optString("key"),
            name = o.optString("name"),
            sub = o.optString("sub"),
            note = o.optString("note")
        )
    }
}

/** 技能整包（含系统说明与 CP 表） */
data class SkillDoc(
    val types: List<SkillType> = emptyList(),
    val cp: List<Pair<String, String>> = emptyList(),
    val system: List<Pair<String, String>> = emptyList(),
    val skills: List<Skill> = emptyList()
)

/** 封印石 */
data class SealStone(
    val jp: String = "",
    val cn: String = "",
    val cost: String = "",
    val origin: String = "",
    val tag: String = "",
    val eff: String = "",
    val tip: String = ""
) {
    companion object {
        fun from(o: JSONObject): SealStone = SealStone(
            jp = o.optString("jp"),
            cn = o.optString("cn"),
            cost = o.optString("cost"),
            origin = o.optString("origin"),
            tag = o.optString("tag"),
            eff = o.optString("eff"),
            tip = o.optString("tip")
        )
    }
}

/** 封印石整包 */
data class StoneDoc(
    val origins: List<String> = emptyList(),
    val system: List<Pair<String, String>> = emptyList(),
    val stones: List<SealStone> = emptyList()
)

/** 迷宫里的敌人（LA＝部位破坏/最后一击掉落，常是唯一来源，单独成列） */
data class DungeonEnemy(
    val name: String = "",
    val nameCn: String = "",
    val hp: String = "",
    val weak: String = "",
    val la: String = "",
    val laCn: String = "",
    val drop: String = "",
    val dropCn: String = "",
    val exp: String = "",
    val oth: String = ""
) {
    companion object {
        fun from(o: JSONObject): DungeonEnemy = DungeonEnemy(
            name = o.optString("name"),
            nameCn = o.optString("cn"),
            hp = o.optString("hp"),
            weak = o.optString("weak"),
            la = o.optString("la"),
            laCn = o.optString("laCn"),
            drop = o.optString("drop"),
            dropCn = o.optString("dropCn"),
            exp = o.optString("exp"),
            oth = o.optString("oth")
        )
    }
}

/** 迷宫内可取得的封印石（只带精简字段，详情去封印石 Tab） */
data class DungeonStone(
    val jp: String = "",
    val cn: String = "",
    val cost: String = "",
    val tag: String = ""
) {
    companion object {
        fun from(o: JSONObject): DungeonStone = DungeonStone(
            jp = o.optString("jp"),
            cn = o.optString("cn"),
            cost = o.optString("cost"),
            tag = o.optString("tag")
        )
    }
}

/** 迷宫内可招的战魂（需物质化的遗物） */
data class DungeonEin(
    val cn: String = "",
    val en: String = "",
    val cls: String = "",
    val relic: String = ""
) {
    companion object {
        fun from(o: JSONObject): DungeonEin = DungeonEin(
            cn = o.optString("cn"),
            en = o.optString("en"),
            cls = o.optString("cls"),
            relic = o.optString("relic")
        )
    }
}

/** Boss 打法手册里的一场（来自 BOSSES.md，已中文化） */
data class BossGuide(
    val name: String = "",
    val jp: String = "",
    val round: String = "",           // 首轮 / 复访 / 隐藏 / 最终
    val hp: String = "",
    val weak: String = "",
    val resist: String = "",
    val drops: String = "",
    val phases: List<String> = emptyList(),
    val tips: List<String> = emptyList(),
    val notes: List<String> = emptyList(),
    val enemy: String = ""            // 对应敌人图鉴的中文名，点 Boss 名可跳敌人详情
) {
    companion object {
        fun from(o: JSONObject): BossGuide = BossGuide(
            name = o.optString("name"),
            jp = o.optString("jp"),
            round = o.optString("round"),
            hp = o.optString("hp"),
            weak = o.optString("weak"),
            resist = o.optString("resist"),
            drops = o.optString("drops"),
            phases = DataParser.stringList(o.optJSONArray("phases")),
            tips = DataParser.stringList(o.optJSONArray("tips")),
            notes = DataParser.stringList(o.optJSONArray("notes")),
            enemy = o.optString("enemy")
        )
    }
}

/** 城镇商店的一件交易品：分类（武器/防具/饰品/消耗品）、价格（可空） */
data class ShopGood(
    val cn: String = "",
    val jp: String = "",
    val cat: String = "",
    val price: String = ""
) {
    companion object {
        fun from(o: JSONObject): ShopGood = ShopGood(
            cn = o.optString("cn"),
            jp = o.optString("jp"),
            cat = o.optString("cat"),
            price = o.optString("price")
        )
    }
}

/** 城镇商店的一件合成品：价格与所需材料（「名称×数量」） */
data class ShopRecipe(
    val cn: String = "",
    val jp: String = "",
    val price: String = "",
    val mats: List<String> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): ShopRecipe = ShopRecipe(
            cn = o.optString("cn"),
            jp = o.optString("jp"),
            price = o.optString("price"),
            mats = DataParser.stringList(o.optJSONArray("mats"))
        )
    }
}

/** 城镇的一处商店：普通交易品 + 可制作（合成）品 */
data class Shop(
    val name: String = "",
    val goods: List<ShopGood> = emptyList(),
    val recipes: List<ShopRecipe> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): Shop = Shop(
            name = o.optString("name"),
            goods = DataParser.shopGoods(o.optJSONArray("goods")),
            recipes = DataParser.shopRecipes(o.optJSONArray("recipes"))
        )
    }
}

/** 迷宫 */
data class Dungeon(
    val jp: String = "",
    val cn: String = "",
    val ch: Int = 1,
    val kind: String = "dg",          // town / dg / sg
    val shop: Boolean = false,
    val verified: Boolean = false,    // 敌人表 / 宝箱清单是否已逐条核对
    val boss: String = "",
    // Boss 打法手册：按该迷宫过滤出来的条目（同一迷宫可能有复访、隐藏或分层的多场）
    val bossGuide: List<BossGuide> = emptyList(),
    val chests: List<String> = emptyList(),
    // 宝箱的中文版，与 chests 逐条对应；旧数据没有这个字段时为空，界面退回显示日文
    val chestsCn: List<String> = emptyList(),
    val enemies: List<DungeonEnemy> = emptyList(),
    val tips: List<String> = emptyList(),
    val stones: List<DungeonStone> = emptyList(),
    val einherjar: List<DungeonEin> = emptyList(),
    // 城镇商店（交易品与合成品）；非城镇为空
    val shops: List<Shop> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): Dungeon = Dungeon(
            jp = o.optString("jp"),
            cn = o.optString("cn"),
            ch = o.optInt("ch", 1),
            kind = o.optString("kind", "dg"),
            shop = o.optBoolean("shop"),
            verified = o.optBoolean("verified"),
            boss = o.optString("boss"),
            bossGuide = DataParser.bossGuides(o.optJSONArray("bossGuide")),
            chests = DataParser.stringList(o.optJSONArray("chests")),
            chestsCn = DataParser.stringList(o.optJSONArray("chestsCn")),
            enemies = DataParser.dungeonEnemies(o.optJSONArray("enemies")),
            tips = DataParser.stringList(o.optJSONArray("tips")),
            stones = DataParser.dungeonStones(o.optJSONArray("stones")),
            einherjar = DataParser.dungeonEins(o.optJSONArray("einherjar")),
            shops = DataParser.shops(o.optJSONArray("shops"))
        )
    }
}

data class DungeonDoc(
    val chapters: List<Pair<String, String>> = emptyList(),   // 编号 -> 名称（不含 ch=0）
    val dungeons: List<Dungeon> = emptyList()
)

/** 敌人图鉴里的一条（可能横跨多个迷宫） */
data class Enemy(
    val name: String = "",
    val nameCn: String = "",
    val hp: String = "",
    val weak: String = "",
    val la: String = "",
    val laCn: String = "",
    val drop: String = "",
    val dropCn: String = "",
    val exp: String = "",
    val oth: String = "",
    val dungeons: List<String> = emptyList(),
    val chapters: List<Int> = emptyList()
) {
    companion object {
        fun from(o: JSONObject): Enemy = Enemy(
            name = o.optString("name"),
            nameCn = o.optString("cn"),
            hp = o.optString("hp"),
            weak = o.optString("weak"),
            la = o.optString("la"),
            laCn = o.optString("laCn"),
            drop = o.optString("drop"),
            dropCn = o.optString("dropCn"),
            exp = o.optString("exp"),
            oth = o.optString("oth"),
            dungeons = DataParser.stringList(o.optJSONArray("dungeons")),
            chapters = DataParser.intList(o.optJSONArray("chapters"))
        )
    }
}

data class EnemyDoc(
    val elements: List<String> = emptyList(),
    val enemies: List<Enemy> = emptyList()
)

/** 物品索引里的一条（装备 + 消耗品/素材），供迷宫页的掉落品 / 宝箱点击后查看 */
data class ItemEntry(
    val cn: String = "",
    val jp: String = "",
    val cat: String = "",        // 装备分类键（sword / acc …）或 素材 / 药水 / 书卷 / 关键道具 / 招式书
    val kind: String = "",       // 装备 / 消耗品/素材
    val shape: String = "",
    val rune: String = "",
    val stats: String = "",
    val eff: String = "",
    val get: String = "",
    /** 武器是否可放决之技：可 / 不可 / 空 */
    val soulCrush: String = "",
    /** 攻击回数（武器） */
    val attacks: String = ""
) {
    companion object {
        fun from(o: JSONObject): ItemEntry = ItemEntry(
            cn = o.optString("cn"),
            jp = o.optString("jp"),
            cat = o.optString("cat"),
            kind = o.optString("kind"),
            shape = o.optString("shape"),
            rune = o.optString("rune"),
            stats = o.optString("stats"),
            eff = o.optString("eff"),
            get = o.optString("get"),
            soulCrush = o.optString("soulCrush"),
            attacks = o.optString("attacks")
        )
    }
}
