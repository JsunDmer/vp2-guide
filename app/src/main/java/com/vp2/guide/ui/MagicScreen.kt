package com.vp2.guide.ui

import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Einherjar

/** 魔法栏的一条：同一条魔法被哪些角色习得（角色 + 习得 Lv） */
private data class MagicRow(
    val cn: String,
    val jp: String,
    val en: String,
    val ap: String,
    val elem: String,
    val eff: String,
    val learners: MutableList<Pair<String, String>>
)

/** 「角色 → 英灵 → 魔法」：菜单魔法（19 条汇总）与大魔法（4 条，按持有人分组） */
@Composable
fun MagicLibrary(
    einherjar: List<Einherjar>,
    state: MagicState
) {
    val menu = LinkedHashMap<String, MagicRow>()
    fun addMenu(cn: String, jp: String, en: String, ap: String, elem: String, eff: String, who: String, lv: String) {
        val row = menu.getOrPut(cn) {
            MagicRow(cn, jp, en, ap, elem, eff, ArrayList())
        }
        row.learners.add(who to lv)
    }
    for (e in einherjar) {
        for (s in e.spells) {
            addMenu(s.cn, s.jp, s.en, s.ap, s.elem, s.desc, e.cn, s.lv)
        }
    }

    val gm = LinkedHashMap<String, MutableList<String>>()
    for (e in einherjar) {
        if (e.gm.isNotBlank() && e.gm != "—") {
            gm.getOrPut(e.gm) { ArrayList() }.add(e.cn)
        }
    }

    val query = state.query
    val mode = state.mode
    val shownMenu = menu.values.filter { r ->
        query.isBlank() || r.cn.contains(query) || r.jp.contains(query) || r.en.contains(query, true) ||
            r.eff.contains(query) || r.learners.any { it.first.contains(query) }
    }
    val shownGm = gm.entries.filter { (name, holders) ->
        query.isBlank() || name.contains(query, true) || holders.any { it.contains(query) }
    }

    LazyColumn(modifier = Modifier.fillMaxWidth()) {
        item {
            SearchField(query, { state.query = it }, "搜魔法名 / 效果 / 英灵")
        }
        item {
            Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 4.dp)) {
                Chip(text = "菜单魔法 ${menu.size}", selected = mode == 0) { state.mode = 0 }
                Chip(text = "大魔法 ${gm.size}", selected = mode == 1) { state.mode = 1 }
            }
        }
        if (mode == 0) {
            if (shownMenu.isEmpty()) item { EmptyState("没有符合条件的魔法") }
            items(shownMenu, key = { it.cn }) { r -> MenuMagicCard(r) }
        } else {
            if (shownGm.isEmpty()) item { EmptyState("没有符合条件的大魔法") }
            items(shownGm, key = { it.key }) { (name, holders) ->
                Column(modifier = Modifier.padding(horizontal = 16.dp, vertical = 3.dp)) {
                    Panel(accent = Line) {
                        Text(name, color = InkMain, fontSize = 16.sp, fontWeight = FontWeight.Bold)
                        Text(
                            "持有：" + holders.joinToString("、"),
                            color = InkDim, fontSize = 12.sp, lineHeight = 18.sp,
                            modifier = Modifier.padding(top = 4.dp)
                        )
                    }
                }
            }
        }
        item {
            Text(
                text = if (mode == 0)
                    "菜单魔法只有魔术师英灵会（主角团魔法在主角团详情里）；Lv 为习得等级。"
                else
                    "大魔法是魔术师英灵的决之技（Soul Crush），同种大魔法多人共用。",
                color = InkFaint, fontSize = 12.sp, lineHeight = 18.sp,
                modifier = Modifier.padding(start = 16.dp, end = 16.dp, top = 4.dp)
            )
        }
        item { Spacer(Modifier.height(24.dp)) }
    }
}

@Composable
private fun MenuMagicCard(r: MagicRow) {
    Column(modifier = Modifier.padding(horizontal = 16.dp, vertical = 3.dp)) {
        Panel(accent = Line) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(modifier = Modifier.weight(1f)) {
                    Text(r.cn, color = InkMain, fontSize = 16.sp, fontWeight = FontWeight.Bold)
                }
                if (r.elem.isNotBlank()) {
                    Pill(r.elem, elementTone(r.elem))
                    Spacer(Modifier.width(5.dp))
                }
                Pill("AP ${r.ap}", Gold)
            }
            Text(r.eff, color = InkSub, fontSize = 14.sp, lineHeight = 21.sp,
                modifier = Modifier.padding(top = 4.dp))
            // 习得者：角色 + Lv（最多列 8 个，其余省略）
            val sorted = r.learners.sortedBy { it.second.toIntOrNull() ?: 999 }
            val text = sorted.take(8).joinToString("、") { "${it.first} Lv${it.second}" } +
                if (sorted.size > 8) " 等 ${sorted.size} 人" else ""
            Text(
                "习得：$text",
                color = InkDim, fontSize = 12.sp, lineHeight = 18.sp,
                modifier = Modifier.padding(top = 5.dp)
            )
        }
    }
}

/** 元素配色（与招式/弱点同一套） */
private fun elementTone(e: String): Color = when {
    e.contains("炎") -> Color(0xFFFF8F6B)
    e.contains("氷") -> Color(0xFF8FD0FF)
    e.contains("雷") -> Color(0xFFFFD479)
    e.contains("土") -> Color(0xFFA9E08A)
    e.contains("聖") -> Color(0xFFE8EEF8)
    e.contains("闇") -> Color(0xFFC7A6FF)
    else -> InkSub
}
