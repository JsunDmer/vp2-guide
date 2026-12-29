package com.vp2.guide.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.launch
import com.vp2.guide.data.BossGuide
import com.vp2.guide.data.Dungeon
import com.vp2.guide.data.DungeonDoc
import com.vp2.guide.data.DungeonEnemy
import com.vp2.guide.data.Enemy
import com.vp2.guide.data.ItemEntry
import com.vp2.guide.data.Shop
import com.vp2.guide.data.ShopGood
import com.vp2.guide.data.ShopRecipe

/** 章节配色：越往后越冷，炽天使之门用红 */
private fun chapterColor(ch: Int): Color = when (ch) {
    1 -> Color(0xFFA9E08A)
    2 -> Color(0xFF8FD0FF)
    3 -> Color(0xFFC7A6FF)
    4 -> Color(0xFFFFD479)
    5 -> Color(0xFFFF9FB0)
    6 -> Color(0xFF6FE3D2)
    else -> Color(0xFFFF8F6B)
}

private fun kindLabel(kind: String): String = when (kind) {
    "town" -> "城镇"
    "sg" -> "隐藏迷宫"
    else -> "迷宫"
}

/** 折叠时的摘要：Boss / 宝箱 N / 敌人 N / 封印石 N / 战魂 N */
private fun summaryBits(d: Dungeon): List<String> {
    val bits = ArrayList<String>(5)
    if (d.boss.isNotBlank() && d.boss != "-") bits.add("Boss " + d.boss.substringBefore("（"))
    if (d.chests.isNotEmpty()) bits.add("宝箱 ${d.chests.size}")
    if (d.enemies.isNotEmpty()) bits.add("敌人 ${d.enemies.size}")
    if (d.stones.isNotEmpty()) bits.add("封印石 ${d.stones.size}")
    if (d.einherjar.isNotEmpty()) bits.add("战魂 ${d.einherjar.size}")
    return bits
}

/** 迷宫列表：点卡片进入迷宫详情页（不开下拉手风琴） */
@Composable
fun DungeonScreen(
    doc: DungeonDoc,
    onDungeon: (Dungeon) -> Unit = {},
    state: DungeonListState = remember { DungeonListState() },
    runesByDungeon: Map<String, DungeonRunes.RuneInfo> = emptyMap()
) {
    val chFilter = state.ch                            // -1 = 全部
    val kind = state.kind                              // all / dg / town / sg
    val query = state.query

    val kindShown = doc.dungeons.filter { d -> kind == "all" || d.kind == kind }
    val shown = kindShown.filter { d ->
        (chFilter == -1 || d.ch == chFilter) && (
            query.isBlank() ||
                d.cn.contains(query) || d.jp.contains(query) ||
                d.boss.contains(query) ||
                d.chests.any { it.contains(query) } ||
                // 宝箱的中文也要能搜到（如「护身符」「贤者的经验」）
                d.chestsCn.any { it.contains(query) } ||
                d.enemies.any {
                    it.name.contains(query) || it.nameCn.contains(query) ||
                        it.drop.contains(query) || it.dropCn.contains(query) ||
                        it.la.contains(query) || it.laCn.contains(query)
                } ||
                d.stones.any { it.cn.contains(query) } ||
                d.einherjar.any { it.cn.contains(query) } ||
                d.tips.any { it.contains(query) }
            )
    }

    // 顶部吸顶：标题、搜索、类型与章节筛选固定在列表上方，滚动中也能随时改条件
    Column(modifier = Modifier.fillMaxSize()) {
        ScreenHeader("迷宫清单", "DUNGEON ${doc.dungeons.count { it.kind == "dg" }} · TOWN ${doc.dungeons.count { it.kind == "town" }}")

        SearchField(query, { state.query = it }, "搜地点 / Boss / 宝箱 / 敌人 / 英灵")

        // 类型筛选：城镇 / 迷宫 / 隐藏迷宫 分开列
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, end = 16.dp, top = 6.dp, bottom = 2.dp)
        ) {
            Chip(text = "全部 ${doc.dungeons.size}", selected = kind == "all") { state.kind = "all" }
            Chip(text = "城镇 ${doc.dungeons.count { it.kind == "town" }}", selected = kind == "town") { state.kind = "town" }
            Chip(text = "迷宫 ${doc.dungeons.count { it.kind == "dg" }}", selected = kind == "dg") { state.kind = "dg" }
            val sgAll = doc.dungeons.count { it.kind == "sg" }
            if (sgAll > 0) {
                Chip(text = "隐藏迷宫 $sgAll", selected = kind == "sg") { state.kind = "sg" }
            }
        }

        // 章节筛选（按当前类型计数）
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState())
                .padding(start = 16.dp, end = 16.dp, top = 2.dp, bottom = 4.dp)
        ) {
            Chip(text = "全部章节", selected = chFilter == -1) { state.ch = -1 }
            for (i in 1..6) {
                val n = kindShown.count { it.ch == i }
                if (n == 0) continue
                Chip(text = "第${i}章 ($n)", selected = chFilter == i) { state.ch = i }
            }
            val sg = kindShown.count { it.ch == 0 }
            if (sg > 0) Chip(text = "炽天使之门 ($sg)", selected = chFilter == 0) { state.ch = 0 }
        }

        Text(
            text = "共 ${shown.size} 处地点 · 点卡片进入详情",
            color = InkFaint,
            fontSize = 12.sp,
            modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 4.dp)
        )

        LazyColumn(modifier = Modifier.weight(1f).fillMaxWidth()) {
            if (shown.isEmpty()) item { EmptyState("没有符合条件的迷宫") }
            if (kind == "all") {
                // 「全部」时按 城镇 / 迷宫 / 隐藏迷宫 分段，一眼分清
                val groups = listOf(
                    "town" to "城镇",
                    "dg" to "迷宫",
                    "sg" to "隐藏迷宫"
                )
                for ((k, label) in groups) {
                    val itemsIn = shown.filter { it.kind == k }
                    if (itemsIn.isEmpty()) continue
                    item(key = "h_" + k) {
                        Text(
                            text = "$label · ${itemsIn.size}",
                            color = Gold.copy(alpha = 0.9f),
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Bold,
                            modifier = Modifier.padding(start = 16.dp, top = 10.dp, bottom = 2.dp)
                        )
                    }
                    items(itemsIn, key = { it.cn }) { d ->
                        DungeonCard(d, runesByDungeon) { onDungeon(d) }
                    }
                }
            } else {
                items(shown, key = { it.cn }) { d ->
                    DungeonCard(d, runesByDungeon) { onDungeon(d) }
                }
            }
            item { Spacer(modifier = Modifier.height(24.dp)) }
        }
    }
}

@Composable
private fun DungeonCard(d: Dungeon, runesByDungeon: Map<String, DungeonRunes.RuneInfo>, onOpen: () -> Unit) {
    val accent = chapterColor(d.ch)
    val runeInfo = runesByDungeon[d.cn]
    ListCard(onClick = onOpen) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Pill(text = if (d.ch == 0) "SG" else "CH${d.ch}", color = accent)
            Spacer(modifier = Modifier.width(8.dp))
            Text(d.cn, style = MaterialTheme.typography.titleMedium, modifier = Modifier.weight(1f))
            DetailArrow()
        }
        // 只显示中文；「城镇 / 隐藏迷宫」「有商店」标签保留
        val tags = ArrayList<String>(2)
        if (d.kind != "dg") tags.add(kindLabel(d.kind))
        if (d.shop) tags.add("有商店")
        if (tags.isNotEmpty()) {
            Text(tags.joinToString(" · "), color = InkDim, fontSize = 12.sp, modifier = Modifier.padding(top = 4.dp))
        }
        // 新增符文
        if (runeInfo != null && runeInfo.new.isNotEmpty()) {
            Row(
                modifier = Modifier.padding(top = 6.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                val sorted = runeInfo.new.sorted()
                sorted.forEachIndexed { idx, r ->
                    if (idx > 0) Spacer(Modifier.width(2.dp))
                    // r 是 "赤·斩" 格式，拆成颜色+类别分别传给 RuneChip
                    val parts = r.split("·")
                    if (parts.size == 2) {
                        RuneChip(parts[1], accent = accent, iconSize = 18.dp, contextColor = parts[0])
                    } else {
                        RuneChip(r, accent = accent, iconSize = 18.dp)
                    }
                }
            }
        }
        val bits = summaryBits(d)
        if (bits.isNotEmpty()) {
            Text(bits.joinToString(" · "), color = InkSub, fontSize = 13.sp, lineHeight = 20.sp, modifier = Modifier.padding(top = 6.dp))
        }
    }
}

/** 迷宫详情页：点列表卡片进来；里面的敌人 / 掉落品 / 宝箱物品可继续点进详情，返回会回到这里 */
@Composable
fun DungeonDetailScreen(
    d: Dungeon,
    items: Map<String, ItemEntry>,
    enemies: Map<String, Enemy>,
    onEnemy: (Enemy) -> Unit,
    onItem: (ItemEntry) -> Unit,
    onStone: (String) -> Unit = {},
    onShop: (String) -> Unit = {},
    merchantTowns: List<String> = emptyList(),
    onBack: () -> Unit
) {
    val accent = chapterColor(d.ch)
    // 分段导航：各段默认全部展开，点顶部 Chip 滚到对应锚点，长页面不用来回翻
    val sections = buildList {
        if (d.boss.isNotBlank() && d.boss != "-" || d.bossGuide.isNotEmpty()) add("Boss" to 0)
        if (d.tips.isNotEmpty()) add("攻略" to 1)
        if (d.shops.isNotEmpty()) add("商店" to 2)
        if (d.chests.isNotEmpty()) add("宝箱" to 3)
        if (d.enemies.isNotEmpty()) add("敌人" to 4)
        if (d.stones.isNotEmpty()) add("封印石" to 5)
        if (d.einherjar.isNotEmpty()) add("战魂" to 6)
    }
    val scroll = rememberScrollState()
    val scope = androidx.compose.runtime.rememberCoroutineScope()
    val density = androidx.compose.ui.platform.LocalDensity.current
    // 各段在滚动内容里的估算 Y 坐标：按内容量累计，锚点不需要像素级精确，能滚到附近即可
    fun sectionOffset(key: Int): Int {
        val bossH = if (d.boss.isNotBlank() && d.boss != "-") 60 else 0
        val bossGuideH = d.bossGuide.size * 220
        val tipsH = d.tips.size * 34
        val shopH = d.shops.sumOf { sh ->
            90 + sh.goods.size * 28 + sh.recipes.sumOf { 34 + it.mats.size * 18 }
        }
        val chestH = d.chests.size * 28
        val enemyH = d.enemies.sumOf { 52 + (if (it.la.isNotBlank()) 20 else 0) + (if (it.drop.isNotBlank()) 20 else 0) }
        val stoneH = d.stones.size * 30
        val base = 190
        var y = base
        fun add(h: Int) { y += h }
        return when (key) {
            0 -> base
            1 -> { add(40 + bossH + bossGuideH); y }
            2 -> { add(40 + bossH + bossGuideH + 40 + tipsH); y }
            3 -> { add(40 + bossH + bossGuideH + 40 + tipsH + 40 + shopH); y }
            4 -> { add(40 + bossH + bossGuideH + 40 + tipsH + 40 + shopH + 40 + chestH); y }
            5 -> { add(40 + bossH + bossGuideH + 40 + tipsH + 40 + shopH + 40 + chestH + 40 + enemyH); y }
            else -> { add(40 + bossH + bossGuideH + 40 + tipsH + 40 + shopH + 40 + chestH + 40 + enemyH + 40 + stoneH); y }
        }
    }
    Column(modifier = Modifier.fillMaxSize()) {
        BackBar("返回迷宫清单", onBack)
        if (sections.isNotEmpty()) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .horizontalScroll(rememberScrollState())
                    .padding(start = 16.dp, end = 16.dp, bottom = 4.dp)
            ) {
                for ((name, key) in sections) {
                    Chip(text = name, selected = false) {
                        val px = with(density) { sectionOffset(key).dp.roundToPx() }
                        // 滚动位置超出内容时会自动停在底部
                        scope.launch { scroll.animateScrollTo(px) }
                    }
                }
            }
        }
        Column(
            modifier = Modifier
                .weight(1f)
                .verticalScroll(scroll)
                .padding(horizontal = 16.dp)
        ) {
            // 标题：章节 Pill + 地点名
            Row(verticalAlignment = Alignment.CenterVertically) {
                Pill(text = if (d.ch == 0) "SG" else "CH${d.ch}", color = accent)
                Spacer(Modifier.width(8.dp))
                Text(d.cn, color = InkMain, fontSize = 21.sp, fontWeight = FontWeight.Bold)
            }
            val tags = ArrayList<String>(2)
            if (d.kind != "dg") tags.add(kindLabel(d.kind))
            if (d.shop) tags.add("有商店")
            if (tags.isNotEmpty()) {
                Text(
                    text = tags.joinToString(" · "),
                    color = InkDim,
                    fontSize = 12.sp,
                    modifier = Modifier.padding(top = 3.dp)
                )
            }
            val bits = summaryBits(d)
            if (bits.isNotEmpty()) {
                Text(
                    text = bits.joinToString("　"),
                    color = InkFaint,
                    fontSize = 12.sp,
                    modifier = Modifier.padding(top = 2.dp)
                )
            }

            if (d.boss.isNotBlank() && d.boss != "-" || d.bossGuide.isNotEmpty()) {
                SectionTitle("Boss", "BOSS")
                if (d.boss.isNotBlank() && d.boss != "-") BossRow(d.boss, enemies, onEnemy)
                // Boss 打法手册（来自 BOSSES.md）：每场一张卡，中文，日文原名不显示
                for (g in d.bossGuide) BossGuideCard(g, accent, enemies, onEnemy)
            }

            if (d.tips.isNotEmpty()) {
                SectionTitle("攻略要点", "NOTES")
                for (t in d.tips) BulletLine(t, accent)
            }

            if (d.shops.isNotEmpty()) {
                SectionTitle("商店", "SHOP")
                for (sh in d.shops) {
                    // 行商人货单在柯里安托鲁村 / 维尔诺亚完全相同：城镇里只放入口，点开看独立商店页
                    if (sh.name == "行商人") {
                        MerchantLinkRow(sh, merchantTowns, accent) { onShop(sh.name) }
                    } else {
                        ShopCard(sh, accent, items, onItem)
                    }
                }
            }

            if (d.chests.isNotEmpty()) {
                SectionTitle("关键宝箱 / 道具", "ITEMS")
                // 「…」开头的是取宝箱走法，不是物品清单；列表只保留道具名与机关说明。
                for (c in d.chestsCn.filter { !it.trimStart().startsWith("…") }) {
                    Row(modifier = Modifier.fillMaxWidth().padding(vertical = 2.dp)) {
                        Text("·", color = accent.copy(alpha = 0.8f), fontSize = 13.sp, modifier = Modifier.width(10.dp))
                        LinkedItemText(
                            text = c, items = items, color = InkSub,
                            fontSize = 13.sp, lineHeight = 18.sp, onItem = onItem
                        )
                    }
                }
            }

            if (d.enemies.isNotEmpty()) {
                SectionTitle("主要敌人", "ENEMY")
                Text(
                    "掉落配色：赤 / 青 / 绿 / 无色 ＝符文色，金色＝消耗品 / 素材，⚔ 粗体＝武器",
                    color = InkFaint,
                    fontSize = 12.sp,
                    lineHeight = 18.sp,
                    modifier = Modifier.padding(bottom = 4.dp)
                )
                for (e in d.enemies) EnemyRow(e, accent, items, enemies, onEnemy, onItem)
            }

            if (d.stones.isNotEmpty()) {
                SectionTitle("本迷宫封印石", "SEALSTONE")
                for (s in d.stones) {
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .clickable { onStone(s.cn) }
                            .padding(vertical = 8.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        // 只显示中文名；日文原名不显示（封印石页也以中文为主）；点名字进封印石详情
                        Text(
                            text = s.cn,
                            color = Gold,
                            fontSize = 13.sp,
                            textDecoration = TextDecoration.Underline,
                            modifier = Modifier.weight(1f)
                        )
                        Text("COST ${s.cost}", color = Gold.copy(alpha = 0.8f), fontSize = 12.sp)
                        Spacer(Modifier.width(4.dp))
                        DetailArrow()
                    }
                }
            }

            if (d.einherjar.isNotEmpty()) {
                SectionTitle("可招战魂", "EINHERJAR · 需物质化遗物")
                for (e in d.einherjar) {
                    Row(
                        modifier = Modifier.fillMaxWidth().padding(vertical = 2.5.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Text(
                            text = e.cn,
                            color = classColor(e.cls),
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Medium,
                            modifier = Modifier.width(96.dp)
                        )
                        Text(
                            text = e.cls,
                            color = InkFaint,
                            fontSize = 12.sp,
                            modifier = Modifier.width(62.dp)
                        )
                        Text(
                            text = e.relic,
                            color = InkDim,
                            fontSize = 12.sp,
                            modifier = Modifier.weight(1f)
                        )
                    }
                }
            }

            if (!d.verified) {
                NoteBox(
                    "「待核」= 地点、有无商店、Boss 名、封印石、可招战魂五项已核对；" +
                        "本处暂时不列敌人 HP 与宝箱清单（尚未抓到该迷宫的敌人表，宁缺勿造）。" +
                        "攻略要点为机制级整理，具体数值请以游戏内为准。"
                )
            }
            if (d.cn == "炽天使之门") {
                NoteBox("中文名为直译参考。各层 Boss 与特殊饰品的触发条件仅作提示，完整清单待补。")
            }
            Spacer(Modifier.height(28.dp))
        }
    }
}

@Composable
private fun BulletLine(text: String, accent: Color) {
    Row(modifier = Modifier.fillMaxWidth().padding(vertical = 2.dp)) {
        Text("·", color = accent.copy(alpha = 0.8f), fontSize = 13.sp, modifier = Modifier.width(10.dp))
        Text(text, color = InkSub, fontSize = 13.sp, lineHeight = 18.sp)
    }
}

/** Boss 打法手册卡片：名字 / 类型 / 血量 / 弱点 / 耐性 / 掉落 / 血量阶段 / 打法 / 坑备注 */
@Composable
private fun BossGuideCard(
    g: BossGuide,
    accent: Color,
    enemies: Map<String, Enemy>,
    onEnemy: (Enemy) -> Unit
) {
    val target = enemies[g.enemy]
    Column(modifier = Modifier.padding(vertical = 4.dp)) {
        Panel(accent = accent.copy(alpha = 0.45f)) {
            Column(modifier = Modifier.fillMaxWidth()) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(
                        text = g.name,
                        color = if (target != null) Gold else InkMain,
                        fontSize = 14.sp,
                        fontWeight = FontWeight.Bold,
                        textDecoration = if (target != null) TextDecoration.Underline else null,
                        modifier = Modifier
                            .weight(1f)
                            .clickable(enabled = target != null) { target?.let(onEnemy) }
                    )
                    Pill(g.round, accent)
                }
                // 血量 / 弱点 / 耐性
                Row(modifier = Modifier.padding(top = 3.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text("HP ${g.hp}", color = InkDim, fontSize = 12.sp)
                    if (g.weak.isNotBlank()) {
                        Spacer(Modifier.width(10.dp))
                        Text("弱点 ${g.weak}", color = accent, fontSize = 12.sp)
                    }
                }
                if (g.resist.isNotBlank()) {
                    Text("耐性 ${g.resist}", color = InkDim, fontSize = 12.sp, modifier = Modifier.padding(top = 1.dp))
                }
                if (g.drops.isNotBlank()) {
                    Text("掉落 ${g.drops}", color = InkFaint, fontSize = 12.sp, lineHeight = 18.sp,
                        modifier = Modifier.padding(top = 2.dp))
                }
                if (g.phases.isNotEmpty()) {
                    Text("血量 / 阶段", color = Gold.copy(alpha = 0.9f), fontSize = 12.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(top = 5.dp))
                    for (p in g.phases) Text("· $p", color = InkSub, fontSize = 12.sp, lineHeight = 18.sp)
                }
                if (g.tips.isNotEmpty()) {
                    Text("打法", color = Gold.copy(alpha = 0.9f), fontSize = 12.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(top = 5.dp))
                    for (t in g.tips) Text("· $t", color = InkSub, fontSize = 12.sp, lineHeight = 18.sp)
                }
                if (g.notes.isNotEmpty()) {
                    Text("坑 / 备注", color = Gold.copy(alpha = 0.9f), fontSize = 12.sp, fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(top = 5.dp))
                    for (n in g.notes) Text("· $n", color = InkDim, fontSize = 12.sp, lineHeight = 18.sp)
                }
            }
        }
    }
}

@Composable
private fun EnemyHeader() {
    Row(modifier = Modifier.fillMaxWidth().padding(bottom = 3.dp)) {
        Text("名称", color = InkFaint, fontSize = 12.sp, modifier = Modifier.weight(1f))
        Text("HP", color = InkFaint, fontSize = 12.sp, modifier = Modifier.width(54.dp))
        Text("弱点", color = InkFaint, fontSize = 12.sp, modifier = Modifier.width(58.dp))
    }
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .background(Line.copy(alpha = 0.5f))
            .padding(top = 0.6.dp)
    ) {}
}

@Composable
private fun BossRow(boss: String, enemies: Map<String, Enemy>, onEnemy: (Enemy) -> Unit) {
    // Boss 行可能带「第四层：」「入口：」前缀、多个名字用 / 或 、 分隔；能对上敌人图鉴的名字可点
    val annotated = buildAnnotatedString {
        var i = 0
        while (i < boss.length) {
            var hit: Enemy? = null
            var hitLen = 0
            // 最长优先匹配敌人中文名
            for ((name, en) in enemies) {
                if (name.isNotEmpty() && boss.startsWith(name, i) && name.length > hitLen) {
                    hit = en; hitLen = name.length
                }
            }
            if (hit != null) {
                pushStringAnnotation("enemy", hit.nameCn)
                withStyle(SpanStyle(color = Gold, textDecoration = TextDecoration.Underline)) {
                    append(boss.substring(i, i + hitLen))
                }
                pop()
                i += hitLen
            } else {
                append(boss[i]); i++
            }
        }
    }
    androidx.compose.foundation.text.ClickableText(
        text = annotated,
        style = androidx.compose.ui.text.TextStyle(color = InkSub, fontSize = 13.sp, lineHeight = 18.sp),
        onClick = { offset ->
            val anns = annotated.getStringAnnotations("enemy", offset, offset)
            anns.firstOrNull()?.let { a -> enemies[a.item]?.let(onEnemy) }
        }
    )
}

@Composable
private fun EnemyRow(
    e: DungeonEnemy,
    accent: Color,
    items: Map<String, ItemEntry>,
    enemies: Map<String, Enemy>,
    onEnemy: (Enemy) -> Unit,
    onItem: (ItemEntry) -> Unit
) {
    val target = enemies[e.name]
    // 每只敌人一张独立卡片：名字、属性、LA 与普通掉落分区，不再混成同宽的小字表格。
    ListCard(accent = if (e.la.isNotBlank()) Gold.copy(alpha = 0.4f) else Color.Transparent) {
        Row(
            modifier = Modifier.fillMaxWidth().clickable(enabled = target != null) { target?.let(onEnemy) },
            verticalAlignment = Alignment.CenterVertically
        ) {
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = e.nameCn,
                    color = if (e.la.isNotBlank()) Gold else InkMain,
                    style = MaterialTheme.typography.titleMedium,
                    textDecoration = if (target != null) TextDecoration.Underline else null
                )
                Text(
                    text = "HP ${e.hp}  ·  弱点 ${if (e.weak == "-") "无" else e.weak}",
                    color = if (e.weak == "-") InkDim else accent,
                    fontSize = 13.sp,
                    lineHeight = 19.sp,
                    modifier = Modifier.padding(top = 2.dp)
                )
            }
            if (target != null) DetailArrow()
        }
        if (e.exp.isNotBlank() || e.oth.isNotBlank()) {
            Text(
                text = listOfNotNull(
                    e.exp.takeIf { it.isNotBlank() }?.let { "EXP $it" },
                    e.oth.takeIf { it.isNotBlank() }?.let { "OTH ${othNum(it)}" }
                ).joinToString("  ·  "),
                color = InkDim,
                fontSize = 12.sp,
                lineHeight = 18.sp,
                modifier = Modifier.padding(top = 2.dp)
            )
        }
        if (e.la.isNotBlank()) {
            Row(modifier = Modifier.padding(top = 8.dp)) {
                Text("LA", color = Gold, fontSize = 13.sp, lineHeight = 21.sp, modifier = Modifier.width(40.dp))
                LinkedItemText(
                    text = e.laCn, items = items, color = Gold,
                    fontSize = 14.sp, lineHeight = 21.sp, onItem = onItem,
                    modifier = Modifier.weight(1f)
                )
            }
        }
        if (e.drop.isNotBlank()) {
            Row(modifier = Modifier.padding(top = 4.dp)) {
                Text("掉落", color = InkDim, fontSize = 13.sp, lineHeight = 21.sp, modifier = Modifier.width(40.dp))
                LinkedItemText(
                    text = e.dropCn, items = items, color = InkSub,
                    fontSize = 14.sp, lineHeight = 21.sp, onItem = onItem,
                    modifier = Modifier.weight(1f)
                )
            }
        }
    }
}


/** 城镇里的「行商人」入口：货单与另一处完全相同，点开进入共享的行商人商店页 */
@Composable
private fun MerchantLinkRow(
    shop: Shop,
    towns: List<String>,
    accent: Color,
    onOpen: () -> Unit
) {
    Column(modifier = Modifier.padding(vertical = 4.dp)) {
        Panel(accent = accent.copy(alpha = 0.45f)) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .clickable { onOpen() },
                verticalAlignment = Alignment.CenterVertically
            ) {
                Column(modifier = Modifier.weight(1f)) {
                    Text("行商人", color = Gold, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                    Text(
                        "交易品 ${shop.goods.size} 件 · 可合成 ${shop.recipes.size} 条" +
                            (if (towns.isNotEmpty()) "　·　出现于 " + towns.joinToString(" / ") else ""),
                        color = InkDim,
                        fontSize = 12.sp,
                        lineHeight = 18.sp,
                        modifier = Modifier.padding(top = 3.dp)
                    )
                    Text(
                        "与另一处的行商人是同一份货单，点这里看完整商店",
                        color = InkFaint,
                        fontSize = 12.sp,
                        lineHeight = 18.sp,
                        modifier = Modifier.padding(top = 2.dp)
                    )
                }
                Text("查看 ›", color = Gold.copy(alpha = 0.9f), fontSize = 12.sp)
            }
        }
    }
}

/** 城镇商店：物品按武器/防具/饰品/消耗品分 Tab，合成品另列一个 Tab。
 * 可合成的物品只出现在「可合成」Tab 下，不会混在其他分类里。 */
@Composable
private fun ShopCard(
    shop: Shop,
    accent: Color,
    items: Map<String, ItemEntry>,
    onItem: (ItemEntry) -> Unit
) {
    val tabs = listOf("武器", "防具", "饰品", "消耗品", "可合成").filter {
        if (it == "可合成") shop.recipes.isNotEmpty() else shop.goods.any { g -> g.cat == it }
    }
    val recipeNames = remember(shop.recipes) { shop.recipes.map { it.cn }.toSet() }
    val tab = remember(shop.name) { mutableStateOf(tabs.firstOrNull() ?: "可合成") }
    val selected = tab.value.takeIf { it in tabs } ?: tabs.firstOrNull() ?: return
    Column(modifier = Modifier.padding(vertical = 4.dp)) {
        Panel(accent = accent.copy(alpha = 0.45f)) {
            Column(modifier = Modifier.fillMaxWidth()) {
                Text(shop.name, color = Gold, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .horizontalScroll(rememberScrollState())
                        .padding(top = 6.dp, bottom = 4.dp)
                ) {
                    for (name in tabs) {
                        val count = if (name == "可合成") shop.recipes.size
                            else shop.goods.count { it.cat == name && it.cn !in recipeNames }
                        Chip(text = "$name $count", selected = selected == name, accent = accent) {
                            tab.value = name
                        }
                    }
                }
                if (selected == "可合成") {
                    for (r in shop.recipes) ShopRecipeRow(r, items, onItem)
                } else {
                    for (g in shop.goods.filter { it.cat == selected && it.cn !in recipeNames }) ShopGoodRow(g, items, onItem)
                }
            }
        }
    }
}

@Composable
private fun ShopGoodRow(g: ShopGood, items: Map<String, ItemEntry>, onItem: (ItemEntry) -> Unit) {
    Row(
        modifier = Modifier.fillMaxWidth().padding(vertical = 1.5.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        LinkedItemText(
            text = g.cn, items = items, color = InkSub,
            fontSize = 13.sp, lineHeight = 18.sp, onItem = onItem,
            modifier = Modifier.weight(1f)
        )
        if (g.price.isNotBlank()) {
            Text("${g.price} OTH", color = InkFaint, fontSize = 12.sp)
        }
    }
}

@Composable
private fun ShopRecipeRow(r: ShopRecipe, items: Map<String, ItemEntry>, onItem: (ItemEntry) -> Unit) {
    Column(modifier = Modifier.fillMaxWidth().padding(vertical = 2.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            LinkedItemText(
                text = r.cn, items = items, color = InkSub,
                fontSize = 13.sp, lineHeight = 18.sp, onItem = onItem,
                modifier = Modifier.weight(1f)
            )
            if (r.price.isNotBlank()) {
                Text("${r.price} OTH", color = InkFaint, fontSize = 12.sp)
            }
        }
        if (r.mats.isNotEmpty()) {
            Row(modifier = Modifier.padding(top = 1.dp)) {
                Text("材料 ", color = InkFaint, fontSize = 12.sp, modifier = Modifier.padding(end = 4.dp))
                LinkedItemText(
                    text = r.mats.joinToString("、"), items = items, color = InkDim,
                    fontSize = 12.sp, lineHeight = 18.sp, onItem = onItem,
                    modifier = Modifier.weight(1f)
                )
            }
        }
    }
}

/** 共享的行商人商店页：柯里安托鲁村与维尔诺亚卖的是同一份货单，城镇详情里点入口进这里 */
@Composable
fun MerchantShopScreen(
    shop: Shop,
    towns: List<String>,
    items: Map<String, ItemEntry>,
    onItem: (ItemEntry) -> Unit,
    onBack: () -> Unit
) {
    val accent = chapterColor(3)
    Column(modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        BackBar("返回城镇", onBack)
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Text("行商人", color = InkMain, fontSize = 22.sp, fontWeight = FontWeight.Bold)
            Text(
                "交易品 ${shop.goods.size} 件 · 可合成 ${shop.recipes.size} 条" +
                    (if (towns.isNotEmpty()) "　·　出现于 " + towns.joinToString(" / ") else ""),
                color = InkDim,
                fontSize = 12.sp,
                modifier = Modifier.padding(top = 3.dp)
            )
            Text(
                "柯里安托鲁村与维尔诺亚的行商人货单完全相同，这里合并列出一次。",
                color = InkFaint,
                fontSize = 12.sp,
                lineHeight = 18.sp,
                modifier = Modifier.padding(top = 2.dp)
            )
            SectionTitle("商店", "SHOP")
            ShopCard(shop, accent, items, onItem)
            Spacer(Modifier.height(28.dp))
        }
    }
}
