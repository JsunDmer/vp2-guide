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
import com.vp2.guide.data.SealStone
import com.vp2.guide.data.StoneDoc

/** COST 越高越贵（返還要的魔晶石越多） */
private fun costColor(cost: String): Color {
    val n = cost.toIntOrNull() ?: 0
    return when {
        n >= 20000 -> Color(0xFFFF8F6B)
        n >= 4000 -> Color(0xFFFFD479)
        n >= 1000 -> Color(0xFF8FD0FF)
        else -> Color(0xFFA9E08A)
    }
}

@Composable
fun StoneScreen(doc: StoneDoc) {
    var view by remember { mutableStateOf(0) }   // 0 图鉴 / 1 机制
    var origin by remember { mutableStateOf("all") }
    var query by remember { mutableStateOf("") }

    val shown = doc.stones.filter { s ->
        (origin == "all" || s.origin == origin) && (
            query.isBlank() ||
                s.cn.contains(query) ||
                s.jp.contains(query) ||
                s.tag.contains(query) ||
                s.eff.contains(query) ||
                s.tip.contains(query)
            )
    }

    LazyColumn(modifier = Modifier.fillMaxSize()) {
        item { ScreenHeader("封印石", "SEALSTONE · ${doc.stones.size}") }

        item {
            Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 4.dp)) {
                Chip(text = "图鉴", selected = view == 0) { view = 0 }
                Chip(text = "机制", selected = view == 1) { view = 1 }
            }
        }

        if (view == 1) {
            item {
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    SectionTitle("封印石怎么用", "HOW IT WORKS")
                    doc.system.forEach { p ->
                        Panel(modifier = Modifier.padding(bottom = 8.dp)) {
                            Text(p.first, color = Gold, fontSize = 12.5.sp, fontWeight = FontWeight.Bold)
                            Text(
                                p.second,
                                color = InkSub,
                                fontSize = 12.sp,
                                lineHeight = 18.sp,
                                modifier = Modifier.padding(top = 4.dp)
                            )
                        }
                    }
                    Spacer(Modifier.height(16.dp))
                }
            }
        } else {
            item {
                OutlinedTextField(
                    value = query,
                    onValueChange = { query = it },
                    singleLine = true,
                    placeholder = { Text("搜索名称 / 效果", fontSize = 13.sp, color = InkFaint) },
                    modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp)
                )
            }

            item {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState())
                        .padding(start = 16.dp, top = 10.dp, bottom = 8.dp)
                ) {
                    Chip(text = "全部", selected = origin == "all") { origin = "all" }
                    doc.origins.forEach { o ->
                        Chip(text = o, selected = origin == o) { origin = o }
                    }
                }
            }

            item {
                Text(
                    if (origin == "all") "共 ${shown.size} 颗　·　有利石自己背，不利石放台座给敌人"
                    else "「$origin」共 ${shown.size} 颗",
                    color = InkFaint,
                    fontSize = 10.5.sp,
                    modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 6.dp)
                )
            }

            items(shown) { s -> StoneCard(s) }
            item { Spacer(Modifier.height(20.dp)) }
        }
    }
}

@Composable
private fun StoneCard(s: SealStone) {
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
                Box(modifier = Modifier.weight(1f)) {
                    Column {
                        Text(s.cn, color = InkMain, fontSize = 14.5.sp, fontWeight = FontWeight.Bold)
                        if (s.jp.isNotEmpty()) {
                            Text(s.jp, color = InkFaint, fontSize = 9.5.sp)
                        }
                    }
                }
                Pill("COST ${s.cost}", costColor(s.cost))
            }

            Row(modifier = Modifier.padding(top = 5.dp), verticalAlignment = Alignment.CenterVertically) {
                Text(s.tag, color = Gold, fontSize = 11.5.sp)
                Spacer(Modifier.width(8.dp))
                Text(s.origin, color = InkFaint, fontSize = 10.5.sp)
            }

            if (s.eff.isNotEmpty()) {
                Text(
                    s.eff,
                    color = InkSub,
                    fontSize = 12.sp,
                    lineHeight = 18.sp,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
            if (s.tip.isNotEmpty()) {
                Text(
                    s.tip,
                    color = Gold.copy(alpha = 0.85f),
                    fontSize = 11.sp,
                    lineHeight = 16.sp,
                    modifier = Modifier.padding(top = 3.dp)
                )
            }
        }
    }
}
