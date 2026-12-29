package com.vp2.guide.ui

import androidx.compose.foundation.text.ClickableText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.TextUnit
import com.vp2.guide.data.ItemEntry

/** 文本里的一段：item 非空表示这一段是可点击的物品名（值为 items 里的中文名） */
data class ItemPiece(val text: String, val item: String?)

/**
 * 把「骷髅之器（头）、战士秘药（上半身）」这类掉落 / 宝箱文字切成若干段，
 * 物品名单独成段并标出它的中文名，其余标点、序号、括号里的部位原样保留。
 * 名字里有 `·` 的组合（如「双重搜索·血染之尘」）逐段判断，能对上物品表的才可点。
 */
object ItemLinker {
    private const val CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚"
    private val MULT = Regex("^(.*?)\\s*(×\\d+)$")

    /** 按中文名或「（异写）」「（招式书）」两种带后缀的写法查物品 */
    fun resolve(name: String, items: Map<String, ItemEntry>): ItemEntry? {
        items[name]?.let { return it }
        items[name + "（异写）"]?.let { return it }
        items[name + "（招式书）"]?.let { return it }
        return null
    }

    /** 在一条掉落 / 宝箱文字里找出提到的物品中文名（去重、按出现顺序） */
    fun mentioned(text: String, items: Map<String, ItemEntry>): List<String> {
        val out = LinkedHashSet<String>()
        for (p in split(text, items)) {
            val n = p.item
            if (n != null) out.add(n)
        }
        return out.toList()
    }

    fun split(text: String, items: Map<String, ItemEntry>): List<ItemPiece> {
        if (text.isEmpty()) return emptyList()
        // 「…」开头的整条是走法说明，没有物品
        if (text.trimStart().startsWith("…")) return listOf(ItemPiece(text, null))
        val out = ArrayList<ItemPiece>()
        val segs = splitTop(text)
        for (seg in segs) {
            if (seg.isEmpty()) continue
            // 前导的圈数字、空格、【地点】前缀
            var i = 0
            while (i < seg.length) {
                val ch = seg[i]
                if (ch.isWhitespace() || CIRCLED.indexOf(ch) >= 0) {
                    out.add(ItemPiece(ch.toString(), null)); i++
                } else if (ch == '【') {
                    val e = seg.indexOf('】', i)
                    if (e < 0) break
                    out.add(ItemPiece(seg.substring(i, e + 1), null)); i = e + 1
                } else break
            }
            if (i >= seg.length) continue
            val rest = seg.substring(i)
            val cut = rest.indexOfFirst { it == '（' || it == '(' }
            val head = if (cut >= 0) rest.substring(0, cut) else rest
            val suffix = if (cut >= 0) rest.substring(cut) else ""
            val clean = head.trim()
            val mm = MULT.matchEntire(clean)
            val name = (mm?.groupValues?.get(1) ?: clean).trim()
            val mult = mm?.groupValues?.get(2) ?: ""
            val resolved = resolve(name, items)
            if (resolved != null) {
                out.add(ItemPiece(name, resolved.cn))
                if (mult.isNotEmpty()) out.add(ItemPiece(mult, null))
                if (suffix.isNotEmpty()) out.add(ItemPiece(suffix, null))
            } else if (name.contains("·") && name.split("·").any { resolve(it.trim(), items) != null }) {
                val subs = name.split("·")
                for ((k, sub) in subs.withIndex()) {
                    if (k > 0) out.add(ItemPiece("·", null))
                    val s2 = sub.trim()
                    val r2 = resolve(s2, items)
                    if (r2 != null) out.add(ItemPiece(s2, r2.cn)) else out.add(ItemPiece(sub, null))
                }
                if (mult.isNotEmpty()) out.add(ItemPiece(mult, null))
                if (suffix.isNotEmpty()) out.add(ItemPiece(suffix, null))
            } else {
                out.add(ItemPiece(head, null))
                if (suffix.isNotEmpty()) out.add(ItemPiece(suffix, null))
            }
        }
        return out
    }

    /**
     * 按顶层的顿号、斜杠切分；括号里的不切。
     * 分隔符本身也作为独立片段保留（而不是丢弃），这样 LinkedItemText 拼回去时
     * 才能还原原文；否则相邻物品名会被直接拼在一起（如 "A、B" 变成 "AB"）。
     */
    private fun splitTop(s: String): List<String> {
        val out = ArrayList<String>()
        val buf = StringBuilder()
        var depth = 0
        for (ch in s) {
            if (ch == '（' || ch == '(') depth++
            else if ((ch == '）' || ch == ')') && depth > 0) depth--
            if (depth == 0 && (ch == '、' || ch == '/')) {
                out.add(buf.toString())
                out.add(ch.toString())
                buf.setLength(0)
            } else {
                buf.append(ch)
            }
        }
        out.add(buf.toString())
        return out
    }
}

/** 武器分类键（与 equipment.json 的 cats 对应）：掉落里用 ⚔ 标出来 */
private val WEAPON_CATS = setOf("sword", "great", "bow", "staff", "spear", "knuckle", "ether")

/** 防具分类键：掉落里用 🛡 标出来 */
private val ARMOR_CATS = setOf("head", "body", "arm", "leg")

/** 非装备类道具（消耗品/素材/药水/书卷等）：掉落里用 🧪 标出来 */
private val ITEM_CATS = setOf("素材", "药水", "书卷", "关键道具", "招式书")

/**
 * 可点击物品名的文字：装备按符文色着色（赤 / 青 / 绿 / 无色 / 素材），消耗品与素材保持金色；
 * 武器前标 ⚔，防具前标 🛡，饰品前标 💍，道具/素材前标 🧪。
 */
@Composable
fun LinkedItemText(
    text: String,
    items: Map<String, ItemEntry>,
    color: Color,
    fontSize: TextUnit,
    lineHeight: TextUnit,
    onItem: (ItemEntry) -> Unit,
    modifier: Modifier = Modifier
) {
    val pieces = remember(text, items) { ItemLinker.split(text, items) }
    val annotated = remember(pieces, items) {
        buildAnnotatedString {
            for (p in pieces) {
                val target = p.item
                if (target != null) {
                    val entry = items[target]
                    val cat = entry?.cat.orEmpty()
                    val isWeapon = cat in WEAPON_CATS
                    val isArmor = cat in ARMOR_CATS
                    val isAcc = cat == "acc"
                    val isItem = cat in ITEM_CATS
                    val rune = entry?.rune.orEmpty()
                    val itemColor = if (rune.isNotBlank()) runeColor(rune) else Gold
                    pushStringAnnotation("item", target)
                    val style = if (isWeapon || isArmor) {
                        SpanStyle(color = itemColor, fontWeight = FontWeight.Bold)
                    } else {
                        SpanStyle(color = itemColor)
                    }
                    withStyle(style) {
                        if (isWeapon) append("⚔")
                        if (isArmor) append("🛡")
                        if (isAcc) append("💍")
                        if (isItem) append("🧪")
                        append(p.text)
                    }
                    pop()
                } else {
                    append(p.text)
                }
            }
        }
    }
    ClickableText(
        text = annotated,
        style = TextStyle(color = color, fontSize = fontSize, lineHeight = lineHeight),
        modifier = modifier,
        onClick = { offset ->
            val anns = annotated.getStringAnnotations(tag = "item", start = offset, end = offset)
            val target = anns.firstOrNull()?.item ?: return@ClickableText
            items[target]?.let(onItem)
        }
    )
}
