package com.vp2.guide.ui

import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.EquipDoc
import com.vp2.guide.data.EquipItem

private fun detailRuneTokens(rune: String): List<String> =
    rune.split("·", "　", " ").map { runeDisplayName(it) }.filter { it.isNotEmpty() }

private fun detailArmorCat(token: String): String? = when (runeDisplayName(token)) {
    "头" -> "head"
    "体" -> "body"
    "腕" -> "arm"
    "脚", "足" -> "leg"
    else -> null
}

/** 装备页第四个子页：按色与类目浏览符文，点进去看获取该符文的装备。 */
@Composable
fun RuneLibraryScreen(equip: EquipDoc, onRune: (color: String, token: String) -> Unit) {
    val tokens = listOf("斩", "穿", "殴", "体", "头", "腕", "脚", "发", "治", "强", "弱", "反", "炼", "创", "火", "冰", "雷", "土", "圣", "暗")
    val colors = listOf("赤", "青", "绿")
    LazyColumn(modifier = Modifier.fillMaxSize()) {
        item {
            Text(
                "按颜色与类目查看对应装备；技能页点符文会直达相应详情。",
                color = InkFaint, fontSize = 12.sp, lineHeight = 18.sp,
                modifier = Modifier.padding(start = 16.dp, end = 16.dp, top = 6.dp, bottom = 8.dp)
            )
        }
        for (color in colors) {
            item {
                SectionTitle("${color}色符文", "RUNES")
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    for (group in tokens.chunked(5)) {
                        Row(modifier = Modifier.fillMaxWidth()) {
                            for (token in group) {
                                Column(
                                    modifier = Modifier.weight(1f).heightIn(min = 64.dp).clickable {
                                        onRune(color, token)
                                    }.padding(vertical = 4.dp),
                                    horizontalAlignment = Alignment.CenterHorizontally
                                ) {
                                    RuneChip(token = token, contextColor = color, iconSize = 28.dp)
                                    Text(token, color = InkSub, fontSize = 12.sp)
                                }
                            }
                            repeat(5 - group.size) { Spacer(Modifier.weight(1f)) }
                        }
                    }
                }
            }
        }
        item { Spacer(Modifier.height(24.dp)) }
    }
}

/** 单个符文的详情页：保留原技能弹窗的匹配规则与装备信息，但支持逐层返回。 */
@Composable
fun RuneDetailScreen(
    color: String,
    token: String,
    equip: EquipDoc,
    onItem: (EquipItem) -> Unit,
    onBack: () -> Unit
) {
    val c = runeDisplayName(color)
    val t = runeDisplayName(token)
    val accessories = equip.items.filter {
        it.cat == "acc" && detailRuneTokens(it.rune).let { ts -> ts.size == 2 && ts[0] == c && ts[1] == t }
    }
    val armorCat = detailArmorCat(t)
    val armor = if (armorCat != null) {
        equip.items.filter { it.cat == armorCat && runeDisplayName(it.rune) == c }
    } else emptyList()
    val list = accessories + armor
    val accent = runeTokenColor(c)
    val title = if (accessories.isNotEmpty() || armorCat == null) {
        "「$c·$t」饰品 ${accessories.size} 件"
    } else {
        "「$c·$t」${shapeLabel(armorCat)} ${armor.size} 件"
    }

    Column(modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        BackBar("返回", onBack)
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                RuneChip(token = t, accent = accent, contextColor = c, iconSize = 36.dp)
                Spacer(Modifier.width(8.dp))
                Text(title, color = Gold, fontSize = 19.sp, fontWeight = FontWeight.Bold,
                    modifier = Modifier.weight(1f))
            }
            Text(
                if (armorCat != null && accessories.isEmpty()) {
                    "饰品没有这个类目的符文；「$t」由同色${shapeLabel(armorCat)}提供，可从下列装备中凑出"
                } else {
                    "按符文的颜色与类目匹配，点装备查看完整属性与入手途径"
                },
                color = InkFaint, fontSize = 12.sp, lineHeight = 18.sp,
                modifier = Modifier.padding(top = 4.dp, bottom = 8.dp)
            )
            if (list.isEmpty()) {
                EmptyState("没有找到对应装备")
            } else {
                for (e in list) {
                    ListCard(onClick = { onItem(e) }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            ShapeIcon(shape = e.shape, tint = accent, size = 36.dp)
                            Spacer(Modifier.width(10.dp))
                            Column(modifier = Modifier.weight(1f)) {
                                Text(e.cn, color = InkMain, fontSize = 16.sp, fontWeight = FontWeight.Bold)
                                Text("${shapeLabel(e.shape)}　${runeDisplayName(e.rune)}",
                                    color = InkFaint, fontSize = 12.sp)
                                if (e.stats.isNotEmpty()) {
                                    Text(e.stats, color = InkSub, fontSize = 13.sp, lineHeight = 19.sp,
                                        modifier = Modifier.padding(top = 4.dp))
                                }
                                if (e.eff.isNotEmpty() && e.eff != "—") {
                                    Text(e.eff, color = Gold.copy(alpha = 0.9f), fontSize = 12.sp,
                                        lineHeight = 18.sp, modifier = Modifier.padding(top = 3.dp))
                                }
                                if (e.get.isNotEmpty()) {
                                    Text(e.get, color = InkDim, fontSize = 12.sp, lineHeight = 18.sp,
                                        modifier = Modifier.padding(top = 3.dp))
                                }
                            }
                            DetailArrow()
                        }
                    }
                }
            }
            Spacer(Modifier.height(28.dp))
        }
    }
}
