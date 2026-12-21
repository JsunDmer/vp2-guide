package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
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
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.ItemEntry

/** 物品详情：点迷宫页的掉落品 / 宝箱，或敌人图鉴的掉落品进来。 */
@Composable
fun ItemDetailScreen(
    entry: ItemEntry,
    enemies: List<Enemy>,
    items: Map<String, ItemEntry>,
    onEnemy: (Enemy) -> Unit,
    onBack: () -> Unit
) {
    val tint = when (entry.kind) {
        "装备" -> runeColor(entry.rune)
        else -> Gold
    }
    // 反查：哪些敌人会掉它（LA 或普通掉落里提到了这个名字）
    val droppedBy = enemies.filter { e ->
        ItemLinker.mentioned(e.laCn, items).contains(entry.cn) ||
            ItemLinker.mentioned(e.dropCn, items).contains(entry.cn)
    }

    Column(modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        BackBar("返回", onBack)
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Surface(
                    shape = RoundedCornerShape(12.dp),
                    color = PanelBg.copy(alpha = 0.75f),
                    border = BorderStroke(1.dp, tint.copy(alpha = 0.45f))
                ) {
                    Box(modifier = Modifier.padding(8.dp)) {
                        ShapeIcon(shape = entry.shape, tint = tint, size = 52.dp)
                    }
                }
                Spacer(Modifier.width(12.dp))
                Column(modifier = Modifier.weight(1f)) {
                    Text(entry.cn, color = InkMain, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                    if (entry.jp.isNotEmpty()) {
                        Text(entry.jp, color = InkFaint, fontSize = 11.sp)
                    }
                    Row(modifier = Modifier.padding(top = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        Pill(shapeLabel(entry.shape), tint)
                        Spacer(Modifier.width(6.dp))
                        Pill(if (entry.kind == "装备") catName(entry.cat) else entry.cat, InkDim)
                        if (entry.kind == "装备" && entry.rune.isNotEmpty()) {
                            Spacer(Modifier.width(6.dp))
                            RuneRow(runes = entry.rune, accent = runeColor(entry.rune))
                        }
                    }
                }
            }

            if (entry.stats.isNotEmpty()) {
                SectionTitle("面板", "STATS")
                Text(entry.stats, color = InkSub, fontSize = 13.sp, lineHeight = 19.sp)
            }
            val hasEff = entry.eff.isNotBlank() && entry.eff != "—"
            if (hasEff) {
                SectionTitle("效果", "EFFECT")
                Text(entry.eff, color = Gold, fontSize = 13.sp, lineHeight = 19.sp)
            }
            if (entry.get.isNotEmpty()) {
                SectionTitle("入手途径", "HOW TO GET")
                Text(entry.get, color = InkSub, fontSize = 12.5.sp, lineHeight = 19.sp)
            }
            if (entry.kind != "装备" && !hasEff && entry.get.isEmpty()) {
                SectionTitle("说明", "NOTE")
                Text(
                    "消耗品 / 素材：没有单独的装备面板数据，用途以名称和掉落来源为准。",
                    color = InkDim, fontSize = 12.sp, lineHeight = 18.sp
                )
            }

            if (droppedBy.isNotEmpty()) {
                SectionTitle("掉落来源 · 敌人 ${droppedBy.size}", "DROPPED BY")
                droppedBy.forEach { e ->
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .clickable { onEnemy(e) }
                            .padding(vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Text(
                            e.nameCn,
                            color = if (e.la.isNotBlank()) Gold else InkMain,
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Medium,
                            modifier = Modifier.weight(1f)
                        )
                        Text(
                            e.dungeons.joinToString("／"),
                            color = InkFaint,
                            fontSize = 10.5.sp
                        )
                    }
                }
            }
            Spacer(Modifier.height(28.dp))
        }
    }
}

/** 装备分类键 → 中文名（与 equipment.json 的 cats 对应） */
private fun catName(key: String): String = when (key) {
    "sword" -> "剑"
    "great" -> "大剑"
    "bow" -> "弓"
    "staff" -> "杖"
    "spear" -> "枪"
    "knuckle" -> "拳套"
    "ether" -> "透器"
    "head" -> "头"
    "body" -> "体"
    "arm" -> "腕"
    "leg" -> "脚"
    "acc" -> "饰品"
    else -> key
}
