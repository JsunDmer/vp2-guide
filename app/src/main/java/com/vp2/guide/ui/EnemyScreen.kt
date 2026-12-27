package com.vp2.guide.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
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
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.EnemyDoc
import com.vp2.guide.data.ItemEntry

/** 弱点属性配色 */
private fun elementColor(e: String): Color = when (e) {
    "火" -> Color(0xFFFF8F6B)
    "冰" -> Color(0xFF8FD0FF)
    "雷" -> Color(0xFFFFD479)
    "土" -> Color(0xFFA9E08A)
    "圣" -> Color(0xFFE8EEF8)
    "暗" -> Color(0xFFC7A6FF)
    else -> InkFaint
}

@Composable
fun EnemyScreen(
    doc: EnemyDoc,
    items: Map<String, ItemEntry> = emptyMap(),
    onItem: (ItemEntry) -> Unit = {},
    state: EnemyState = remember { EnemyState() }
) {
    val query = state.query
    val elem = state.elem                            // "" = 全部
    val laOnly = state.laOnly

    val shown = doc.enemies.filter { e ->
        (elem.isBlank() || e.weak.contains(elem)) &&
            (!laOnly || e.la.isNotBlank()) && (
            query.isBlank() ||
                e.name.contains(query) ||
                e.nameCn.contains(query) ||
                e.la.contains(query) ||
                e.laCn.contains(query) ||
                e.drop.contains(query) ||
                e.dropCn.contains(query) ||
                e.dungeons.any { it.contains(query) }
            )
    }

    // 顶部吸顶：标题、搜索、弱点筛选固定在列表上方
    Column(modifier = Modifier.fillMaxSize()) {
        ScreenHeader("敌人图鉴", "ENEMY · ${doc.enemies.size}")

        OutlinedTextField(
            value = query,
            onValueChange = { state.query = it },
            singleLine = true,
            placeholder = { Text("搜敌人 / LA / 掉落 / 迷宫（中日文都可，如 巴哈姆特、屠龙剑）", fontSize = 12.5.sp) },
            trailingIcon = {
                if (query.isNotEmpty()) {
                    Text(
                        "清除", color = Gold, fontSize = 12.sp,
                        modifier = Modifier.padding(end = 8.dp).clickable { state.query = "" }
                    )
                }
            },
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 16.dp)
        )

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, end = 16.dp, top = 6.dp, bottom = 4.dp)
        ) {
            Chip(text = "全部弱点", selected = elem.isBlank()) { state.elem = "" }
            for (el in doc.elements) {
                Chip(text = el, selected = elem == el, accent = elementColor(el)) { state.elem = el }
            }
            Chip(text = "只看有 LA 掉落", selected = laOnly) { state.laOnly = !laOnly }
        }

        Text(
            text = "${shown.size} 只 · 黄色名字＝有 LA 掉落 · 中文名为直译参考，日文原名并列",
            color = InkFaint,
            fontSize = 11.sp,
            modifier = Modifier.padding(start = 16.dp, bottom = 2.dp)
        )
        Text(
            text = "掉落配色：赤 / 青 / 绿 / 无色 / 素材＝物品符文色（可凑技能），金色＝消耗品 / 素材，⚔ 粗体＝武器",
            color = InkFaint,
            fontSize = 11.sp,
            lineHeight = 16.sp,
            modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 4.dp)
        )

        LazyColumn(modifier = Modifier.weight(1f).fillMaxWidth()) {
            if (shown.isEmpty()) item { EmptyState("没有符合条件的敌人") }
            items(shown, key = { it.name }) { e -> EnemyCard(e, items, onItem) }

            item {
                Text(
                    text = "※ 稀有标记敌人（【○○型シンボルレア】）只在指定标记处战斗时低概率出现；" +
                        "出现率在切换地图那一刻就定了，跑了十几次都没出就换张图再回来。",
                    color = InkFaint.copy(alpha = 0.85f),
                    fontSize = 11.sp,
                    lineHeight = 15.sp,
                    modifier = Modifier.padding(start = 16.dp, end = 16.dp, top = 8.dp)
                )
            }
            item { Spacer(modifier = Modifier.height(24.dp)) }
        }
    }
}

@Composable
private fun EnemyCard(e: Enemy, items: Map<String, ItemEntry>, onItem: (ItemEntry) -> Unit) {
    Column(modifier = Modifier.padding(horizontal = 14.dp, vertical = 3.dp)) {
        Panel(accent = if (e.la.isNotBlank()) Gold.copy(alpha = 0.45f) else Line) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = e.nameCn.ifBlank { e.name },
                        color = if (e.la.isNotBlank()) Gold else InkMain,
                        fontSize = 14.sp,
                        fontWeight = FontWeight.Bold
                    )
                    if (e.nameCn.isNotBlank()) {
                        Text(
                            text = e.name,
                            color = InkFaint.copy(alpha = 0.85f),
                            fontSize = 11.sp,
                            lineHeight = 16.sp
                        )
                    }
                }
                Text("HP ", color = InkFaint, fontSize = 11.sp)
                Text(e.hp, color = InkDim, fontSize = 11.5.sp)
            }

            Row(modifier = Modifier.padding(top = 3.dp), verticalAlignment = Alignment.CenterVertically) {
                Text("弱点 ", color = InkFaint, fontSize = 11.sp)
                Text(
                    text = if (e.weak == "-") "无" else e.weak,
                    color = if (e.weak == "-") InkFaint else elementColor(e.weak.take(1).toString()),
                    fontSize = 11.5.sp
                )
                if (e.exp.isNotBlank()) {
                    Spacer(modifier = Modifier.width(10.dp))
                    Text("EXP ${e.exp}", color = InkFaint, fontSize = 11.sp)
                }
                if (e.oth.isNotBlank()) {
                    Spacer(modifier = Modifier.width(8.dp))
                    Text("OTH ${othNum(e.oth)}", color = InkFaint, fontSize = 11.sp)
                }
            }

            if (e.la.isNotBlank()) {
                Row(modifier = Modifier.padding(top = 4.dp)) {
                    Text("LA ", color = Gold.copy(alpha = 0.92f), fontSize = 11.5.sp, lineHeight = 16.sp)
                    LinkedItemText(
                        text = e.laCn.ifBlank { e.la },
                        items = items, color = Gold.copy(alpha = 0.92f),
                        fontSize = 11.5.sp, lineHeight = 16.sp, onItem = onItem
                    )
                }
                if (e.laCn.isNotBlank()) {
                    Text(
                        text = "　　" + e.la,
                        color = InkFaint.copy(alpha = 0.8f),
                        fontSize = 11.sp,
                        lineHeight = 15.sp
                    )
                }
            }
            if (e.drop.isNotBlank()) {
                Row(modifier = Modifier.padding(top = 2.dp)) {
                    Text("掉落 ", color = InkFaint, fontSize = 11.5.sp, lineHeight = 15.sp)
                    LinkedItemText(
                        text = e.dropCn.ifBlank { e.drop },
                        items = items, color = InkFaint,
                        fontSize = 11.5.sp, lineHeight = 15.sp, onItem = onItem
                    )
                }
                if (e.dropCn.isNotBlank()) {
                    Text(
                        text = "　　 " + e.drop,
                        color = InkFaint.copy(alpha = 0.7f),
                        fontSize = 11.sp,
                        lineHeight = 15.sp
                    )
                }
            }
            if (e.dungeons.isNotEmpty()) {
                Text(
                    text = "出没 " + e.dungeons.joinToString("／"),
                    color = InkDim,
                    fontSize = 11.sp,
                    lineHeight = 16.sp,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
        }
    }
}
