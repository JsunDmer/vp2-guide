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
import com.vp2.guide.data.Einherjar
import com.vp2.guide.data.PartyMember
import com.vp2.guide.data.Repo
import com.vp2.guide.ui.Bg
import com.vp2.guide.ui.EinherjarDetailScreen
import com.vp2.guide.ui.DungeonScreen
import com.vp2.guide.ui.EquipScreen
import com.vp2.guide.ui.EinherjarListScreen
import com.vp2.guide.ui.GuideScreen
import com.vp2.guide.ui.PanelBg
import com.vp2.guide.ui.PartyDetailScreen
import com.vp2.guide.ui.SkillScreen
import com.vp2.guide.ui.StoneScreen
import com.vp2.guide.ui.PartyListScreen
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

private val TAB_LABELS = listOf("英灵", "主角团", "装备", "技能", "封印石", "迷宫", "指南")
private val TAB_BADGES = listOf("英", "主", "装", "技", "石", "迷", "指")

@Composable
private fun AppRoot() {
    val ctx = LocalContext.current
    var tab by remember { mutableStateOf(0) }
    var einDetail by remember { mutableStateOf<Einherjar?>(null) }
    var partyDetail by remember { mutableStateOf<PartyMember?>(null) }
    var guideTab by remember { mutableStateOf(0) }   // 0 战斗与连段 / 1 系统机制

    val einherjar = remember { Repo.einherjar(ctx) }
    val party = remember { Repo.party(ctx) }
    val rewards = remember { Repo.rewards(ctx) }
    val combat = remember { Repo.sections(ctx, "combat") }
    val system = remember { Repo.sections(ctx, "system") }
    val equipment = remember { Repo.equipment(ctx) }
    val skillDoc = remember { Repo.skills(ctx) }
    val stoneDoc = remember { Repo.sealstones(ctx) }
    val dungeonDoc = remember { Repo.dungeons(ctx) }

    BackHandler(enabled = einDetail != null || partyDetail != null) {
        einDetail = null
        partyDetail = null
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
                        },
                        icon = {
                            Text(
                                TAB_BADGES[i],
                                fontSize = 15.sp,
                                fontWeight = FontWeight.Bold
                            )
                        },
                        label = { Text(TAB_LABELS[i], fontSize = 9.5.sp) }
                    )
                }
            }
        }
    ) { padding ->
        Box(modifier = Modifier.padding(padding).fillMaxSize()) {
            val ed = einDetail
            val pd = partyDetail
            when {
                ed != null -> EinherjarDetailScreen(ed) { einDetail = null }
                pd != null -> PartyDetailScreen(pd) { partyDetail = null }
                tab == 0 -> EinherjarListScreen(einherjar) { einDetail = it }
                tab == 1 -> PartyListScreen(party, rewards) { partyDetail = it }
                tab == 2 -> EquipScreen(equipment)
                tab == 3 -> SkillScreen(skillDoc)
                tab == 4 -> StoneScreen(stoneDoc)
                tab == 5 -> DungeonScreen(dungeonDoc)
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
