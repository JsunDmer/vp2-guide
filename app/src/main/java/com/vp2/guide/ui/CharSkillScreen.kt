package com.vp2.guide.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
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
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Einherjar
import com.vp2.guide.data.PartyMember
import com.vp2.guide.data.Skill
import com.vp2.guide.data.SkillDoc

/** 技能栏的一条：技能表里的技能 + 哪些角色初始就会（英灵 / 主角团） */
private data class CharSkillRow(
    val skill: Skill,
    val eins: List<String>,
    val party: List<String>
)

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

/**
 * 「角色 → 技能」：把英灵与主角团的初始技能按技能表汇总，显示每个技能的效果、符文、CP 与持有者。
 * 数据来自 einherjar.json / party.json 的 skillRefs（技能表 skills.json 的日文名）。
 */
@Composable
fun CharSkillLibrary(
    skills: SkillDoc,
    einherjar: List<Einherjar>,
    party: List<PartyMember>,
    state: CharSkillState
) {
    val rows = ArrayList<CharSkillRow>()
    for (s in skills.skills) {
        val eins = einherjar.filter { s.jp in it.skillRefs }.map { it.cn }
        val ps = party.filter { s.jp in it.skillRefs }.map { it.cn.split("／").first() }
        if (eins.isNotEmpty() || ps.isNotEmpty()) {
            rows.add(CharSkillRow(s, eins, ps))
        }
    }

    val query = state.query
    val who = state.who
    val shown = rows.filter { r ->
        (who == "all" || (who == "ein" && r.eins.isNotEmpty()) || (who == "party" && r.party.isNotEmpty())) &&
            (query.isBlank() ||
                r.skill.cn.contains(query) ||
                r.skill.jp.contains(query) ||
                r.skill.eff.contains(query) ||
                r.skill.tip.contains(query) ||
                r.eins.any { it.contains(query) } ||
                r.party.any { it.contains(query) })
    }

    LazyColumn(modifier = Modifier.fillMaxWidth()) {
        item {
            OutlinedTextField(
                value = query,
                onValueChange = { state.query = it },
                singleLine = true,
                placeholder = { Text("搜技能名 / 效果 / 角色（如 铁拳、弓战士、米特拉）", fontSize = 12.5.sp) },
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
                    .fillMaxWidth()
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, end = 16.dp, bottom = 4.dp)
            ) {
                Chip(text = "全部 ${rows.size}", selected = who == "all") { state.who = "all" }
                Chip(
                    text = "英灵 ${rows.count { it.eins.isNotEmpty() }}",
                    selected = who == "ein"
                ) { state.who = "ein" }
                Chip(
                    text = "主角团 ${rows.count { it.party.isNotEmpty() }}",
                    selected = who == "party"
                ) { state.who = "party" }
            }
        }
        item {
            Text(
                text = "共 ${shown.size} 个技能初始就会 · 点卡片上的符文可查对应饰品",
                color = InkFaint,
                fontSize = 11.sp,
                modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 6.dp)
            )
        }
        if (shown.isEmpty()) item { EmptyState("没有符合条件的初始技能") }
        items(shown, key = { it.skill.jp }) { r -> CharSkillCard(r) }
        item { Spacer(Modifier.height(24.dp)) }
    }
}

@Composable
private fun CharSkillCard(r: CharSkillRow) {
    val s = r.skill
    val tc = when (s.type) {
        "St" -> Color(0xFF8FD0FF)
        "At" -> Color(0xFFFF9F7A)
        "De" -> Color(0xFFA9E08A)
        "Cr" -> Color(0xFFFFD479)
        "Re" -> Color(0xFFD5A8FF)
        else -> InkDim
    }
    Column(modifier = Modifier.padding(horizontal = 16.dp, vertical = 3.dp)) {
        Panel(accent = Line) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(modifier = Modifier.weight(1f)) {
                    Text(s.cn, color = InkMain, fontSize = 14.5.sp, fontWeight = FontWeight.Bold)
                    if (s.jp.isNotEmpty()) {
                        Text(s.jp, color = InkFaint, fontSize = 11.sp)
                    }
                }
                Pill("CP ${s.cp}", Gold)
                Spacer(Modifier.width(5.dp))
                Pill("第 ${s.ch} 章", tc)
            }
            if (s.runes.isNotEmpty()) {
                Row(modifier = Modifier.padding(top = 5.dp), verticalAlignment = Alignment.CenterVertically) {
                    RuneRow(runes = s.runes, accent = runeColor(s.color), iconSize = 20.dp)
                }
            }
            Text(s.eff, color = InkSub, fontSize = 12.sp, lineHeight = 18.sp,
                modifier = Modifier.padding(top = 4.dp))
            if (s.tip.isNotEmpty()) {
                Text(s.tip, color = Gold.copy(alpha = 0.85f), fontSize = 11.sp, lineHeight = 16.sp,
                    modifier = Modifier.padding(top = 2.dp))
            }
            if (r.eins.isNotEmpty()) {
                Text(
                    "英灵：${r.eins.joinToString("、")}",
                    color = InkDim, fontSize = 11.5.sp, lineHeight = 17.sp,
                    modifier = Modifier.padding(top = 5.dp)
                )
            }
            if (r.party.isNotEmpty()) {
                Text(
                    "主角团：${r.party.joinToString("、")}",
                    color = InkDim, fontSize = 11.5.sp, lineHeight = 17.sp,
                    modifier = Modifier.padding(top = 2.dp)
                )
            }
        }
    }
}

/** 「角色 → 魔法」：菜单魔法（19 条汇总，谁在哪级学）与大魔法（4 条，按持有人分组） */
@Composable
fun MagicLibrary(
    einherjar: List<Einherjar>,
    party: List<PartyMember>,
    state: MagicState
) {
    val menu = LinkedHashMap<String, MagicRow>()
    fun addMenu(cn: String, jp: String, en: String, ap: String, elem: String, eff: String, who: String, lv: String) {
        val row = menu.getOrPut(cn) {
            MagicRow(cn, jp, en, ap, elem, eff, ArrayList())
        }
        row.learners.add(who to lv)
    }
    for (m in party) {
        for (s in m.spells) {
            addMenu(s.cn, s.jp, s.en, s.ap, s.elem, s.eff, m.cn.split("／").first(), s.lv)
        }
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
            OutlinedTextField(
                value = query,
                onValueChange = { state.query = it },
                singleLine = true,
                placeholder = { Text("搜魔法名 / 效果 / 角色（如 治愈之泉、米特拉）", fontSize = 12.5.sp) },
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
                        Text(name, color = InkMain, fontSize = 14.5.sp, fontWeight = FontWeight.Bold)
                        Text(
                            "持有：" + holders.joinToString("、"),
                            color = InkDim, fontSize = 12.sp, lineHeight = 17.sp,
                            modifier = Modifier.padding(top = 4.dp)
                        )
                    }
                }
            }
        }
        item {
            Text(
                text = if (mode == 0)
                    "菜单魔法只有主角团（阿莉夏 / 鲁法斯 / 雷扎德 / 蕾娜丝）与魔术师英灵会；Lv 为各人习得等级。"
                else
                    "大魔法是魔术师英灵与雷扎德·瓦雷斯的决之技（Soul Crush），同种大魔法多人共用。",
                color = InkFaint, fontSize = 11.sp, lineHeight = 16.sp,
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
                    Text(r.cn, color = InkMain, fontSize = 14.5.sp, fontWeight = FontWeight.Bold)
                    Text(listOf(r.jp, r.en).filter { it.isNotBlank() }.joinToString("　·　"),
                        color = InkFaint, fontSize = 11.sp)
                }
                if (r.elem.isNotBlank()) {
                    Pill(r.elem, elementTone(r.elem))
                    Spacer(Modifier.width(5.dp))
                }
                Pill("AP ${r.ap}", Gold)
            }
            Text(r.eff, color = InkSub, fontSize = 12.sp, lineHeight = 18.sp,
                modifier = Modifier.padding(top = 4.dp))
            // 习得者：角色 + Lv（最多列 8 个，其余省略）
            val sorted = r.learners.sortedBy { it.second.toIntOrNull() ?: 999 }
            val text = sorted.take(8).joinToString("、") { "${it.first} Lv${it.second}" } +
                if (sorted.size > 8) " 等 ${sorted.size} 人" else ""
            Text(
                "习得：$text",
                color = InkDim, fontSize = 11.5.sp, lineHeight = 17.sp,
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
