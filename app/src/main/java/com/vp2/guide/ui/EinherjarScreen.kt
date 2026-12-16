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
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Einherjar

private val CLASS_TABS = listOf("全部", "轻战士", "重战士", "弓战士", "魔术师")

@Composable
fun EinherjarListScreen(list: List<Einherjar>, onSelect: (Einherjar) -> Unit) {
    var query by remember { mutableStateOf("") }
    var cls by remember { mutableStateOf("\u5168\u90e8") }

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
        ScreenHeader("英灵图鉴", "EINHERJAR · ${shown.size} / ${list.size}")

        OutlinedTextField(
            value = query,
            onValueChange = { query = it },
            singleLine = true,
            placeholder = { Text("搜索名字 / 英文 / 迷宫", fontSize = 13.sp, color = InkFaint) },
            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp)
        )

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, top = 10.dp, bottom = 8.dp)
        ) {
            CLASS_TABS.forEach { t ->
                Chip(text = t, selected = cls == t) { cls = t }
            }
        }

        LazyColumn(modifier = Modifier.weight(1f).fillMaxWidth()) {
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
            Box(modifier = Modifier.width(23.dp)) {
                Text("${e.id}", color = InkFaint, fontSize = 11.sp)
            }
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
                Text("${e.en}／${e.jp}", color = InkFaint, fontSize = 10.5.sp)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(e.prob, color = Gold, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                Text(e.dungeon, color = InkDim, fontSize = 10.5.sp)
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
                InfoRow("解放后所在", e.after, 66)
                InfoRow("战斗对话", e.conv, 66)
            }

            SectionTitle("解放回馈", "RELEASE REWARD")
            Panel {
                InfoRow("第 4 章前", e.itemA, 84)
                InfoRow("第 5 章后", e.itemB, 84)
                InfoRow("红莲开放后", e.itemC, 84)
            }

            Text("点评", color = Gold, fontSize = 13.sp, modifier = Modifier.padding(top = 16.dp))
            NoteBox(e.note)
            Spacer(Modifier.height(28.dp))
        }
    }
}
