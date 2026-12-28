package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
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
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Move
import com.vp2.guide.data.PartyMember
import com.vp2.guide.data.Reward

@Composable
fun PartyListScreen(
    members: List<PartyMember>,
    onSelect: (PartyMember) -> Unit,
    embedded: Boolean = false
) {
    LazyColumn(modifier = Modifier.fillMaxSize()) {
        if (!embedded) item {
            ScreenHeader("主角团", "MAIN PARTY · ${members.size} 名")
        }
        items(members) { m ->
            val c = classColor(m.cls)
            Surface(
                shape = RoundedCornerShape(10.dp),
                color = PanelBg.copy(alpha = 0.6f),
                border = BorderStroke(1.dp, Line),
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp, vertical = 4.dp)
                    .clickable { onSelect(m) }
            ) {
                Row(modifier = Modifier.padding(12.dp), verticalAlignment = Alignment.Top) {
                    Box(
                        modifier = Modifier
                            .width(3.dp)
                            .height(34.dp)
                            .background(c, RoundedCornerShape(2.dp))
                    )
                    Spacer(Modifier.width(11.dp))
                    // 左列放名字、职业标签和英文名；右列是整句的离队说明。
                    // 两列按固定比例分宽度，名字不再和右列抢空间，也就不会被挤成两三行。
                    Column(modifier = Modifier.weight(1f)) {
                        Text(m.cn, color = InkMain, fontSize = 15.sp, fontWeight = FontWeight.Bold)
                        Spacer(Modifier.height(4.dp))
                        Pill(m.cls, c)
                        Spacer(Modifier.height(3.dp))
                        Text(m.en, color = InkFaint, fontSize = 11.5.sp)
                    }
                    Spacer(Modifier.width(10.dp))
                    // 右列比左列窄：最长的离队说明约 21 个字，这样分行后两行放得下。
                    // 顶部留 3dp，让两列第一行文字的中心对齐。
                    Column(
                        horizontalAlignment = Alignment.End,
                        modifier = Modifier.weight(0.7f).padding(top = 3.dp)
                    ) {
                        // 说明会折成多行，右对齐才能和下面的奖励文字保持同一条右边线
                        Text(
                            text = m.leave,
                            color = InkDim,
                            fontSize = 11.sp,
                            lineHeight = 16.sp,
                            textAlign = TextAlign.End
                        )
                        if (m.rewards.isNotEmpty()) {
                            Spacer(Modifier.height(3.dp))
                            Text(
                                "Lv" + m.rewards.first().lv.filter { it.isDigit() } + " 奖励",
                                color = Gold.copy(alpha = 0.85f),
                                fontSize = 11.sp
                            )
                        }
                    }
                }
            }
        }

        item { Spacer(Modifier.height(20.dp)) }
    }
}

@Composable
fun PartyDetailScreen(m: PartyMember, onBack: () -> Unit) {
    val c = classColor(m.cls)
    Column(modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        BackBar("返回主角团", onBack)

        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Text(m.cn, color = InkMain, fontSize = 24.sp, fontWeight = FontWeight.Bold)
            Text(m.en, color = InkFaint, fontSize = 11.5.sp)
            if (m.aka.isNotEmpty()) {
                Text(
                    "又名 " + m.aka.joinToString("／"),
                    color = InkDim,
                    fontSize = 11.sp,
                    modifier = Modifier.padding(top = 2.dp)
                )
            }
            Row(modifier = Modifier.padding(top = 8.dp)) {
                Pill(m.cls, c)
            }

            SectionTitle("档案", "PROFILE")
            Panel(accent = c.copy(alpha = 0.35f)) {
                InfoRow("加入", m.join, 66)
                InfoRow("离队", m.leave, 66)
                InfoRow("初始技能", m.skill, 66)
                InfoRow("决之技", m.sc, 66)
            }
            Text(m.note, color = InkSub, fontSize = 12.5.sp, lineHeight = 19.sp,
                modifier = Modifier.padding(top = 12.dp))

            if (m.rewards.isNotEmpty()) {
                SectionTitle("离队奖励", "LEAVE REWARD · 按离队时等级发放")
                for (r in m.rewards) {
                    Panel(
                        accent = Gold.copy(alpha = 0.35f),
                        modifier = Modifier.padding(vertical = 3.dp)
                    ) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Pill(r.lv, Gold)
                            Spacer(Modifier.width(8.dp))
                            Text(r.item, color = InkMain, fontSize = 13.sp, fontWeight = FontWeight.Bold)
                            Spacer(Modifier.weight(1f))
                            Text(r.whenText, color = InkFaint, fontSize = 11.5.sp)
                        }
                        Text(
                            r.spec,
                            color = InkDim,
                            fontSize = 11.5.sp,
                            lineHeight = 16.sp,
                            modifier = Modifier.padding(top = 4.dp)
                        )
                    }
                }
                Text(
                    "二周目门槛 +5 级；练到门槛再放走，装备才拿得到。",
                    color = InkFaint,
                    fontSize = 11.5.sp,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
            NoteBox(m.quote)

            if (m.moves.isNotEmpty()) {
                SectionTitle("通常技", "MOVES · ${m.moves.size} · 含习得 Lv")
                Text(
                    "「SG」＝红莲迷宫（炽天使之门）宝箱技；热量＝决之技槽增加量，" +
                        "合计越高越早能开决之技。",
                    color = InkFaint,
                    fontSize = 11.5.sp,
                    lineHeight = 15.sp,
                    modifier = Modifier.padding(top = 2.dp)
                )
                m.moves.forEach { mv -> MoveCard(mv, c) }
            }

            if (m.altMoves.isNotEmpty()) {
                SectionTitle(m.altTitle, "ALT FORM · ${m.altMoves.size}")
                if (m.altNote.isNotEmpty()) {
                    Text(
                        m.altNote,
                        color = InkDim,
                        fontSize = 11.5.sp,
                        lineHeight = 18.sp,
                        modifier = Modifier.padding(bottom = 4.dp)
                    )
                }
                m.altMoves.forEach { mv -> MoveCard(mv, c) }
            }

            if (m.spells.isNotEmpty()) {
                SectionTitle("菜单魔法", "MAGIC · ${m.spells.size}")
                m.spells.forEach { mv -> MoveCard(mv, c) }
            }
            Spacer(Modifier.height(28.dp))
        }
    }
}

@Composable
private fun MoveCard(mv: Move, accent: androidx.compose.ui.graphics.Color) {
    Panel(modifier = Modifier.padding(vertical = 4.dp), accent = Line) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(mv.cn, color = InkMain, fontSize = 14.sp, fontWeight = FontWeight.Bold)
            Spacer(Modifier.width(7.dp))
            if (mv.ap != "—" && mv.ap.isNotEmpty()) Pill("AP ${mv.ap}", Gold)
            Spacer(Modifier.width(5.dp))
            if (mv.heat != "—" && mv.heat.isNotEmpty()) Pill("热量 ${mv.heat}", accent)
            if (mv.lv.isNotEmpty() && mv.lv != "—") {
                Pill(if (mv.lv == "SG") "SG 宝箱" else "Lv ${mv.lv}", InkDim)
            }
        }
        // 日文原名与英文名并列在一行：中文为主，细节可回溯原文
        val aliases = listOf(mv.jp, mv.en).filter { it.isNotEmpty() && it != "—" && it != mv.cn }
        if (aliases.isNotEmpty()) {
            Text(aliases.joinToString("　·　"), color = InkFaint, fontSize = 11.sp)
        }
        Row(modifier = Modifier.padding(top = 5.dp)) {
            if (mv.spec.isNotEmpty() && mv.spec != "—") {
                Text("热量×段数 ${mv.spec}", color = InkDim, fontSize = 11.5.sp)
                Spacer(Modifier.width(12.dp))
            }
            if (mv.elem.isNotEmpty() && mv.elem != "—") {
                Text(mv.elem + "属性", color = elementTint(mv.elem), fontSize = 11.5.sp)
                Spacer(Modifier.width(12.dp))
            }
            if (mv.eff.isNotEmpty() && mv.eff != "—") {
                Text(mv.eff, color = InkSub, fontSize = 11.5.sp)
            }
        }
        if (mv.extra.isNotEmpty() && mv.extra != "—") {
            Text(mv.extra, color = Gold.copy(alpha = 0.85f), fontSize = 11.5.sp,
                modifier = Modifier.padding(top = 3.dp))
        }
        if (mv.note.isNotEmpty() && mv.note != "—") {
            Text(mv.note, color = InkDim, fontSize = 11.5.sp, lineHeight = 17.sp,
                modifier = Modifier.padding(top = 3.dp))
        }
    }
}

/** 招式属性配色：与敌人图鉴的弱点色同一套，方便眼熟 */
private fun elementTint(e: String): Color = when {
    e.contains("炎") -> Color(0xFFFF8F6B)
    e.contains("氷") -> Color(0xFF8FD0FF)
    e.contains("雷") -> Color(0xFFFFD479)
    e.contains("土") -> Color(0xFFA9E08A)
    e.contains("聖") -> Color(0xFFE8EEF8)
    e.contains("闇") -> Color(0xFFC7A6FF)
    else -> InkSub
}
