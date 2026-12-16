package com.vp2.guide.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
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
import com.vp2.guide.data.Dungeon
import com.vp2.guide.data.DungeonDoc
import com.vp2.guide.data.DungeonEnemy

/** 章节配色：越往后越冷，炽天使之门用红 */
private fun chapterColor(ch: Int): Color = when (ch) {
    1 -> Color(0xFFA9E08A)
    2 -> Color(0xFF8FD0FF)
    3 -> Color(0xFFC7A6FF)
    4 -> Color(0xFFFFD479)
    5 -> Color(0xFFFF9FB0)
    6 -> Color(0xFF6FE3D2)
    else -> Color(0xFFFF8F6B)
}

private fun kindLabel(kind: String): String = when (kind) {
    "town" -> "城镇"
    "sg" -> "隐藏迷宫"
    else -> "迷宫"
}

@Composable
fun DungeonScreen(doc: DungeonDoc) {
    var chFilter by remember { mutableStateOf(-1) }        // -1 = 全部
    var query by remember { mutableStateOf("") }
    var openKey by remember { mutableStateOf("") }         // 展开中的迷宫 cn

    val shown = doc.dungeons.filter { d ->
        (chFilter == -1 || d.ch == chFilter) && (
            query.isBlank() ||
                d.cn.contains(query) || d.jp.contains(query) ||
                d.boss.contains(query) ||
                d.chests.any { it.contains(query) } ||
                // 宝箱的中文也要能搜到（如「护身符」「贤者的经验」）
                d.chestsCn.any { it.contains(query) } ||
                d.enemies.any {
                    it.name.contains(query) || it.nameCn.contains(query) ||
                        it.drop.contains(query) || it.dropCn.contains(query) ||
                        it.la.contains(query) || it.laCn.contains(query)
                } ||
                d.stones.any { it.cn.contains(query) } ||
                d.einherjar.any { it.cn.contains(query) } ||
                d.tips.any { it.contains(query) }
            )
    }

    LazyColumn(modifier = Modifier.fillMaxSize()) {
        item {
            ScreenHeader("迷宫清单", "DUNGEON · ${doc.dungeons.size}")
        }

        // 章节筛选
        item {
            Row(
                modifier = Modifier
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, end = 16.dp, bottom = 4.dp)
            ) {
                Chip(text = "全部", selected = chFilter == -1) { chFilter = -1 }
                for (i in 1..6) {
                    val n = doc.dungeons.count { it.ch == i }
                    if (n == 0) continue
                    Chip(text = "第${i}章 ($n)", selected = chFilter == i) { chFilter = i }
                }
                val sg = doc.dungeons.count { it.ch == 0 }
                if (sg > 0) Chip(text = "炽天使之门 ($sg)", selected = chFilter == 0) { chFilter = 0 }
            }
        }

        // 搜索
        item {
            OutlinedTextField(
                value = query,
                onValueChange = { query = it },
                singleLine = true,
                placeholder = { Text("搜地点 / Boss / 宝箱 / 敌人 / 英灵", fontSize = 12.5.sp) },
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp, vertical = 6.dp)
            )
        }

        item {
            Text(
                text = "共 ${shown.size} 处地点 · 点卡片展开全部细节",
                color = InkFaint,
                fontSize = 11.sp,
                modifier = Modifier.padding(start = 16.dp, top = 2.dp, bottom = 6.dp)
            )
        }

        items(shown, key = { it.cn }) { d ->
            DungeonCard(d, expanded = openKey == d.cn) {
                openKey = if (openKey == d.cn) "" else d.cn
            }
        }

        item { Spacer(modifier = Modifier.height(24.dp)) }
    }
}

@Composable
private fun DungeonCard(d: Dungeon, expanded: Boolean, onToggle: () -> Unit) {
    val accent = chapterColor(d.ch)
    Column(modifier = Modifier.padding(horizontal = 14.dp, vertical = 4.dp)) {
        Panel(accent = if (expanded) accent.copy(alpha = 0.6f) else Line) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .clickable { onToggle() }
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Pill(text = if (d.ch == 0) "SG" else "CH${d.ch}", color = accent)
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(d.cn, color = InkMain, fontSize = 15.5.sp, fontWeight = FontWeight.Bold)
                    Spacer(modifier = Modifier.width(6.dp))
                    Pill(
                        text = if (d.verified) "已核" else "待核",
                        color = if (d.verified) Color(0xFFA9E08A) else InkFaint
                    )
                    Spacer(modifier = Modifier.weight(1f))
                    Text(
                        text = if (expanded) "收起 −" else "展开 +",
                        color = InkFaint,
                        fontSize = 10.5.sp
                    )
                }
                Row(
                    modifier = Modifier.padding(top = 2.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text(d.jp, color = InkFaint, fontSize = 10.5.sp)
                    if (d.kind != "dg") {
                        Spacer(modifier = Modifier.width(6.dp))
                        Text(
                            text = "· " + kindLabel(d.kind),
                            color = InkDim,
                            fontSize = 10.5.sp
                        )
                    }
                    if (d.shop) {
                        Spacer(modifier = Modifier.width(6.dp))
                        Text("· 有商店", color = Gold.copy(alpha = 0.85f), fontSize = 10.5.sp)
                    }
                }

                // 折叠时只给一行摘要，展开时给全部细节
                if (!expanded) {
                    val bits = ArrayList<String>(4)
                    if (d.boss.isNotBlank() && d.boss != "-") bits.add("Boss " + d.boss.substringBefore("（"))
                    if (d.chests.isNotEmpty()) bits.add("宝箱 ${d.chests.size}")
                    if (d.enemies.isNotEmpty()) bits.add("敌人 ${d.enemies.size}")
                    if (d.stones.isNotEmpty()) bits.add("封印石 ${d.stones.size}")
                    if (d.einherjar.isNotEmpty()) bits.add("战魂 ${d.einherjar.size}")
                    if (bits.isNotEmpty()) {
                        Text(
                            text = bits.joinToString("　"),
                            color = InkDim,
                            fontSize = 10.5.sp,
                            modifier = Modifier.padding(top = 5.dp)
                        )
                    }
                } else {
                    // ── 展开详情 ──
                    if (d.boss.isNotBlank() && d.boss != "-") {
                        InfoRow("Boss", d.boss, labelWidth = 52)
                    }

                    if (d.tips.isNotEmpty()) {
                        SectionTitle("攻略要点", "NOTES")
                        for (t in d.tips) BulletLine(t, accent)
                    }

                    if (d.chests.isNotEmpty()) {
                        SectionTitle("关键宝箱 / 道具", "ITEMS")
                        // 有中文版就显示中文（与日文原文逐条对应），没有对应下标时退回日文
                        for (i in d.chests.indices) {
                            BulletLine(d.chestsCn.getOrNull(i)?.takeIf { it.isNotBlank() } ?: d.chests[i], accent)
                        }
                    }

                    if (d.enemies.isNotEmpty()) {
                        SectionTitle("主要敌人", "ENEMY")
                        EnemyHeader()
                        for (e in d.enemies) EnemyRow(e, accent)
                    }

                    if (d.stones.isNotEmpty()) {
                        SectionTitle("本迷宫封印石", "SEALSTONE")
                        for (s in d.stones) {
                            Row(
                                modifier = Modifier.fillMaxWidth().padding(vertical = 2.5.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Text(
                                    text = s.cn,
                                    color = InkSub,
                                    fontSize = 12.5.sp,
                                    modifier = Modifier.width(112.dp)
                                )
                                Text(s.jp, color = InkFaint, fontSize = 10.5.sp, modifier = Modifier.weight(1f))
                                Text("${s.cost}", color = Gold.copy(alpha = 0.8f), fontSize = 10.5.sp)
                            }
                        }
                    }

                    if (d.einherjar.isNotEmpty()) {
                        SectionTitle("可招战魂", "EINHERJAR · 需物质化遗物")
                        for (e in d.einherjar) {
                            Row(
                                modifier = Modifier.fillMaxWidth().padding(vertical = 2.5.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Text(
                                    text = e.cn,
                                    color = classColor(e.cls),
                                    fontSize = 12.5.sp,
                                    fontWeight = FontWeight.Medium,
                                    modifier = Modifier.width(96.dp)
                                )
                                Text(
                                    text = e.cls,
                                    color = InkFaint,
                                    fontSize = 10.sp,
                                    modifier = Modifier.width(62.dp)
                                )
                                Text(
                                    text = e.relic,
                                    color = InkDim,
                                    fontSize = 10.5.sp,
                                    modifier = Modifier.weight(1f)
                                )
                            }
                        }
                    }

                    if (!d.verified) {
                        NoteBox(
                            "「待核」= 地点、有无商店、Boss 名、封印石、可招战魂五项已核对；" +
                                "本处暂时不列敌人 HP 与宝箱清单（尚未抓到该迷宫的敌人表，宁缺勿造）。" +
                                "攻略要点为机制级整理，具体数值请以游戏内为准。"
                        )
                    }
                    if (d.cn == "炽天使之门") {
                        NoteBox("中文名为直译参考。各层 Boss 与特殊饰品的触发条件仅作提示，完整清单待补。")
                    }
                }
            }
        }
    }
}

@Composable
private fun BulletLine(text: String, accent: Color) {
    Row(modifier = Modifier.fillMaxWidth().padding(vertical = 2.dp)) {
        Text("·", color = accent.copy(alpha = 0.8f), fontSize = 12.5.sp, modifier = Modifier.width(10.dp))
        Text(text, color = InkSub, fontSize = 12.5.sp, lineHeight = 18.sp)
    }
}

@Composable
private fun EnemyHeader() {
    Row(modifier = Modifier.fillMaxWidth().padding(bottom = 3.dp)) {
        Text("名称", color = InkFaint, fontSize = 9.5.sp, modifier = Modifier.weight(1f))
        Text("HP", color = InkFaint, fontSize = 9.5.sp, modifier = Modifier.width(54.dp))
        Text("弱点", color = InkFaint, fontSize = 9.5.sp, modifier = Modifier.width(58.dp))
    }
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .background(Line.copy(alpha = 0.5f))
            .padding(top = 0.6.dp)
    ) {}
}

@Composable
private fun EnemyRow(e: DungeonEnemy, accent: Color) {
    Column(modifier = Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = e.nameCn.ifBlank { e.name },
                    color = if (e.la.isNotBlank()) Gold else InkSub,
                    fontSize = 12.sp
                )
                if (e.nameCn.isNotBlank()) {
                    Text(
                        text = e.name,
                        color = InkFaint.copy(alpha = 0.85f),
                        fontSize = 8.5.sp,
                        lineHeight = 11.sp
                    )
                }
            }
            Text(e.hp, color = InkDim, fontSize = 11.sp, modifier = Modifier.width(54.dp))
            Text(
                text = e.weak,
                color = if (e.weak == "-") InkFaint else accent,
                fontSize = 11.sp,
                modifier = Modifier.width(58.dp)
            )
        }
        if (e.la.isNotBlank()) {
            Text(
                text = "LA " + e.laCn.ifBlank { e.la },
                color = Gold.copy(alpha = 0.9f),
                fontSize = 10.5.sp,
                lineHeight = 15.sp,
                modifier = Modifier.padding(top = 1.dp)
            )
            if (e.laCn.isNotBlank()) {
                Text(
                    text = "　　" + e.la,
                    color = InkFaint.copy(alpha = 0.8f),
                    fontSize = 8.5.sp,
                    lineHeight = 12.sp
                )
            }
        }
        if (e.drop.isNotBlank()) {
            Text(
                text = "掉落 " + e.dropCn.ifBlank { e.drop },
                color = InkFaint,
                fontSize = 10.5.sp,
                lineHeight = 15.sp
            )
            if (e.dropCn.isNotBlank()) {
                Text(
                    text = "　　 " + e.drop,
                    color = InkFaint.copy(alpha = 0.7f),
                    fontSize = 8.5.sp,
                    lineHeight = 12.sp
                )
            }
        }
        if (e.exp.isNotBlank() || e.oth.isNotBlank()) {
            Text(
                text = "EXP " + e.exp + "　OTH " + othNum(e.oth),
                color = InkFaint.copy(alpha = 0.75f),
                fontSize = 9.5.sp
            )
        }
    }
}
