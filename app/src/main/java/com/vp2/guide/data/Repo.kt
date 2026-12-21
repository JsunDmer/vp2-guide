package com.vp2.guide.data

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

/**
 * 离线数据仓库：首次读取时解析 assets/data 下的 JSON，之后内存缓存。
 * 没有网络权限，完全离线可用。
 */
object Repo {

    private var einherjarCache: List<Einherjar>? = null
    private var partyCache: List<PartyMember>? = null
    private var rewardCache: List<Reward>? = null
    private var sectionCache: List<Section>? = null
    private var equipCache: EquipDoc? = null
    private var skillCache: SkillDoc? = null
    private var stoneCache: StoneDoc? = null
    private var dungeonCache: DungeonDoc? = null
    private var enemyCache: EnemyDoc? = null
    private var itemCache: List<ItemEntry>? = null

    private fun text(ctx: Context, name: String): String =
        ctx.assets.open("data/$name").bufferedReader().use { it.readText() }

    fun einherjar(ctx: Context): List<Einherjar> {
        einherjarCache?.let { return it }
        val arr = JSONArray(text(ctx, "einherjar.json"))
        val list = ArrayList<Einherjar>(arr.length())
        for (i in 0 until arr.length()) list.add(Einherjar.from(arr.getJSONObject(i)))
        einherjarCache = list
        return list
    }

    fun party(ctx: Context): List<PartyMember> {
        partyCache?.let { return it }
        val o = JSONObject(text(ctx, "party.json"))
        val arr = o.optJSONArray("members") ?: JSONArray()
        val list = ArrayList<PartyMember>(arr.length())
        for (i in 0 until arr.length()) list.add(PartyMember.from(arr.getJSONObject(i)))
        partyCache = list
        return list
    }

    fun rewards(ctx: Context): List<Reward> {
        rewardCache?.let { return it }
        val o = JSONObject(text(ctx, "party.json"))
        val arr = o.optJSONArray("rewards") ?: JSONArray()
        val list = ArrayList<Reward>(arr.length())
        for (i in 0 until arr.length()) list.add(Reward.from(arr.getJSONObject(i)))
        rewardCache = list
        return list
    }

    fun equipment(ctx: Context): EquipDoc {
        equipCache?.let { return it }
        val o = JSONObject(text(ctx, "equipment.json"))
        val doc = EquipDoc(
            cats = DataParser.equipCats(o.optJSONArray("cats")),
            items = DataParser.equipItems(o.optJSONArray("items"))
        )
        equipCache = doc
        return doc
    }

    fun skills(ctx: Context): SkillDoc {
        skillCache?.let { return it }
        val o = JSONObject(text(ctx, "skills.json"))
        val doc = SkillDoc(
            types = DataParser.skillTypes(o.optJSONArray("types")),
            cp = DataParser.pairs(o.optJSONArray("cp")),
            system = DataParser.pairs(o.optJSONArray("system")),
            skills = DataParser.skills(o.optJSONArray("skills"))
        )
        skillCache = doc
        return doc
    }

    fun sealstones(ctx: Context): StoneDoc {
        stoneCache?.let { return it }
        val o = JSONObject(text(ctx, "sealstones.json"))
        val doc = StoneDoc(
            origins = DataParser.stringList(o.optJSONArray("origins")),
            system = DataParser.pairs(o.optJSONArray("system")),
            stones = DataParser.stones(o.optJSONArray("stones"))
        )
        stoneCache = doc
        return doc
    }

    fun dungeons(ctx: Context): DungeonDoc {
        dungeonCache?.let { return it }
        val o = JSONObject(text(ctx, "dungeons.json"))
        val chapters = ArrayList<Pair<String, String>>()
        val chArr = o.optJSONArray("chapters")
        if (chArr != null) {
            for (i in 0 until chArr.length()) {
                val c = chArr.getJSONObject(i)
                chapters.add(Pair(c.optInt("no").toString(), c.optString("name")))
            }
        }
        val doc = DungeonDoc(
            chapters = chapters,
            dungeons = DataParser.dungeons(o.optJSONArray("dungeons"))
        )
        dungeonCache = doc
        return doc
    }

    fun enemyDex(ctx: Context): EnemyDoc {
        enemyCache?.let { return it }
        val o = JSONObject(text(ctx, "enemies.json"))
        val doc = EnemyDoc(
            elements = DataParser.stringList(o.optJSONArray("elements")),
            enemies = DataParser.enemies(o.optJSONArray("enemies"))
        )
        enemyCache = doc
        return doc
    }

    fun items(ctx: Context): List<ItemEntry> {
        itemCache?.let { return it }
        val o = JSONObject(text(ctx, "items.json"))
        val list = DataParser.itemEntries(o.optJSONArray("items"))
        itemCache = list
        return list
    }

    fun sections(ctx: Context, group: String): List<Section> {
        val all = sectionCache ?: run {
            val o = JSONObject(text(ctx, "guide.json"))
            val arr = o.optJSONArray("sections") ?: JSONArray()
            val list = ArrayList<Section>(arr.length())
            for (i in 0 until arr.length()) list.add(Section.from(arr.getJSONObject(i)))
            sectionCache = list
            list
        }
        return all.filter { it.group == group }
    }
}
