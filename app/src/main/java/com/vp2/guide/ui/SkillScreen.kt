package com.vp2.guide.ui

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
import com.vp2.guide.data.Skill
import com.vp2.guide.data.SkillDoc

private fun typeColor(type: String): Color = when (type) {
    "St" -> Color(0xFF8FD0FF)
    "At" -> Color(0xFFFF9F7A)
    "De" -> Color(0xFFA9E08A)
    "Cr" -> Color(0xFFFFD479)
    "Re" -> Color(0xFFD5A8FF)
    else -> InkDim
}

@Composable
fun SkillScreen(
    doc: SkillDoc,
    equip: EquipDoc? = null,
    embedded: Boolean = false,
    state: SkillState = remember { SkillState() },
    onRune: (color: String, token: String) -> Unit = { _, _ -> }
) {
    val type = state.type
    val shown = doc.skills.filter { type == "all" || it.type == type }
    val typeName = doc.types.associate { it.key to it.name }
    // 符文匹配结果进入独立详情页，不在技能列表上覆盖弹窗。

    LazyColumn(modifier = Modifier.fillMaxSize()) {
        if (!embedded) item { ScreenHeader("技能", "SKILLS · ${doc.skills.size}") }

        // ── 视图切换：技能图鉴 / 技能系统（把系统说明与 CP 表从列表页挪走，和封印石页一致）──
        item {
            SectionTabs(listOf("技能 ${doc.skills.size}", "技能系统"), state.view) { state.view = it }
        }

        if (state.view == 1) {
            // ── 系统说明 ──────────────────────────────
            item {
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    SectionTitle("技能系统", "HOW IT WORKS")
                    doc.system.forEach { p ->
                        Panel(modifier = Modifier.padding(bottom = 8.dp)) {
                            Text(p.first, color = Gold, fontSize = 13.sp, fontWeight = FontWeight.Bold)
                            Text(
                                p.second,
                                color = InkSub,
                                fontSize = 12.sp,
                                lineHeight = 18.sp,
                                modifier = Modifier.padding(top = 4.dp)
                            )
                        }
                    }
                }
            }
            // ── CP 上限表 ─────────────────────────────
            item {
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    SectionTitle("CP 上限", "CAPACITY")
                    Panel {
                        doc.cp.forEach { p -> InfoRow(p.first, p.second, 96) }
                    }
                }
            }
        } else {
            // ── 类型筛选 ──────────────────────────────
            item {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState())
                        .padding(start = 16.dp, top = 4.dp, bottom = 4.dp)
                ) {
                    Chip(text = "全部", selected = type == "all") { state.type = "all" }
                    doc.types.forEach { t ->
                        Chip(text = t.name, selected = type == t.key, accent = typeColor(t.key)) { state.type = t.key }
                    }
                }
            }

            item {
                val note = doc.types.firstOrNull { it.key == type }
                Text(
                    if (note != null) {
                        "${note.name}（${note.sub}）　·　${note.note}"
                    } else {
                        "共 ${shown.size} 个技能　·　学会后还要用 CP 装上才生效　·　点符文可查对应饰品"
                    },
                    color = InkFaint,
                    fontSize = 12.sp,
                    lineHeight = 18.sp,
                    modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 6.dp)
                )
            }

            items(shown) { s ->
                SkillCard(
                    s, typeName[s.type] ?: s.type,
                    onRune = if (equip != null) { tok -> onRune(s.color, tok) } else null
                )
            }
        }

        item { Spacer(Modifier.height(24.dp)) }
    }
}

@Composable
private fun SkillCard(s: Skill, typeName: String, onRune: ((String) -> Unit)? = null) {
    val c = typeColor(s.type)
    ListCard {
        Column {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Box(modifier = Modifier.weight(1f)) {
                    Column {
                        Text(s.cn, color = InkMain, fontSize = 16.sp, fontWeight = FontWeight.Bold)
                        if (s.jp.isNotEmpty()) {
                            Text(s.jp, color = InkFaint, fontSize = 12.sp)
                        }
                    }
                }
                Pill(typeName, c)
                Spacer(Modifier.width(5.dp))
                Pill("CP ${s.cp}", Gold)
            }

            Column(modifier = Modifier.padding(top = 5.dp)) {
                // 符文：每个 token 画成带形状的胶囊（体＝铠甲、炎＝火焰、氷＝雪花…）；可点击查对应装备
                RuneRow(runes = s.runes, accent = runeColor(s.color), onToken = onRune, iconSize = 28.dp)
                Spacer(Modifier.height(3.dp))
                Text(
                    "${runeDisplayName(s.color)}色・第 ${s.ch} 章起" +
                        if (onRune != null) "　·　点符文查对应饰品 / 防具" else "",
                    color = InkFaint, fontSize = 12.sp
                )
            }

            Text(
                s.eff,
                color = InkSub,
                fontSize = 14.sp,
                lineHeight = 21.sp,
                modifier = Modifier.padding(top = 5.dp)
            )
            if (s.tip.isNotEmpty()) {
                Text(
                    s.tip,
                    color = Gold.copy(alpha = 0.85f),
                    fontSize = 12.sp,
                    lineHeight = 18.sp,
                    modifier = Modifier.padding(top = 3.dp)
                )
            }
        }
    }
}
