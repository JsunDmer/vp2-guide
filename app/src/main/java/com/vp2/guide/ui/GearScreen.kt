package com.vp2.guide.ui

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.vp2.guide.data.EquipDoc
import com.vp2.guide.data.EquipItem
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.SkillDoc
import com.vp2.guide.data.StoneDoc

/** 装备与技能：两者的符文组合本来就是同一套系统，合到一个 Tab 内部切换 */
@Composable
fun GearScreen(
    equip: EquipDoc,
    skills: SkillDoc,
    stones: StoneDoc,
    tab: Int,
    onTab: (Int) -> Unit,
    onItem: (EquipItem) -> Unit = {},
    enemies: List<Enemy> = emptyList(),
    onEnemy: (Enemy) -> Unit = {},
    equipState: EquipState = remember { EquipState() },
    skillState: SkillState = remember { SkillState() },
    stoneState: StoneState = remember { StoneState() }
) {
    Column(modifier = Modifier.fillMaxWidth()) {
        ScreenHeader("装备", "EQUIPMENT · ${equip.items.size} 件 / 技能 ${skills.skills.size} / 封印石 ${stones.stones.size}")
        Row(modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 2.dp)) {
            Chip(text = "装备 ${equip.items.size}", selected = tab == 0) { onTab(0) }
            Chip(text = "技能 ${skills.skills.size}", selected = tab == 1) { onTab(1) }
            Chip(text = "封印石 ${stones.stones.size}", selected = tab == 2) { onTab(2) }
        }
        Box(modifier = Modifier.weight(1f)) {
            when (tab) {
                0 -> EquipScreen(equip, embedded = true, state = equipState, enemies = enemies, onEnemy = onEnemy)
                1 -> SkillScreen(skills, equip = equip, embedded = true, state = skillState, onItem = onItem)
                else -> StoneScreen(stones, embedded = true, state = stoneState)
            }
        }
    }
}
