package com.vp2.guide

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.vp2.guide.data.Dungeon
import com.vp2.guide.data.Einherjar
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.ItemEntry
import com.vp2.guide.data.PartyMember
import com.vp2.guide.data.Repo
import com.vp2.guide.ui.Bg
import com.vp2.guide.ui.DungeonDetailScreen
import com.vp2.guide.ui.DungeonScreen
import com.vp2.guide.ui.EinherjarDetailScreen
import com.vp2.guide.ui.EnemyDetailScreen
import com.vp2.guide.ui.EnemyScreen
import com.vp2.guide.ui.GearScreen
import com.vp2.guide.ui.GuideScreen
import com.vp2.guide.ui.ItemDetailScreen
import com.vp2.guide.ui.PanelBg
import com.vp2.guide.ui.PartyDetailScreen
import com.vp2.guide.ui.RoleScreen
import com.vp2.guide.ui.StoneScreen
import com.vp2.guide.ui.Vp2Theme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            Vp2Theme {
                AppRoot()
            }
        }
    }
}

private val TAB_LABELS = listOf("角色", "装备", "封印石", "迷宫", "敌人", "指南")
private val TAB_BADGES = listOf("角", "装", "石", "迷", "敌", "指")

/** 详情页栈里的一层：迷宫（按中文名）、物品（按中文名）或敌人（按中文名） */
private sealed class Crumb {
    data class Dun(val cn: String) : Crumb()
    data class Item(val cn: String) : Crumb()
    data class Mob(val name: String) : Crumb()
}

@Composable
private fun AppRoot() {
    val ctx = LocalContext.current
    var tab by remember { mutableStateOf(0) }
    var einDetail by remember { mutableStateOf<Einherjar?>(null) }
    var partyDetail by remember { mutableStateOf<PartyMember?>(null) }
    var guideTab by remember { mutableStateOf(0) }   // 0 战斗与连段 / 1 系统机制
    var roleTab by remember { mutableStateOf(0) }    // 0 英灵 / 1 主角团 / 2 招式
    var gearTab by remember { mutableStateOf(0) }    // 0 装备 / 1 技能

    val einherjar = remember { Repo.einherjar(ctx) }
    val party = remember { Repo.party(ctx) }
    val combat = remember { Repo.sections(ctx, "combat") }
    val system = remember { Repo.sections(ctx, "system") }
    val equipment = remember { Repo.equipment(ctx) }
    val skillDoc = remember { Repo.skills(ctx) }
    val stoneDoc = remember { Repo.sealstones(ctx) }
    val dungeonDoc = remember { Repo.dungeons(ctx) }
    val enemyDoc = remember { Repo.enemyDex(ctx) }
    val itemList = remember { Repo.items(ctx) }
    val itemMap = remember(itemList) { itemList.associateBy { it.cn } }
    val enemyByName = remember(enemyDoc) { enemyDoc.enemies.associateBy { it.nameCn } }
    val dungeonByCn = remember(dungeonDoc) { dungeonDoc.dungeons.associateBy { it.cn } }
    val allBossGuides = remember(dungeonDoc) { dungeonDoc.dungeons.flatMap { it.bossGuide } }
    // 迷宫 / 敌人页的点击详情：物品详情与敌人详情可互相跳转，栈为空时回到标签页
    var crumbs by remember { mutableStateOf<List<Crumb>>(emptyList()) }

    fun openDungeon(d: Dungeon) {
        if (dungeonByCn[d.cn] != null) crumbs = crumbs + Crumb.Dun(d.cn)
    }
    fun openItem(cn: String) {
        if (itemMap[cn] != null) crumbs = crumbs + Crumb.Item(cn)
    }
    fun openEnemy(e: Enemy) {
        if (enemyByName[e.nameCn] != null) crumbs = crumbs + Crumb.Mob(e.nameCn)
    }
    fun goBack() {
        crumbs = crumbs.dropLast(1)
    }

    BackHandler(enabled = einDetail != null || partyDetail != null || crumbs.isNotEmpty()) {
        when {
            crumbs.isNotEmpty() -> goBack()
            else -> {
                einDetail = null
                partyDetail = null
            }
        }
    }

    Scaffold(
        containerColor = Bg,
        bottomBar = {
            NavigationBar(containerColor = PanelBg, tonalElevation = 0.dp) {
                for (i in TAB_LABELS.indices) {
                    NavigationBarItem(
                        selected = tab == i,
                        onClick = {
                            tab = i
                            einDetail = null
                            partyDetail = null
                            crumbs = emptyList()
                        },
                        icon = {
                            Text(
                                TAB_BADGES[i],
                                fontSize = 15.sp,
                                fontWeight = FontWeight.Bold
                            )
                        },
                        label = { Text(TAB_LABELS[i], fontSize = 10.sp, maxLines = 1) }
                    )
                }
            }
        }
    ) { padding ->
        Box(modifier = Modifier.padding(padding).fillMaxSize()) {
            val ed = einDetail
            val pd = partyDetail
            val top = crumbs.lastOrNull()
            val topDun = (top as? Crumb.Dun)?.let { dungeonByCn[it.cn] }
            val topItem = (top as? Crumb.Item)?.let { itemMap[it.cn] }
            val topMob = (top as? Crumb.Mob)?.let { enemyByName[it.name] }
            when {
                ed != null -> EinherjarDetailScreen(ed) { einDetail = null }
                pd != null -> PartyDetailScreen(pd) { partyDetail = null }
                topDun != null -> DungeonDetailScreen(
                    d = topDun, items = itemMap, enemies = enemyByName,
                    onEnemy = { openEnemy(it) },
                    onItem = { openItem(it.cn) },
                    onBack = { goBack() }
                )
                topItem != null -> ItemDetailScreen(
                    entry = topItem, enemies = enemyDoc.enemies, items = itemMap,
                    onEnemy = { openEnemy(it) },
                    onBack = { goBack() }
                )
                topMob != null -> EnemyDetailScreen(
                    e = topMob, items = itemMap, bosses = allBossGuides,
                    onItem = { openItem(it.cn) },
                    onBack = { goBack() }
                )
                tab == 0 -> RoleScreen(
                    tab = roleTab,
                    onTab = { roleTab = it },
                    einherjar = einherjar,
                    party = party,
                    onSelectEin = { einDetail = it },
                    onSelectParty = { partyDetail = it }
                )
                tab == 1 -> GearScreen(
                    equip = equipment,
                    skills = skillDoc,
                    tab = gearTab,
                    onTab = { gearTab = it },
                    onItem = { openItem(it.cn) }
                )
                tab == 2 -> StoneScreen(stoneDoc)
                tab == 3 -> DungeonScreen(
                    doc = dungeonDoc,
                    onDungeon = { openDungeon(it) }
                )
                tab == 4 -> EnemyScreen(
                    doc = enemyDoc, items = itemMap,
                    onItem = { openItem(it.cn) }
                )
                else -> GuideScreen(
                    title = if (guideTab == 0) "战斗与连段" else "系统机制",
                    sub = if (guideTab == 0) "COMBAT & COMBO" else "SYSTEM",
                    sections = if (guideTab == 0) combat else system,
                    tabs = listOf("战斗与连段", "系统机制"),
                    tabIndex = guideTab,
                    onTab = { guideTab = it }
                )
            }
        }
    }
}
