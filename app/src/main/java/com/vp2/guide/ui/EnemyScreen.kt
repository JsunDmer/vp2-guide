package com.vp2.guide.ui

import androidx.compose.foundation.background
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
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.EnemyDoc

/** 弱点属性配色 */
private fun elementColor(e: String): Color = when (e) {
    "炎" -> Color(0xFFFF8F6B)
    "氷" -> Color(0xFF8FD0FF)
    "雷" -> Color(0xFFFFD479)
    "土" -> Color(0xFFA9E08A)
    "聖" -> Color(0xFFE8EEF8)
    "闇" -> Color(0xFFC7A6FF)
    else -> InkFaint
}

@Composable
fun EnemyScreen(doc: EnemyDoc) {
    var query by remember { mutableStateOf("") }
    var elem by remember { mutableStateOf("") }        // "" = 全部
    var laOnly by remember { mutableStateOf(false) }

    val shown = doc.enemies.filter { e ->
        (elem.isBlank() || e.weak.contains(elem)) &&
            (!laOnly || e.la.isNotBlank()) && (
            query.isBlank() ||
                e.name.contains(query) ||
                e.la.contains(query) ||
                e.drop.contains(query) ||
                e.dungeons.any { it.contains(query) }
            )
    }

    LazyColumn(modifier = Modifier.fillMaxSize()) {
        item { ScreenHeader("敌人图鉴", "ENEMY · ${doc.enemies.size}") }

        item {
            Row(
                modifier = Modifier
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, end = 16.dp, bottom = 4.dp)
            ) {
                Chip(text = "全部弱点", selected = elem.isBlank()) { elem = "" }
                for (el in doc.elements) {
                    Chip(text = el, selected = elem == el, accent = elementColor(el)) { elem = el }
                }
                Chip(text = "只看有 LA 掉落", selected = laOnly) { laOnly = !laOnly }
            }
        }

        item {
            OutlinedTextField(
                value = query,
                onValueChange = { query = it },
                singleLine = true,
                placeholder = { Text("搜敌人 / LA 掉落 / 普通掉落 / 迷宫（如 屠龙剑）", fontSize = 12.5.sp) },
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp, vertical = 6.dp)
            )
        }

        item {
            Text(
                text = "${shown.size} 只 · 黄色名字＝该敌人有 LA（部位破坏/最后一击）掉落",
                color = InkFaint,
                fontSize = 11.sp,
                modifier = Modifier.padding(start = 16.dp, bottom = 6.dp)
            )
        }

        items(shown, key = { it.name }) { e -> EnemyCard(e) }
        item { Spacer(modifier = Modifier.height(24.dp)) }
    }
}

@Composable
private fun EnemyCard(e: Enemy) {
    Column(modifier = Modifier.padding(horizontal = 14.dp, vertical = 3.dp)) {
        Panel(accent = if (e.la.isNotBlank()) Gold.copy(alpha = 0.45f) else Line) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = e.name,
                    color = if (e.la.isNotBlank()) Gold else InkMain,
                    fontSize = 14.sp,
                    fontWeight = FontWeight.Bold
                )
                Spacer(modifier = Modifier.weight(1f))
                Text("HP ", color = InkFaint, fontSize = 10.sp)
                Text(e.hp, color = InkDim, fontSize = 11.5.sp)
            }

            Row(modifier = Modifier.padding(top = 3.dp), verticalAlignment = Alignment.CenterVertically) {
                Text("弱点 ", color = InkFaint, fontSize = 10.sp)
                Text(
                    text = if (e.weak == "-") "无" else e.weak,
                    color = if (e.weak == "-") InkFaint else elementColor(e.weak.take(1).toString()),
                    fontSize = 11.5.sp
                )
                if (e.exp.isNotBlank()) {
                    Spacer(modifier = Modifier.width(10.dp))
                    Text("EXP ${e.exp}", color = InkFaint, fontSize = 10.sp)
                }
                if (e.oth.isNotBlank()) {
                    Spacer(modifier = Modifier.width(8.dp))
                    Text("OTH ${e.oth}", color = InkFaint, fontSize = 10.sp)
                }
            }

            if (e.la.isNotBlank()) {
                Text(
                    text = "LA " + e.la,
                    color = Gold.copy(alpha = 0.92f),
                    fontSize = 11.5.sp,
                    lineHeight = 16.sp,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
            if (e.drop.isNotBlank()) {
                Text(
                    text = "掉落 " + e.drop,
                    color = InkFaint,
                    fontSize = 10.5.sp,
                    lineHeight = 15.sp,
                    modifier = Modifier.padding(top = 2.dp)
                )
            }
            if (e.dungeons.isNotEmpty()) {
                Text(
                    text = "出没 " + e.dungeons.joinToString("／"),
                    color = InkDim,
                    fontSize = 10.sp,
                    lineHeight = 14.sp,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
        }
    }
}
