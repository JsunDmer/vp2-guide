package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.EquipDoc
import com.vp2.guide.data.EquipItem
import com.vp2.guide.data.Enemy

fun runeColor(rune: String): Color {
    val tokens = rune.split("·", "　", " ").map { it.trim() }
    fun mapOne(t: String): Color? = when (runeDisplayName(t)) {
        "赤" -> Color(0xFFFF8F6B)
        "青" -> Color(0xFF8FD0FF)
        "绿" -> Color(0xFFA9E08A)
        "无色", "素材" -> Color(0xFFB9A6D8)
        else -> null
    }
    for (t in tokens) mapOne(t)?.let { return it }
    return InkDim
}

@Composable
fun EquipScreen(
    doc: EquipDoc,
    embedded: Boolean = false,
    state: EquipState = remember { EquipState() },
    enemies: List<Enemy> = emptyList(),
    onEnemy: (Enemy) -> Unit = {}
) {
    val query = state.query
    val cat = state.cat
    val shape = state.shape
    val scOnly = state.scOnly

    val shown = doc.items.filter { e ->
        (cat == "all" || e.cat == cat) &&
            (shape == "all" || e.shape == shape) &&
            (!scOnly || e.soulCrush == "可") && (
            query.isBlank() ||
                e.cn.contains(query) ||
                e.jp.contains(query) ||
                e.eff.contains(query, ignoreCase = true) ||
                e.get.contains(query, ignoreCase = true) ||
                shapeLabel(e.shape).contains(query)
            )
    }
    val cur = doc.cats.firstOrNull { it.key == cat }
    // 当前分类下有那些形态（只有饰品需要按形态筛选；其它分类一种装备对应一种形态）
    val shapeCounts: Map<String, Int> = if (cat == "acc") {
        doc.items.filter { it.cat == "acc" }.groupingBy { it.shape }.eachCount()
    } else emptyMap()
    val shapeFiltered = shape != "all"

    Column(modifier = Modifier.fillMaxSize()) {
        if (!embedded) ScreenHeader("装备图鉴", "EQUIPMENT · ${shown.size} / ${doc.items.size}")

        OutlinedTextField(
            value = query,
            onValueChange = { state.query = it },
            singleLine = true,
            placeholder = { Text("搜索名称 / 效果 / 入手地点", fontSize = 13.sp, color = InkFaint) },
            trailingIcon = {
                if (query.isNotEmpty()) {
                    Text(
                        "清除", color = Gold, fontSize = 12.sp,
                        modifier = Modifier.padding(end = 8.dp).clickable { state.query = "" }
                    )
                }
            },
            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp)
        )

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, top = 8.dp, bottom = 4.dp)
        ) {
            Chip(text = "全部", selected = cat == "all") { state.cat = "all"; state.shape = "all" }
            doc.cats.forEach { c ->
                Chip(text = c.name, selected = cat == c.key, accent = runeColor(c.rune)) {
                    state.cat = c.key; state.shape = "all"
                }
            }
            Chip(
                text = if (scOnly) "只看决之技可 ✓" else "只看决之技可",
                selected = scOnly
            ) { state.scOnly = !scOnly }
        }

        // 次级筛选（饰品形态）默认折叠成一行入口，点开才展开 26 个形态 Chip，给列表让出高度
        if (shapeCounts.isNotEmpty() || shapeFiltered) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(start = 16.dp, end = 16.dp, bottom = 4.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    text = if (shapeFiltered) "形态：${shapeLabel(shape)}" else "形态筛选",
                    color = if (shapeFiltered) Gold else InkDim,
                    fontSize = 11.5.sp,
                    modifier = Modifier.weight(1f)
                )
                Text(
                    text = if (state.more) "收起 ▴" else "展开 ${shapeCounts.size} 种 ▾",
                    color = InkDim,
                    fontSize = 11.5.sp,
                    modifier = Modifier.clickable { state.more = !state.more }
                )
            }
        }
        if (state.more && shapeCounts.isNotEmpty()) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, bottom = 4.dp)
            ) {
                Chip(text = "全部形态 ${shapeCounts.values.sum()}", selected = shape == "all") { state.shape = "all" }
                for (sh in ACCESSORY_SHAPE_ORDER) {
                    val n = shapeCounts[sh] ?: 0
                    if (n == 0) continue
                    Chip(text = "${shapeLabel(sh)} $n", selected = shape == sh) { state.shape = sh }
                }
            }
        }

        if (cur != null) {
            val extra = buildString {
                append(cur.name)
                if (cur.sub.isNotEmpty()) append("　${cur.sub}")
                if (cur.note.isNotEmpty()) append("　·　${cur.note}")
            }
            Column(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 6.dp)) {
                Text(extra, color = InkFaint, fontSize = 11.5.sp)
                // 这一分类的固定符文也用带形状的胶囊画出来（如 剑 = 斩·红）
                // 注：Kotlin 的 `!in` 右边要接集合，不能写成括号元组；这里逐个比较
                if (cur.rune.isNotEmpty() && cur.rune != "任意色" && cur.rune != "无色" && cur.rune != "素材") {
                    Spacer(Modifier.height(3.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("符文 ", color = InkFaint, fontSize = 11.sp)
                        RuneRow(runes = cur.rune, accent = runeColor(cur.rune), iconSize = 22.dp)
                    }
                }
            }
        }

        if (embedded) {
            Row(modifier = Modifier.fillMaxWidth().padding(start = 16.dp, top = 4.dp)) {
                androidx.compose.material3.Text(
                    "${shown.size} / ${doc.items.size} 件",
                    color = InkFaint,
                    fontSize = 11.5.sp
                )
            }
        }

        LazyColumn(modifier = Modifier.weight(1f).fillMaxWidth()) {
            if (shown.isEmpty()) item { EmptyState("没有符合条件的装备") }
            items(shown) { e -> EquipCard(e, enemies, onEnemy) }
            item { Spacer(Modifier.height(20.dp)) }
        }
    }
}

@Composable
private fun EquipCard(e: EquipItem, enemies: List<Enemy>, onEnemy: (Enemy) -> Unit) {
    val c = runeColor(e.rune)
    Surface(
        shape = RoundedCornerShape(10.dp),
        color = PanelBg.copy(alpha = 0.6f),
        border = BorderStroke(1.dp, Line),
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 3.dp)
    ) {
        Column(modifier = Modifier.padding(11.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                // 实物形状图标：饰品不再只是一个名字（戒指 / 宝珠 / 鳞甲 / 牙角爪…各有轮廓）
                ShapeIcon(shape = e.shape, tint = c, size = 38.dp)
                Spacer(Modifier.width(10.dp))
                Box(modifier = Modifier.weight(1f)) {
                    Column {
                        Text(e.cn, color = InkMain, fontSize = 14.5.sp, fontWeight = FontWeight.Bold)
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text(
                                shapeLabel(e.shape),
                                color = c.copy(alpha = 0.9f),
                                fontSize = 11.sp
                            )
                            if (e.jp.isNotEmpty()) {
                                Text("  ${e.jp}", color = InkFaint, fontSize = 11.sp)
                            }
                        }
                        if (e.soulCrush.isNotEmpty()) {
                            Row(
                                modifier = Modifier.padding(top = 3.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Pill(
                                    "决之技 ${e.soulCrush}",
                                    if (e.soulCrush == "可") Color(0xFFA9E08A) else Color(0xFFE07A6B)
                                )
                                if (e.attacks.isNotEmpty()) {
                                    Spacer(Modifier.width(5.dp))
                                    Pill("攻击 ${e.attacks} 回", InkDim)
                                }
                            }
                        }
                    }
                }
                if (e.rune.isNotEmpty()) {
                    // 符文：颜色 / 种类各带一个形状图标（斩＝弯刀弧、穿＝箭穿、治＝十字…）
                    RuneRow(runes = e.rune, accent = c, iconSize = 28.dp)
                }
            }
            if (e.stats.isNotEmpty()) {
                Text(
                    e.stats,
                    color = InkSub,
                    fontSize = 11.5.sp,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
            if (e.eff.isNotEmpty() && e.eff != "—") {
                Text(
                    e.eff,
                    color = Gold.copy(alpha = 0.9f),
                    fontSize = 11.5.sp,
                    lineHeight = 17.sp,
                    modifier = Modifier.padding(top = 3.dp)
                )
            }
            if (e.get.isNotEmpty()) {
                // 入手途径里的怪物名可点，直接跳到敌人详情
                LinkedGetText(
                    text = e.get, enemies = enemies, color = InkDim,
                    fontSize = 11.5.sp, lineHeight = 16.sp, onEnemy = onEnemy,
                    modifier = Modifier.padding(top = 3.dp)
                )
            }
        }
    }
}
