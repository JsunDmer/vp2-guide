package com.vp2.guide.ui

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.vp2.guide.data.EquipDoc
import com.vp2.guide.data.EquipItem
import com.vp2.guide.data.SkillDoc

/** 装备与技能：两者的符文组合本来就是同一套系统，合到一个 Tab 内部切换 */
@Composable
fun GearScreen(
    equip: EquipDoc,
    skills: SkillDoc,
    tab: Int,
    onTab: (Int) -> Unit,
    onItem: (EquipItem) -> Unit = {}
) {
    Column(modifier = Modifier.fillMaxWidth()) {
        Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, top = 2.dp)) {
            Chip(text = "装备 ${equip.items.size}", selected = tab == 0) { onTab(0) }
            Chip(text = "技能 ${skills.skills.size}", selected = tab == 1) { onTab(1) }
        }
        Box(modifier = Modifier.weight(1f)) {
            if (tab == 0) EquipScreen(equip, embedded = true)
            else SkillScreen(skills, equip = equip, embedded = true, onItem = onItem)
        }
    }
}
