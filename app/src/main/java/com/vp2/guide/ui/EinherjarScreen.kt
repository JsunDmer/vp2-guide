package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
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
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Einherjar

private val CLASS_TABS = listOf("全部", "轻战士", "重战士", "弓战士", "魔术师")

@Composable
fun EinherjarListScreen(
    list: List<Einherjar>,
    onSelect: (Einherjar) -> Unit,
    embedded: Boolean = false,
    state: EinherjarState = remember { EinherjarState() }
) {
    val query = state.query
    val cls = state.cls

    val shown = list.filter { e ->
        (cls == "\u5168\u90e8" || e.cls == cls) && (
            query.isBlank() ||
                e.cn.contains(query) ||
                e.en.contains(query, ignoreCase = true) ||
                e.jp.contains(query) ||
                e.dungeon.contains(query)
            )
    }

    Column(modifier = Modifier.fillMaxSize()) {
        if (!embedded) ScreenHeader("英灵图鉴", "EINHERJAR · ${shown.size} / ${list.size}")

        OutlinedTextField(
            value = query,
            onValueChange = { state.query = it },
            singleLine = true,
            placeholder = { Text("搜索名字 / 英文 / 迷宫", fontSize = 13.sp, color = InkFaint) },
            trailingIcon = {
                if (query.isNotEmpty()) {
                    Text(
                        "清除", color = Gold, fontSize = 12.sp,
                        modifier = Modifier.padding(end = 8.dp).clickable { state.query = "" }
                    )
                }
            },
            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp)
        )

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, top = 10.dp, bottom = 8.dp)
        ) {
            CLASS_TABS.forEach { t ->
                Chip(text = t, selected = cls == t) { state.cls = t }
            }
        }

        LazyColumn(modifier = Modifier.weight(1f).fillMaxWidth()) {
            if (shown.isEmpty()) item { EmptyState("没有符合条件的英灵") }
            items(shown) { e ->
                EinherjarCard(e) { onSelect(e) }
            }
            item { Spacer(Modifier.height(16.dp)) }
        }
    }
}

@Composable
private fun EinherjarCard(e: Einherjar, onClick: () -> Unit) {
    val c = classColor(e.cls)
    Surface(
        shape = RoundedCornerShape(10.dp),
        color = PanelBg.copy(alpha = 0.6f),
        border = BorderStroke(1.dp, Line),
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 4.dp)
            .clickable { onClick() }
    ) {
        Row(modifier = Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            Box(modifier = Modifier.width(20.dp)) {
                Text("${e.id}", color = InkFaint, fontSize = 11.sp)
            }
            Spacer(Modifier.width(10.dp))
            Box(
                modifier = Modifier
                    .width(3.dp)
                    .height(32.dp)
                    .background(c, RoundedCornerShape(2.dp))
            )
            Spacer(Modifier.width(10.dp))
            Column(modifier = Modifier.weight(1f)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(e.cn, color = InkMain, fontSize = 15.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.width(7.dp))
                    Pill(e.cls, c)
                }
                Spacer(Modifier.height(2.dp))
                Text("${e.en}／${e.jp}", color = InkFaint, fontSize = 11.5.sp)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(e.prob, color = Gold, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                Text(e.dungeon, color = InkDim, fontSize = 11.5.sp)
            }
        }
    }
}

@Composable
fun EinherjarDetailScreen(e: Einherjar, onBack: () -> Unit) {
    val c = classColor(e.cls)
    Column(modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        BackBar("返回图鉴", onBack)

        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Text(e.cn, color = InkMain, fontSize = 25.sp, fontWeight = FontWeight.Bold)
            Text("${e.en}／${e.jp}", color = InkFaint, fontSize = 11.5.sp)
            Row(modifier = Modifier.padding(top = 8.dp)) {
                Pill(e.cls, c)
                Spacer(Modifier.width(6.dp))
                Pill("出现率 ${e.prob}", Gold)
            }

            SectionTitle("基本资料", "PROFILE")
            Panel(accent = c.copy(alpha = 0.35f)) {
                InfoRow("生卒年", e.years + "（\u5927\u9646\u5386）")
                InfoRow("遗物所在", e.dungeon)
                InfoRow("遗物位置", e.relic, 66)
                InfoRow("初始技能", e.skill, 66)
                InfoRow("属性抗性", e.resist, 66)
                InfoRow("大魔法", e.gm, 66)
                InfoRow("战斗对话", e.conv, 66)
            }

            if (e.moves.isNotEmpty()) {
                SectionTitle("通常技", "ATTACK · 按习得 Lv 排序")
                Panel(accent = c.copy(alpha = 0.25f)) {
                    for (m in e.moves) {
                        Row(
                            modifier = Modifier.fillMaxWidth().padding(vertical = 3.dp),
                            verticalAlignment = Alignment.Top
                        ) {
                            Text(
                                "Lv " + m.lv,
                                color = Gold,
                                fontSize = 11.sp,
                                modifier = Modifier.width(42.dp).padding(top = 1.dp)
                            )
                            Column(modifier = Modifier.weight(1f)) {
                                Row(verticalAlignment = Alignment.CenterVertically) {
                                    Text(
                                        m.en,
                                        color = InkMain,
                                        fontSize = 12.sp,
                                        fontWeight = FontWeight.Medium
                                    )
                                    if (m.elem.isNotBlank()) {
                                        Spacer(modifier = Modifier.width(5.dp))
                                        Pill(m.elem, c)
                                    }
                                }
                                Text(
                                    m.jp + " · 直译 " + m.cn,
                                    color = InkFaint,
                                    fontSize = 11.sp,
                                    lineHeight = 16.sp
                                )
                                Text(m.desc, color = InkSub, fontSize = 11.5.sp, lineHeight = 16.sp)
                                if (m.note.isNotBlank()) {
                                    Text(m.note, color = InkDim, fontSize = 11.sp, lineHeight = 16.sp)
                                }
                            }
                            Spacer(modifier = Modifier.width(6.dp))
                            Column(horizontalAlignment = Alignment.End) {
                                Text("AP " + m.ap, color = Gold.copy(alpha = 0.85f), fontSize = 11.sp)
                                Text(m.gauge, color = c, fontSize = 11.sp)
                            }
                        }
                    }
                }
                Text(
                    "通常技与决之技按职业通用（本站仅习得 Lv 因人而异）；SG＝红莲迷宫取得同名道具后习得。",
                    color = InkFaint,
                    fontSize = 11.sp,
                    lineHeight = 16.sp,
                    modifier = Modifier.padding(top = 5.dp)
                )
            }

            if (e.spells.isNotEmpty()) {
                SectionTitle("菜单魔法", "MAGIC · 按习得 Lv 排序")
                Panel(accent = c.copy(alpha = 0.25f)) {
                    for (m in e.spells) {
                        Row(
                            modifier = Modifier.fillMaxWidth().padding(vertical = 3.dp),
                            verticalAlignment = Alignment.Top
                        ) {
                            Text(
                                "Lv " + m.lv,
                                color = Gold,
                                fontSize = 11.sp,
                                modifier = Modifier.width(42.dp).padding(top = 1.dp)
                            )
                            Column(modifier = Modifier.weight(1f)) {
                                Row(verticalAlignment = Alignment.CenterVertically) {
                                    Text(
                                        m.cn,
                                        color = InkMain,
                                        fontSize = 12.sp,
                                        fontWeight = FontWeight.Medium
                                    )
                                    if (m.elem.isNotBlank()) {
                                        Spacer(modifier = Modifier.width(5.dp))
                                        Pill(m.elem, c)
                                    }
                                }
                                Text(
                                    m.en + " · " + m.jp,
                                    color = InkFaint,
                                    fontSize = 11.sp,
                                    lineHeight = 16.sp
                                )
                                Text(m.desc, color = InkSub, fontSize = 11.5.sp, lineHeight = 16.sp)
                                if (m.note.isNotBlank()) {
                                    Text(m.note, color = InkDim, fontSize = 11.sp, lineHeight = 16.sp)
                                }
                            }
                            Spacer(modifier = Modifier.width(6.dp))
                            Text("AP " + m.ap, color = Gold.copy(alpha = 0.85f), fontSize = 11.sp)
                        }
                    }
                }
                Text(
                    "只有魔术师英灵会菜单魔法；同一魔法各人习得等级不同，Lv 越小越早学会。",
                    color = InkFaint,
                    fontSize = 11.sp,
                    lineHeight = 16.sp,
                    modifier = Modifier.padding(top = 5.dp)
                )
            }

            SectionTitle("解放回馈", "RELEASE REWARD")
            // 领回馈的地方与规则：解放后去「解放后所在」找 TA 交谈，按解放时所在章节的档位领一次
            val hasAnyReward = listOf(e.itemA, e.itemB, e.itemC).any { it.isNotBlank() && it != "—" }
            Panel {
                Row(modifier = Modifier.padding(bottom = 4.dp), verticalAlignment = Alignment.Top) {
                    Text("重逢地点", color = InkFaint, fontSize = 12.5.sp, modifier = Modifier.width(84.dp))
                    Column {
                        Text(
                            text = e.after,
                            color = Gold,
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Bold
                        )
                        Text(
                            text = "解放后到上面这处「解放后所在」找 TA 交谈领取；按解放时所在的章节阶段领其中一栏，同一阶段只能领一次",
                            color = InkDim,
                            fontSize = 11.5.sp,
                            lineHeight = 15.sp,
                            modifier = Modifier.padding(top = 2.dp)
                        )
                    }
                }
                if (hasAnyReward) {
                    InfoRow("第 4 章前", e.itemA, 84)
                    InfoRow("第 5 章后", e.itemB, 84)
                    InfoRow("红莲开放后", e.itemC, 84)
                } else {
                    Text(
                        text = "这位英灵解放后没有回馈道具（到重逢地点交谈也不给东西）",
                        color = InkFaint,
                        fontSize = 12.sp,
                        modifier = Modifier.padding(top = 2.dp)
                    )
                }
            }
            Text(
                text = "同一时期只能领一次；装备（饰品除外）会被带走。解放条件：等级达到「加入等级＋5」。",
                color = InkFaint,
                fontSize = 11.sp,
                lineHeight = 16.sp,
                modifier = Modifier.padding(top = 4.dp)
            )

            Text("点评", color = Gold, fontSize = 13.sp, modifier = Modifier.padding(top = 16.dp))
            NoteBox(e.note)
            Spacer(Modifier.height(28.dp))
        }
    }
}
