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
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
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
import androidx.compose.ui.window.Dialog
import com.vp2.guide.data.EquipDoc
import com.vp2.guide.data.EquipItem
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
    onItem: (EquipItem) -> Unit = {}
) {
    val type = state.type
    val shown = doc.skills.filter { type == "all" || it.type == type }
    val typeName = doc.types.associate { it.key to it.name }
    // 点击技能卡上的符文图标后要查的「色 + 类目」；为 null 时不显示弹窗
    var runePick by remember { mutableStateOf<Pair<String, String>?>(null) }

    LazyColumn(modifier = Modifier.fillMaxSize()) {
        if (!embedded) item { ScreenHeader("技能", "SKILLS · ${doc.skills.size}") }

        // ── 视图切换：技能图鉴 / 技能系统（把系统说明与 CP 表从列表页挪走，和封印石页一致）──
        item {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(start = 16.dp, end = 16.dp, top = 4.dp, bottom = 4.dp)
            ) {
                Chip(text = "技能 ${doc.skills.size}", selected = state.view == 0) { state.view = 0 }
                Chip(text = "技能系统", selected = state.view == 1) { state.view = 1 }
            }
        }

        if (state.view == 1) {
            // ── 系统说明 ──────────────────────────────
            item {
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    SectionTitle("技能系统", "HOW IT WORKS")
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
                    fontSize = 11.sp,
                    lineHeight = 15.sp,
                    modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 6.dp)
                )
            }

            items(shown) { s ->
                SkillCard(
                    s, typeName[s.type] ?: s.type,
                    onRune = if (equip != null) { tok -> runePick = s.color to tok } else null
                )
            }
        }

        item { Spacer(Modifier.height(24.dp)) }
    }

    val pick = runePick
    if (pick != null && equip != null) {
        RuneMatchDialog(
            color = pick.first,
            token = pick.second,
            equip = equip,
            onDismiss = { runePick = null },
            onItem = {
                runePick = null
                onItem(it)
            }
        )
    }
}

/**
 * 技能符文对应的装备查询：饰品按「色·类目」精确匹配；
 * 防具类的头/体/腕/脚不是饰品符文，改查同色的头盔/铠甲/护腕/靴子。
 */
private fun runeTokens(rune: String): List<String> =
    rune.split("·", "　", " ").map { runeDisplayName(it) }.filter { it.isNotEmpty() }

private fun armorCatForKey(token: String): String? = when (runeDisplayName(token)) {
    "头" -> "head"
    "体" -> "body"
    "腕" -> "arm"
    "脚", "足" -> "leg"
    else -> null
}

@Composable
private fun RuneMatchDialog(
    color: String,
    token: String,
    equip: EquipDoc,
    onDismiss: () -> Unit,
    onItem: (EquipItem) -> Unit
) {
    val c = runeDisplayName(color)
    val t = runeDisplayName(token)
    val accessories = equip.items.filter {
        it.cat == "acc" && runeTokens(it.rune).let { ts -> ts.size == 2 && ts[0] == c && ts[1] == t }
    }
    val armorCat = armorCatForKey(t)
    val armor = if (armorCat != null) {
        equip.items.filter { it.cat == armorCat && runeDisplayName(it.rune) == c }
    } else emptyList()
    val accent = runeTokenColor(c)
    val title = if (accessories.isNotEmpty() || armorCat == null) {
        "「$c·$t」饰品 ${accessories.size} 件"
    } else {
        "「$c·$t」${shapeLabel(armorCat)} ${armor.size} 件"
    }

    Dialog(onDismissRequest = onDismiss) {
        Surface(
            shape = RoundedCornerShape(14.dp),
            color = PanelBg,
            border = BorderStroke(1.dp, accent.copy(alpha = 0.45f)),
            modifier = Modifier.fillMaxWidth().heightIn(max = 560.dp)
        ) {
            Column(modifier = Modifier.padding(14.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    RuneChip(token = t, accent = accent, contextColor = c)
                    Spacer(Modifier.width(8.dp))
                    Text(title, color = Gold, fontSize = 15.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.weight(1f))
                    Text("关闭", color = InkDim, fontSize = 12.sp,
                        modifier = Modifier.clickable { onDismiss() })
                }
                Text(
                    if (armorCat != null && accessories.isEmpty()) {
                        "饰品没有这个类目的符文；「$t」由同色${shapeLabel(armorCat)}提供，可从下列装备中凑出"
                    } else {
                        "按符文的颜色与类目匹配，点击列表外可关闭"
                    },
                    color = InkFaint, fontSize = 11.5.sp, modifier = Modifier.padding(top = 3.dp, bottom = 6.dp)
                )
                val list = accessories + armor
                if (list.isEmpty()) {
                    Text("没有找到对应装备", color = InkDim, fontSize = 12.5.sp,
                        modifier = Modifier.padding(vertical = 16.dp))
                } else {
                    LazyColumn(modifier = Modifier.fillMaxWidth().heightIn(max = 420.dp)) {
                        items(list) { e -> RuneMatchRow(e, accent, onItem) }
                    }
                }
            }
        }
    }
}

@Composable
private fun RuneMatchRow(e: EquipItem, accent: Color, onItem: (EquipItem) -> Unit) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clickable { onItem(e) }
            .padding(vertical = 5.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        ShapeIcon(shape = e.shape, tint = accent, size = 30.dp)
        Spacer(Modifier.width(8.dp))
        Column(modifier = Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(e.cn, color = InkMain, fontSize = 13.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.width(5.dp))
                Text("${shapeLabel(e.shape)}　${e.rune}", color = InkFaint, fontSize = 11.sp)
            }
            if (e.eff.isNotEmpty() && e.eff != "—") {
                Text(e.eff, color = Gold.copy(alpha = 0.9f), fontSize = 11.sp, lineHeight = 16.sp)
            }
            if (e.get.isNotEmpty()) {
                Text(e.get, color = InkDim, fontSize = 11.sp, lineHeight = 15.sp)
            }
        }
        Text("详情 ›", color = InkFaint, fontSize = 11.5.sp)
    }
}

@Composable
private fun SkillCard(s: Skill, typeName: String, onRune: ((String) -> Unit)? = null) {
    val c = typeColor(s.type)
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
                            Text(s.jp, color = InkFaint, fontSize = 11.sp)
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
                    color = InkFaint, fontSize = 11.5.sp
                )
            }

            Text(
                s.eff,
                color = InkSub,
                fontSize = 12.sp,
                lineHeight = 18.sp,
                modifier = Modifier.padding(top = 5.dp)
            )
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
