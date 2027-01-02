package com.vp2.guide.ui

import com.vp2.guide.data.Dungeon
import com.vp2.guide.data.ItemEntry

/**
 * 按迷宫流程顺序推算每个迷宫提供的符文。
 * 新增符文 = 该迷宫可获得的符文 - 之前所有迷宫已出现过的符文。
 * Boss 的 LA / 部位掉落不易取得，不计入推算，只算普通敌人掉落、宝箱与商店。
 */
object DungeonRunes {

    data class RuneInfo(
        val all: Set<String>,   // "赤·斩" 格式，该迷宫所有符文
        val new: Set<String>    // 首次出现的符文
    )

    // 颜色/类目归一化（与 RuneIcon.kt 保持一致）
    private val ALIAS = mapOf(
        "红" to "赤", "蓝" to "青", "緑" to "绿", "聖" to "圣",
        "炎" to "火", "氷" to "冰", "闇" to "暗",
        "頭" to "头", "腳" to "足", "發" to "发", "強" to "强", "煉" to "炼", "創" to "创"
    )
    private val COLORS = setOf("赤", "青", "绿")
    private val CATS = setOf(
        "斩", "殴", "穿", "头", "体", "足", "腕",
        "火", "冰", "雷", "土", "圣", "暗",
        "治", "强", "弱", "发", "炼", "反", "创"
    )

    private fun norm(s: String): String = ALIAS[s] ?: s

    /**
     * @param dungeons 按流程顺序排列的迷宫列表（dungeons.json 里的原始顺序）
     * @param items 物品索引（cn → ItemEntry）
     * @return 迷宫中文名 → RuneInfo
     */
    fun compute(dungeons: List<Dungeon>, items: Map<String, ItemEntry>): Map<String, RuneInfo> {
        val dungeonRunes = LinkedHashMap<String, Set<String>>()

        for (d in dungeons) {
            val runes = LinkedHashSet<String>()
            // Boss 在本页敌人表里也有 LA / 部位掉落，但不好拿，计算新符文时排除
            val bossNames = d.bossGuide.mapNotNull { it.enemy }.toSet()
            // 普通敌人掉落（LA + 普通）
            for (e in d.enemies) {
                if (e.nameCn in bossNames) continue
                extractRunes(e.laCn, items, runes)
                extractRunes(e.dropCn, items, runes)
            }
            // 宝箱
            for (c in d.chestsCn) {
                extractRunes(c, items, runes)
            }
            // 商店商品
            for (shop in d.shops) {
                for (g in shop.goods) {
                    val entry = ItemLinker.resolve(g.cn, items) ?: continue
                    val r = normalizeRune(entry.rune) ?: continue
                    runes.add(r)
                }
            }
            dungeonRunes[d.cn] = runes
        }

        val seen = LinkedHashSet<String>()
        val result = LinkedHashMap<String, RuneInfo>()
        for ((cn, runes) in dungeonRunes) {
            val new = runes - seen
            result[cn] = RuneInfo(all = runes, new = new)
            seen.addAll(runes)
        }
        return result
    }

    private fun extractRunes(text: String, items: Map<String, ItemEntry>, out: LinkedHashSet<String>) {
        if (text.isBlank()) return
        val names = ItemLinker.mentioned(text, items)
        for (name in names) {
            val entry = items[name] ?: continue
            val r = normalizeRune(entry.rune) ?: continue
            out.add(r)
        }
    }

    /** 把 "斩·红" / "赤·斩" / "斬·赤" 等变体统一为 "赤·斩"（色·类），非符文返回 null */
    fun normalizeRune(raw: String): String? {
        if (raw.isBlank() || raw == "无色" || raw == "素材") return null
        val tokens = raw.split("·").map { norm(it.trim()) }.filter { it.isNotEmpty() }
        if (tokens.size < 2) return null

        var color: String? = null
        var cat: String? = null
        for (t in tokens) {
            when (t) {
                in COLORS -> color = t
                in CATS -> cat = t
            }
        }
        return if (color != null && cat != null) "$color·$cat" else null
    }
}