package com.vp2.guide.ui

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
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
    onRune: (color: String, token: String) -> Unit = { _, _ -> },
    enemies: List<Enemy> = emptyList(),
    onEnemy: (Enemy) -> Unit = {},
    equipState: EquipState = remember { EquipState() },
    skillState: SkillState = remember { SkillState() },
    stoneState: StoneState = remember { StoneState() }
) {
    Column(modifier = Modifier.fillMaxWidth()) {
        ScreenHeader("装备", "装备、技能与封印石的符文资料")
        SectionTabs(
            labels = listOf("装备 ${equip.items.size}", "技能 ${skills.skills.size}", "封印石 ${stones.stones.size}", "符文"),
            selected = tab.coerceIn(0, 3),
            onSelect = onTab
        )
        Box(modifier = Modifier.weight(1f)) {
            when (tab) {
                0 -> EquipScreen(equip, embedded = true, state = equipState, enemies = enemies, onEnemy = onEnemy, onItem = onItem)
                1 -> SkillScreen(skills, equip = equip, embedded = true, state = skillState, onRune = onRune)
                2 -> StoneScreen(stones, embedded = true, state = stoneState)
                else -> RuneLibraryScreen(equip, onRune)
            }
        }
    }
}
