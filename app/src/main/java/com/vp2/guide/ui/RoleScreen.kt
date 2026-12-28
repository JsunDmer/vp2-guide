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
import com.vp2.guide.data.PartyMember
import com.vp2.guide.data.SkillDoc
import com.vp2.guide.ui.Pill

/** 角色：英灵（内含图鉴 / 招式 / 魔法）/ 技能 / 主角团 三个一级视图 */
@Composable
fun RoleScreen(
    tab: Int,
    onTab: (Int) -> Unit,
    einherjar: List<Einherjar>,
    party: List<PartyMember>,
    skills: SkillDoc? = null,
    onSelectEin: (Einherjar) -> Unit,
    onSelectParty: (PartyMember) -> Unit,
    state: RoleState = remember { RoleState() }
) {
    val atkTotal = einherjar.sumOf { it.moves.size }
    val skillTotal = skills?.skills?.count { s ->
        einherjar.any { s.jp in it.skillRefs }
    } ?: 0
    val magicTotal = einherjar.sumOf { it.spells.size } + einherjar.count { it.gm.isNotBlank() && it.gm != "—" }
    Column(modifier = Modifier.fillMaxWidth()) {
        ScreenHeader(
            "角色",
            "ROLE · 英灵 ${einherjar.size} / 主角 ${party.size} / 招式 $atkTotal"
        )
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, end = 16.dp, bottom = 2.dp)
        ) {
            Chip(text = "英灵 ${einherjar.size}", selected = tab == 0) { onTab(0) }
            Chip(text = "技能 $skillTotal", selected = tab == 1) { onTab(1) }
            Chip(text = "主角团 ${party.size}", selected = tab == 2) { onTab(2) }
        }
        // 招式和魔法是英灵的资料子视图，不与「技能」「主角团」并列为一级入口。
        if (tab == 0) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, end = 16.dp, top = 6.dp, bottom = 2.dp)
            ) {
                Chip(text = "图鉴 ${einherjar.size}", selected = state.einView == 0) { state.einView = 0 }
                Chip(text = "招式 $atkTotal", selected = state.einView == 1) { state.einView = 1 }
                Chip(text = "魔法 $magicTotal", selected = state.einView == 2) { state.einView = 2 }
            }
        }
        Box(modifier = Modifier.weight(1f)) {
            when {
                tab == 0 && state.einView == 0 -> EinherjarListScreen(einherjar, onSelectEin, embedded = true, state = state.ein)
                tab == 0 && state.einView == 1 -> EinherjarMoveLibrary(einherjar, state.move)
                tab == 0 -> MagicLibrary(einherjar = einherjar, state = state.magic)
                tab == 1 -> CharSkillLibrary(
                    skills = skills ?: SkillDoc(),
                    einherjar = einherjar,
                    state = state.charSkill
                )
                else -> PartyListScreen(party, onSelectParty, embedded = true)
            }
        }
    }
}

/**
 * 英灵通常技总表（职业 → 角色 → 招式）；主角团招式已在「主角团」里各人详情中，不再重复。
 */
@Composable
private fun EinherjarMoveLibrary(einherjar: List<Einherjar>, state: MoveState) {
    val query = state.query
    val cls = state.cls                            // 英灵：按职业筛
    val whoE = state.whoE                          // 英灵：按角色筛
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
                placeholder = { Text("搜招式名 / 效果 / 角色（如 Nibelung、暴击、米特拉）", fontSize = 12.5.sp) },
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
        item {
            Row(
                modifier = Modifier
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, end = 16.dp, bottom = 2.dp)
            ) {
                Text(
                    "英灵通常技 · $atkTotal 条",
                    color = InkFaint,
                    fontSize = 11.5.sp,
                    modifier = Modifier.padding(end = 8.dp, top = 6.dp)
                )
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

