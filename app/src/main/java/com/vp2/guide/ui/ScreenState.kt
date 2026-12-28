package com.vp2.guide.ui

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

/**
 * 各列表页的筛选 / 搜索状态。
 *
 * 放在 MainActivity 里 remember 并由各页共享，这样切换底部 Tab 再回来时筛选条件不会丢
 * （原先状态写在 Screen 内部的 remember 里，Tab 切走组件离开组合就被销毁）。
 */
class EquipState {
    var query by mutableStateOf("")
    var cat by mutableStateOf("all")
    var shape by mutableStateOf("all")
    /** 饰品形态这组次级筛选默认折叠，点「形态筛选」才展开，省出列表高度 */
    var more by mutableStateOf(false)
    /** 只看可放决之技的武器 */
    var scOnly by mutableStateOf(false)
}

class SkillState {
    /** 0 技能列表 / 1 系统说明与 CP 上限（与封印石页的「图鉴 / 机制」同一套结构） */
    var view by mutableStateOf(0)
    var type by mutableStateOf("all")
}

class StoneState {
    /** 0 图鉴 / 1 机制 */
    var view by mutableStateOf(0)
    var origin by mutableStateOf("all")
    var query by mutableStateOf("")
    /** 原产地 Chip 有 14 个，默认只显示前几个，其余折叠 */
    var more by mutableStateOf(false)
}

class DungeonListState {
    var ch by mutableStateOf(-1)
    /** all / dg（迷宫）/ town（城镇）/ sg（隐藏迷宫） */
    var kind by mutableStateOf("all")
    var query by mutableStateOf("")
}

class EnemyState {
    var elem by mutableStateOf("")
    var laOnly by mutableStateOf(false)
    var query by mutableStateOf("")
}

class EinherjarState {
    var query by mutableStateOf("")
    var cls by mutableStateOf("全部")
}

class MoveState {
    var query by mutableStateOf("")
    var mode by mutableStateOf(0)
    var who by mutableStateOf("全部")
    var cls by mutableStateOf("轻战士")
    var whoE by mutableStateOf("全部")
}

class CharSkillState {
    var query by mutableStateOf("")
    /** all / ein（英灵）/ party（主角团） */
    var who by mutableStateOf("all")
}

class MagicState {
    var query by mutableStateOf("")
    /** 0 菜单魔法 / 1 大魔法 */
    var mode by mutableStateOf(0)
}

class RoleState {
    val ein = EinherjarState()
    val move = MoveState()
    val charSkill = CharSkillState()
    val magic = MagicState()
}
