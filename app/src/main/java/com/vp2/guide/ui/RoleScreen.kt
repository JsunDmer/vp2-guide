package com.vp2.guide.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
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
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.AtkMove
import com.vp2.guide.data.Einherjar
import com.vp2.guide.data.Move
import com.vp2.guide.data.PartyMember
import com.vp2.guide.ui.Panel
import com.vp2.guide.ui.Pill

/** 角色：英灵 / 主角团 / 招式 三个视图合在一个 Tab 里 */
@Composable
fun RoleScreen(
    tab: Int,
    onTab: (Int) -> Unit,
    einherjar: List<Einherjar>,
    party: List<PartyMember>,
    onSelectEin: (Einherjar) -> Unit,
    onSelectParty: (PartyMember) -> Unit,
    state: RoleState = remember { RoleState() }
) {
    val moveTotal = party.sumOf { it.moves.size + it.spells.size + it.altMoves.size }
    val atkTotal = einherjar.sumOf { it.moves.size }
    Column(modifier = Modifier.fillMaxWidth()) {
        ScreenHeader(
            "角色",
            "ROLE · 英灵 ${einherjar.size} / 主角 ${party.size} / 招式 $moveTotal+$atkTotal"
        )
        Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 2.dp)) {
            Chip(text = "英灵 ${einherjar.size}", selected = tab == 0) { onTab(0) }
            Chip(text = "主角团 ${party.size}", selected = tab == 1) { onTab(1) }
            Chip(text = "招式 ${moveTotal + atkTotal}", selected = tab == 2) { onTab(2) }
        }
        Box(modifier = Modifier.weight(1f)) {
            when (tab) {
                0 -> EinherjarListScreen(einherjar, onSelectEin, embedded = true, state = state.ein)
                1 -> PartyListScreen(party, onSelectParty, embedded = true)
                else -> MoveLibraryScreen(party, einherjar, state.move)
            }
        }
    }
}

/**
 * 招式总表：以前只能进角色详情才看得到招式，这里把所有人的招式摊平，
 * 加上英灵的大魔法 / 初始技能，可搜索、可按角色筛选。
 */
@Composable
private fun MoveLibraryScreen(party: List<PartyMember>, einherjar: List<Einherjar>, state: MoveState) {
    val query = state.query
    val mode = state.mode                          // 0 主角团 / 1 英灵通常技
    val who = state.who                            // 主角团：按角色筛
    val cls = state.cls                            // 英灵：按职业筛
    val whoE = state.whoE                          // 英灵：按角色筛

    val moveTotal = party.sumOf { it.moves.size }
    val atkTotal = einherjar.sumOf { it.moves.size }
    val matches = { text: String -> query.isBlank() || text.contains(query, ignoreCase = true) }
    val hit = { m: AtkMove ->
        matches(m.en) || matches(m.jp) || matches(m.cn) || matches(m.desc) || matches(m.note) || matches(m.elem)
    }

    LazyColumn(modifier = Modifier.fillMaxWidth()) {
        item {
            OutlinedTextField(
                value = query,
                onValueChange = { state.query = it },
                singleLine = true,
                placeholder = { Text("搜招式名 / 效果 / 角色（如 Nibelung、暴击、迪兰）", fontSize = 12.5.sp) },
                trailingIcon = {
                    if (query.isNotEmpty()) {
                        Text(
                            "清除", color = Gold, fontSize = 12.sp,
                            modifier = Modifier.padding(end = 8.dp).clickable { state.query = "" }
                        )
                    }
                },
                modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 4.dp)
            )
        }

        // ── 两套招式表：主角团（每人专属）／英灵（按职业通用）──
        item {
            Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 2.dp)) {
                Chip(text = "主角团 $moveTotal", selected = mode == 0) { state.mode = 0 }
                Chip(text = "英灵通常技 $atkTotal", selected = mode == 1) { state.mode = 1 }
            }
        }

        if (mode == 0) {
            item {
                Row(
                    modifier = Modifier
                        .horizontalScroll(rememberScrollState())
                        .padding(start = 16.dp, end = 16.dp, bottom = 2.dp)
                ) {
                    Chip(text = "全部", selected = who == "全部") { state.who = "全部" }
                    for (m in party) {
                        val short = m.cn.split("／")[0]
                        Chip(text = "$short ${m.moves.size + m.spells.size + m.altMoves.size}", selected = who == short) { state.who = short }
                    }
                }
            }

            // ── 主角团招式（按角色分段，每人专属 Soul Crush）──
            val chars = party.filter { who == "全部" || it.cn.startsWith(who) }
            for (m in chars) {
                // 通常技 + 变身形态 + 菜单魔法 三张表合成一个可搜索清单
                val all = m.moves + m.altMoves + m.spells
                val mv = all.filter {
                    matches(it.cn) || matches(it.jp) || matches(it.en) || matches(it.eff) ||
                        matches(it.extra) || matches(it.note) || matches(it.elem) || matches(m.cn)
                }
                if (mv.isEmpty()) continue
                item(key = "h_" + m.cn) {
                    val c = classColor(m.cls)
                    SectionTitle(
                        m.cn.split("／")[0] + "　" + m.cls,
                        "SOUL CRUSH · " + m.sc + "　·　通常技 ${m.moves.size}" +
                            (if (m.altMoves.isEmpty()) "" else " ＋变身 ${m.altMoves.size}") +
                            (if (m.spells.isEmpty()) "" else " ／魔法 ${m.spells.size}")
                    )
                    Column(modifier = Modifier.padding(horizontal = 14.dp)) {
                        for (x in mv) MoveRow(x, c)
                    }
                }
            }

            // 英灵的大魔法与初始技能（不上场时也常被查）
            if (who == "全部") {
                val eins = einherjar.filter {
                    matches(it.cn) || matches(it.en) || matches(it.gm) || matches(it.skill) || matches(it.cls)
                }
                if (eins.isNotEmpty()) {
                    item(key = "ein_head") {
                        SectionTitle("英灵 · 大魔法与初始技能", "EINHERJAR SPELLS")
                    }
                    items(eins, key = { "e_" + it.id }) { e ->
                        Column(modifier = Modifier.padding(horizontal = 14.dp, vertical = 2.dp)) {
                            Panel(accent = classColor(e.cls).copy(alpha = 0.35f)) {
                                Row(verticalAlignment = Alignment.CenterVertically) {
                                    Text(
                                        e.cn,
                                        color = classColor(e.cls),
                                        fontSize = 13.sp,
                                        fontWeight = FontWeight.Bold
                                    )
                                    Spacer(modifier = Modifier.width(8.dp))
                                    Pill(e.cls, classColor(e.cls))
                                    Spacer(modifier = Modifier.weight(1f))
                                    Text(e.skill, color = InkDim, fontSize = 11.5.sp)
                                }
                                if (e.gm.isNotBlank() && e.gm != "—") {
                                    Text(
                                        text = "大魔法 " + e.gm,
                                        color = InkSub,
                                        fontSize = 12.sp,
                                        lineHeight = 17.sp,
                                        modifier = Modifier.padding(top = 3.dp)
                                    )
                                }
                            }
                        }
                    }
                }
            }
        } else {
            // ── 英灵通常技：职业 → 角色 → 招式 ──
            item {
                Row(
                    modifier = Modifier
                        .horizontalScroll(rememberScrollState())
                        .padding(start = 16.dp, end = 16.dp, bottom = 2.dp)
                ) {
                    for (c in CLASSES) {
                        Chip(text = c, selected = cls == c) { state.cls = c; state.whoE = "全部" }
                    }
                }
            }
            val classChars = einherjar.filter { it.cls == cls }.sortedBy { it.id }
            item {
                Row(
                    modifier = Modifier
                        .horizontalScroll(rememberScrollState())
                        .padding(start = 16.dp, end = 16.dp, bottom = 2.dp)
                ) {
                    Chip(text = "全部 ${classChars.size}", selected = whoE == "全部") { state.whoE = "全部" }
                    for (e in classChars) {
                        Chip(text = e.cn, selected = whoE == e.cn) { state.whoE = e.cn }
                    }
                }
            }
            item {
                Text(
                    "通常技按职业通用，只有习得等级因人而异；决之技同职业全员共用。",
                    color = InkFaint,
                    fontSize = 11.5.sp,
                    modifier = Modifier.padding(start = 16.dp, end = 16.dp, top = 2.dp, bottom = 6.dp)
                )
            }

            val accent = classColor(cls)
            if (whoE == "全部") {
                // 职业总表：合并本职业所有人的习得情况
                val order = LinkedHashMap<String, MutableList<Pair<String, String>>>()
                for (e in classChars) for (m in e.moves) {
                    val key = m.jp
                    val list = order.getOrPut(key) { ArrayList() }
                    list.add(Pair(e.cn, m.lv))
                }
                for ((jp, learners) in order) {
                    val sample = classChars.firstOrNull { e -> e.moves.any { it.jp == jp } }
                        ?.moves?.first { it.jp == jp } ?: continue
                    if (!hit(sample) && !learners.any { matches(it.first) }) continue
                    item(key = "a_" + jp) {
                        Column(modifier = Modifier.padding(horizontal = 14.dp)) {
                            AtkMoveRow(sample, accent, lvText = lrnSummary(learners))
                        }
                    }
                }
            } else {
                val me = classChars.firstOrNull { it.cn == whoE }
                val mv = me?.moves?.filter { hit(it) } ?: emptyList()
                if (mv.isEmpty()) {
                    item {
                        Text(
                            "没有匹配的招式。",
                            color = InkFaint,
                            fontSize = 11.sp,
                            modifier = Modifier.padding(16.dp)
                        )
                    }
                }
                for (m in mv) {
                    item(key = "a_" + whoE + "_" + m.jp) {
                        Column(modifier = Modifier.padding(horizontal = 14.dp)) {
                            AtkMoveRow(m, accent, lvText = "习得 Lv " + m.lv)
                        }
                    }
                }
                if (me != null) {
                    item(key = "a_hint") {
                        Text(
                            "同职业其他人的通常技相同，只是习得等级不同；点「全部」可看本职业总表。",
                            color = InkFaint,
                            fontSize = 11.5.sp,
                            modifier = Modifier.padding(start = 16.dp, end = 16.dp, top = 8.dp)
                        )
                    }
                }
            }
        }

        item { Spacer(modifier = Modifier.height(24.dp)) }
    }
}

/** 习得者摘要：人数 + Lv 区间，如「习得者 6/10 · Lv 1–38（含 SG 1 人）」 */
private fun lrnSummary(learners: List<Pair<String, String>>): String {
    val nums = learners.mapNotNull { it.second.toIntOrNull() }
    val sg = learners.count { it.second == "SG" }
    val sb = StringBuilder("习得者 ${learners.size}")
    val lo = nums.minOrNull()
    val hi = nums.maxOrNull()
    if (lo != null && hi != null) {
        sb.append(" · Lv ").append(lo).append(if (hi != lo) "–" + hi else "")
    }
    if (sg > 0) sb.append(if (nums.isEmpty()) " · SG" else " · SG $sg 人")
    return sb.toString()
}

@Composable
private fun AtkMoveRow(m: AtkMove, accent: androidx.compose.ui.graphics.Color, lvText: String) {
    Column(modifier = Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = m.en.ifBlank { m.jp },
                color = InkMain,
                fontSize = 12.5.sp,
                fontWeight = FontWeight.Medium,
                modifier = Modifier.weight(1f)
            )
            if (m.elem.isNotBlank()) {
                Pill(m.elem, accent)
                Spacer(modifier = Modifier.width(6.dp))
            }
            Text("AP ${m.ap}", color = Gold.copy(alpha = 0.85f), fontSize = 11.5.sp)
            Spacer(modifier = Modifier.width(8.dp))
            Text(m.gauge, color = accent, fontSize = 11.5.sp)
        }
        Text(
            text = m.jp + "　直译 " + m.cn + "　" + lvText,
            color = InkFaint,
            fontSize = 11.sp,
            lineHeight = 16.sp
        )
        if (m.desc.isNotBlank()) {
            Text(m.desc, color = InkSub, fontSize = 11.sp, lineHeight = 15.sp)
        }
        if (m.note.isNotBlank()) {
            Text(m.note, color = InkDim, fontSize = 11.5.sp, lineHeight = 15.sp)
        }
    }
}

private val CLASSES = listOf("轻战士", "重战士", "弓战士", "魔术师")

@Composable
private fun MoveRow(mv: Move, accent: androidx.compose.ui.graphics.Color) {
    Column(modifier = Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Column(modifier = Modifier.weight(1f)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(
                        text = mv.cn.ifBlank { mv.en },
                        color = InkMain,
                        fontSize = 12.5.sp,
                        fontWeight = FontWeight.Medium
                    )
                    if (mv.kind.isNotBlank() && mv.kind != "通常技") {
                        Spacer(modifier = Modifier.width(6.dp))
                        Pill(mv.kind, InkDim)
                    }
                }
                // 日文原名 / 英文名并列：中文为主，细节可回溯原文
                val sub = listOf(mv.jp, mv.en).filter { it.isNotBlank() && it != "—" && it != mv.cn }
                if (sub.isNotEmpty()) {
                    Text(sub.joinToString("　·　"), color = InkFaint, fontSize = 11.sp)
                }
            }
            if (mv.lv.isNotBlank() && mv.lv != "—") {
                Text(if (mv.lv == "SG") "SG" else "Lv ${mv.lv}",
                    color = InkDim, fontSize = 11.sp)
                Spacer(modifier = Modifier.width(8.dp))
            }
            if (mv.ap.isNotBlank() && mv.ap != "—") {
                Text("AP ${mv.ap}", color = Gold.copy(alpha = 0.85f), fontSize = 11.5.sp)
                Spacer(modifier = Modifier.width(8.dp))
            }
            if (mv.spec.isNotBlank() && mv.spec != "—") {
                Text(mv.spec, color = accent, fontSize = 11.5.sp)
            }
            if (mv.heat.isNotBlank() && mv.heat != "—") {
                Spacer(modifier = Modifier.width(8.dp))
                Text("热量 ${mv.heat}", color = InkFaint, fontSize = 11.sp)
            }
        }
        if (mv.eff.isNotBlank() && mv.eff != "—") {
            Text(mv.eff, color = InkSub, fontSize = 11.sp, lineHeight = 15.sp)
        }
        if (mv.extra.isNotBlank() && mv.extra != "—") {
            Text(mv.extra, color = InkDim, fontSize = 11.5.sp, lineHeight = 15.sp)
        }
        if (mv.note.isNotBlank() && mv.note != "—") {
            Text(mv.note, color = InkFaint, fontSize = 11.5.sp, lineHeight = 15.sp)
        }
    }
}
