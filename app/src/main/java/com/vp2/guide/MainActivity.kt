package com.vp2.guide

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.List
import androidx.compose.material.icons.filled.Build
import androidx.compose.material.icons.filled.Person
import androidx.compose.material.icons.filled.Place
import androidx.compose.material.icons.filled.Star
import androidx.compose.material3.Icon
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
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
import com.vp2.guide.ui.DungeonListState
import com.vp2.guide.ui.DungeonRunes
import com.vp2.guide.ui.DungeonScreen
import com.vp2.guide.ui.EinherjarDetailScreen
import com.vp2.guide.ui.EnemyDetailScreen
import com.vp2.guide.ui.EnemyState
import com.vp2.guide.ui.EnemyScreen
import com.vp2.guide.ui.EquipState
import com.vp2.guide.ui.GearScreen
import com.vp2.guide.ui.GuideScreen
import com.vp2.guide.ui.ItemDetailScreen
import com.vp2.guide.ui.MerchantShopScreen
import com.vp2.guide.ui.PanelBg
import com.vp2.guide.ui.PartyDetailScreen
import com.vp2.guide.ui.RoleState
import com.vp2.guide.ui.RoleScreen
import com.vp2.guide.ui.RuneDetailScreen
import com.vp2.guide.ui.SkillState
import com.vp2.guide.ui.StoneDetailScreen
import com.vp2.guide.ui.StoneState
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

// 封印石并入「装备」页的第三个子 Tab，底部导航从 6 个收敛为 5 个
private val TAB_LABELS = listOf("角色", "装备", "迷宫", "敌人", "指南")
private val TAB_ICONS = listOf(
    Icons.Default.Person,
    Icons.Default.Build,
    Icons.Default.Place,
    Icons.Default.Star,
    Icons.AutoMirrored.Filled.List
)

/** 详情页栈里的一层：迷宫（按中文名）、物品（按中文名）或敌人（按中文名） */
private sealed class Crumb {
    data class Dun(val cn: String) : Crumb()
    data class Item(val cn: String) : Crumb()
    /** 敌人中文名会重复，详情栈必须用唯一的日文原名定位，避免跳成同名的另一只。 */
    data class Mob(val name: String) : Crumb()
    data class Stone(val cn: String) : Crumb()
    data class Rune(val color: String, val token: String) : Crumb()
    data class ShopPage(val name: String) : Crumb()
}

@Composable
private fun AppRoot() {
    val ctx = LocalContext.current
    var tab by remember { mutableStateOf(0) }
    var einDetail by remember { mutableStateOf<Einherjar?>(null) }
    var partyDetail by remember { mutableStateOf<PartyMember?>(null) }
    var guideTab by remember { mutableStateOf(0) }   // 0 战斗与连段 / 1 系统机制
    var roleTab by remember { mutableStateOf(0) }    // 0 英灵 / 1 主角团 / 2 招式
    var gearTab by remember { mutableStateOf(0) }    // 0 装备 / 1 技能 / 2 封印石 / 3 符文
    // 各列表页的搜索与筛选状态放在这里，切 Tab 再回来时不会丢
    val roleState = remember { RoleState() }
    val equipState = remember { EquipState() }
    val skillState = remember { SkillState() }
    val stoneState = remember { StoneState() }
    val dungeonState = remember { DungeonListState() }
    val enemyState = remember { EnemyState() }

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
    // 按流程顺序计算每个迷宫的符文（包含该迷宫新增符文）
    val runesByDungeon = remember(dungeonDoc, itemMap) {
        DungeonRunes.compute(dungeonDoc.dungeons, itemMap)
    }
    val enemyByName = remember(enemyDoc) { enemyDoc.enemies.associateBy { it.name } }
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
        if (enemyByName[e.name] != null) crumbs = crumbs + Crumb.Mob(e.name)
    }
    val stoneByCn = remember(stoneDoc) { stoneDoc.stones.associateBy { it.cn } }
    fun openStone(cn: String) {
        if (stoneByCn[cn] != null) crumbs = crumbs + Crumb.Stone(cn)
    }
    fun openRune(color: String, token: String) {
        crumbs = crumbs + Crumb.Rune(color, token)
    }
    // 行商人货单在多个城镇重复，合并成一份；列出出现过的城镇
    val merchantTowns = remember(dungeonDoc) {
        dungeonDoc.dungeons.filter { d -> d.shops.any { it.name == "行商人" } }.map { it.cn }
    }
    val merchantShop = remember(dungeonDoc) {
        dungeonDoc.dungeons.flatMap { it.shops }.firstOrNull { it.name == "行商人" }
    }
    fun openShop(name: String) {
        if (name == "行商人" && merchantShop != null) crumbs = crumbs + Crumb.ShopPage(name)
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
                            Icon(
                                imageVector = TAB_ICONS[i],
                                contentDescription = TAB_LABELS[i]
                            )
                        },
                        label = { Text(TAB_LABELS[i], fontSize = 12.sp, maxLines = 1) },
                        colors = NavigationBarItemDefaults.colors(
                            selectedIconColor = Color(0xFF1A1408),
                            selectedTextColor = com.vp2.guide.ui.Gold,
                            unselectedIconColor = com.vp2.guide.ui.InkDim,
                            unselectedTextColor = com.vp2.guide.ui.InkDim,
                            indicatorColor = com.vp2.guide.ui.Gold
                        )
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
            val topStone = (top as? Crumb.Stone)?.let { stoneByCn[it.cn] }
            val topShop = (top as? Crumb.ShopPage)?.takeIf { it.name == "行商人" }?.let { merchantShop }
            when {
                ed != null -> EinherjarDetailScreen(ed) { einDetail = null }
                pd != null -> PartyDetailScreen(pd) { partyDetail = null }
                topDun != null -> DungeonDetailScreen(
                    d = topDun, items = itemMap, enemies = enemyByName,
                    onEnemy = { openEnemy(it) },
                    onItem = { openItem(it.cn) },
                    onStone = { openStone(it) },
                    onShop = { openShop(it) },
                    merchantTowns = merchantTowns,
                    onBack = { goBack() }
                )
                topShop != null -> MerchantShopScreen(
                    shop = topShop, towns = merchantTowns, items = itemMap,
                    onItem = { openItem(it.cn) }, onBack = { goBack() }
                )
                topStone != null -> StoneDetailScreen(topStone) { goBack() }
                top is Crumb.Rune -> RuneDetailScreen(
                    color = top.color, token = top.token, equip = equipment,
                    onItem = { openItem(it.cn) }, onBack = { goBack() }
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
                    onSelectParty = { partyDetail = it },
                    state = roleState
                )
                tab == 1 -> GearScreen(
                    equip = equipment,
                    skills = skillDoc,
                    stones = stoneDoc,
                    tab = gearTab,
                    onTab = { gearTab = it },
                    onItem = { openItem(it.cn) },
                    onRune = { color, token -> openRune(color, token) },
                    enemies = enemyDoc.enemies,
                    onEnemy = { openEnemy(it) },
                    equipState = equipState,
                    skillState = skillState,
                    stoneState = stoneState
                )
                tab == 2 -> DungeonScreen(
                    doc = dungeonDoc,
                    onDungeon = { openDungeon(it) },
                    state = dungeonState,
                    runesByDungeon = runesByDungeon
                )
                tab == 3 -> EnemyScreen(
                    doc = enemyDoc, items = itemMap,
                    onItem = { openItem(it.cn) },
                    onEnemy = { openEnemy(it) },
                    state = enemyState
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
