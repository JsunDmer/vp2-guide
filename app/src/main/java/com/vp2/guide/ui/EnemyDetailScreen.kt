package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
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
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.BossGuide
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.ItemEntry

/** 敌人详情：从迷宫页点敌人 / 从物品详情点掉落来源进入。 */
@Composable
fun EnemyDetailScreen(
    e: Enemy,
    items: Map<String, ItemEntry>,
    bosses: List<BossGuide> = emptyList(),
    onItem: (ItemEntry) -> Unit,
    onBack: () -> Unit
) {
    // 这个敌人如果是迷宫 Boss，就带出对应的打法手册
    val guides = bosses.filter { it.enemy == e.nameCn }
    Column(modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        BackBar("返回", onBack)
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Text(e.nameCn.ifBlank { e.name }, color = InkMain, fontSize = 22.sp, fontWeight = FontWeight.Bold)
            if (e.nameCn.isNotBlank()) {
                Text(e.name, color = InkFaint, fontSize = 11.sp)
            }

            SectionTitle("基本", "STATS")
            Panel(accent = if (e.la.isNotBlank()) Gold.copy(alpha = 0.45f) else Line) {
                InfoRow("HP", e.hp, 60)
                InfoRow("弱点", if (e.weak == "-") "无" else e.weak, 60)
                InfoRow("EXP", e.exp, 60)
                InfoRow("OTH", othNum(e.oth), 60)
                InfoRow("出没", e.dungeons.joinToString("／"), 60)
            }

            if (e.la.isNotBlank()) {
                SectionTitle("LA 掉落 · 部位破坏 / 最后一击", "LAST ATTACK")
                LinkedItemText(
                    text = e.laCn.ifBlank { e.la }, items = items,
                    color = Gold, fontSize = 13.sp, lineHeight = 19.sp, onItem = onItem
                )
                if (e.laCn.isNotBlank()) {
                    Text(e.la, color = InkFaint, fontSize = 10.sp, lineHeight = 14.sp)
                }
            }
            if (e.drop.isNotBlank()) {
                SectionTitle("普通掉落", "DROP")
                LinkedItemText(
                    text = e.dropCn.ifBlank { e.drop }, items = items,
                    color = InkSub, fontSize = 13.sp, lineHeight = 19.sp, onItem = onItem
                )
                if (e.dropCn.isNotBlank()) {
                    Text(e.drop, color = InkFaint, fontSize = 10.sp, lineHeight = 14.sp)
                }
            }
            for (g in guides) {
                SectionTitle("Boss 打法 · ${g.round}", "BOSS GUIDE")
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("HP ${g.hp}", color = InkDim, fontSize = 12.sp)
                    if (g.weak.isNotBlank()) {
                        Spacer(Modifier.width(10.dp))
                        Text("弱点 ${g.weak}", color = Gold, fontSize = 12.sp)
                    }
                }
                if (g.resist.isNotBlank()) {
                    Text("耐性 ${g.resist}", color = InkDim, fontSize = 11.sp, modifier = Modifier.padding(top = 1.dp))
                }
                if (g.drops.isNotBlank()) {
                    Text("掉落 ${g.drops}", color = InkFaint, fontSize = 11.sp, lineHeight = 16.sp,
                        modifier = Modifier.padding(top = 2.dp))
                }
                if (g.phases.isNotEmpty()) {
                    Text("血量 / 阶段", color = Gold.copy(alpha = 0.9f), fontSize = 11.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(top = 6.dp))
                    for (p in g.phases) Text("· $p", color = InkSub, fontSize = 12.sp, lineHeight = 18.sp)
                }
                if (g.tips.isNotEmpty()) {
                    Text("打法", color = Gold.copy(alpha = 0.9f), fontSize = 11.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(top = 6.dp))
                    for (t in g.tips) Text("· $t", color = InkSub, fontSize = 12.sp, lineHeight = 18.sp)
                }
                if (g.notes.isNotEmpty()) {
                    Text("坑 / 备注", color = Gold.copy(alpha = 0.9f), fontSize = 11.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(top = 6.dp))
                    for (n in g.notes) Text("· $n", color = InkDim, fontSize = 11.5.sp, lineHeight = 17.sp)
                }
            }
            Spacer(Modifier.height(28.dp))
        }
    }
}
