package com.vp2.guide.data

import org.json.JSONArray

internal object DataParser {

    fun moves(arr: JSONArray?): List<Move> {
        if (arr == null) return emptyList()
        val list = ArrayList<Move>(arr.length())
        for (i in 0 until arr.length()) list.add(Move.from(arr.getJSONObject(i)))
        return list
    }

    fun atkMoves(arr: JSONArray?): List<AtkMove> {
        if (arr == null) return emptyList()
        val list = ArrayList<AtkMove>(arr.length())
        for (i in 0 until arr.length()) list.add(AtkMove.from(arr.getJSONObject(i)))
        return list
    }

    fun stringList(arr: JSONArray?): List<String> {
        if (arr == null) return emptyList()
        val list = ArrayList<String>(arr.length())
        for (i in 0 until arr.length()) list.add(arr.optString(i))
        return list
    }

    fun equipCats(arr: JSONArray?): List<EquipCat> {
        if (arr == null) return emptyList()
        val list = ArrayList<EquipCat>(arr.length())
        for (i in 0 until arr.length()) list.add(EquipCat.from(arr.getJSONObject(i)))
        return list
    }

    fun equipItems(arr: JSONArray?): List<EquipItem> {
        if (arr == null) return emptyList()
        val list = ArrayList<EquipItem>(arr.length())
        for (i in 0 until arr.length()) list.add(EquipItem.from(arr.getJSONObject(i)))
        return list
    }

    fun stones(arr: JSONArray?): List<SealStone> {
        if (arr == null) return emptyList()
        val list = ArrayList<SealStone>(arr.length())
        for (i in 0 until arr.length()) list.add(SealStone.from(arr.getJSONObject(i)))
        return list
    }

    fun skillTypes(arr: JSONArray?): List<SkillType> {
        if (arr == null) return emptyList()
        val list = ArrayList<SkillType>(arr.length())
        for (i in 0 until arr.length()) list.add(SkillType.from(arr.getJSONObject(i)))
        return list
    }

    fun skills(arr: JSONArray?): List<Skill> {
        if (arr == null) return emptyList()
        val list = ArrayList<Skill>(arr.length())
        for (i in 0 until arr.length()) list.add(Skill.from(arr.getJSONObject(i)))
        return list
    }

    /** k/v 形式的有序列表（CP 表、系统说明） */
    fun pairs(arr: JSONArray?): List<Pair<String, String>> {
        if (arr == null) return emptyList()
        val list = ArrayList<Pair<String, String>>(arr.length())
        for (i in 0 until arr.length()) {
            val o = arr.getJSONObject(i)
            list.add(Pair(o.optString("k"), o.optString("v")))
        }
        return list
    }

    fun blocks(arr: JSONArray?): List<Block> {
        if (arr == null) return emptyList()
        val list = ArrayList<Block>(arr.length())
        for (i in 0 until arr.length()) {
            val o = arr.getJSONObject(i)
            when (o.optString("type")) {
                "p" -> list.add(Block.P(o.optString("text")))
                "bullets" -> list.add(Block.Bullets(stringList(o.optJSONArray("items"))))
                "kv" -> {
                    val items = ArrayList<Pair<String, String>>()
                    val ja = o.optJSONArray("items")
                    if (ja != null) {
                        for (k in 0 until ja.length()) {
                            val kv = ja.getJSONObject(k)
                            items.add(Pair(kv.optString("k"), kv.optString("v")))
                        }
                    }
                    list.add(Block.Kv(items))
                }
                "table" -> {
                    val rows = ArrayList<List<String>>()
                    val ja = o.optJSONArray("rows")
                    if (ja != null) {
                        for (k in 0 until ja.length()) rows.add(stringList(ja.optJSONArray(k)))
                    }
                    list.add(Block.Tbl(stringList(o.optJSONArray("headers")), rows))
                }
            }
        }
        return list
    }

    fun dungeonEnemies(arr: JSONArray?): List<DungeonEnemy> {
        if (arr == null) return emptyList()
        val list = ArrayList<DungeonEnemy>(arr.length())
        for (i in 0 until arr.length()) list.add(DungeonEnemy.from(arr.getJSONObject(i)))
        return list
    }

    fun dungeonStones(arr: JSONArray?): List<DungeonStone> {
        if (arr == null) return emptyList()
        val list = ArrayList<DungeonStone>(arr.length())
        for (i in 0 until arr.length()) list.add(DungeonStone.from(arr.getJSONObject(i)))
        return list
    }

    fun dungeonEins(arr: JSONArray?): List<DungeonEin> {
        if (arr == null) return emptyList()
        val list = ArrayList<DungeonEin>(arr.length())
        for (i in 0 until arr.length()) list.add(DungeonEin.from(arr.getJSONObject(i)))
        return list
    }

    fun bossGuides(arr: JSONArray?): List<BossGuide> {
        if (arr == null) return emptyList()
        val list = ArrayList<BossGuide>(arr.length())
        for (i in 0 until arr.length()) list.add(BossGuide.from(arr.getJSONObject(i)))
        return list
    }

    fun shopGoods(arr: JSONArray?): List<ShopGood> {
        if (arr == null) return emptyList()
        val list = ArrayList<ShopGood>(arr.length())
        for (i in 0 until arr.length()) list.add(ShopGood.from(arr.getJSONObject(i)))
        return list
    }

    fun shopRecipes(arr: JSONArray?): List<ShopRecipe> {
        if (arr == null) return emptyList()
        val list = ArrayList<ShopRecipe>(arr.length())
        for (i in 0 until arr.length()) list.add(ShopRecipe.from(arr.getJSONObject(i)))
        return list
    }

    fun shops(arr: JSONArray?): List<Shop> {
        if (arr == null) return emptyList()
        val list = ArrayList<Shop>(arr.length())
        for (i in 0 until arr.length()) list.add(Shop.from(arr.getJSONObject(i)))
        return list
    }

    fun dungeons(arr: JSONArray?): List<Dungeon> {
        if (arr == null) return emptyList()
        val list = ArrayList<Dungeon>(arr.length())
        for (i in 0 until arr.length()) list.add(Dungeon.from(arr.getJSONObject(i)))
        return list
    }

    fun intList(arr: JSONArray?): List<Int> {
        if (arr == null) return emptyList()
        val list = ArrayList<Int>(arr.length())
        for (i in 0 until arr.length()) list.add(arr.optInt(i))
        return list
    }

    fun enemies(arr: JSONArray?): List<Enemy> {
        if (arr == null) return emptyList()
        val list = ArrayList<Enemy>(arr.length())
        for (i in 0 until arr.length()) list.add(Enemy.from(arr.getJSONObject(i)))
        return list
    }

    fun itemEntries(arr: JSONArray?): List<ItemEntry> {
        if (arr == null) return emptyList()
        val list = ArrayList<ItemEntry>(arr.length())
        for (i in 0 until arr.length()) list.add(ItemEntry.from(arr.getJSONObject(i)))
        return list
    }

    fun rewards(arr: JSONArray?): List<Reward> {
        if (arr == null) return emptyList()
        val list = ArrayList<Reward>(arr.length())
        for (i in 0 until arr.length()) list.add(Reward.from(arr.getJSONObject(i)))
        return list
    }
}
