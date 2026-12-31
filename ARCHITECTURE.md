# 架构说明（VP2 攻略 App）

## 1. 设计目标

| 目标 | 做法 |
| --- | --- |
| **离线** | 数据全部打进 APK 的 `assets`，Manifest 里**没有任何权限**（连 INTERNET 都不要） |
| **好补资料** | 数据与界面彻底分离：改 JSON 不用碰 Kotlin；新字段有默认值，缺了也不崩 |
| **构建尽量不易坏** | 唯一第三方依赖是 Compose 官方 BOM；不用 Hilt / Room / Retrofit / Navigation-Compose，导航靠几个 `mutableStateOf` |
| **中文优先** | 界面文案中文，中/英/日三名并列，标识符保持英文 |

整体是「一条数据链 + 一层薄 UI」，没有 ViewModel、没有 DI 容器——这个规模（固定 58 条内容、4 个页面）不需要。

---

## 2. 数据流

```
tools/build.py                 ← 资料数据源（Python：英灵表 D、指南文本）；主角团招式在 tools/party_moves.py
        │  import
        ▼
tools/export_app_data.py       ← 转成 Android 友好的 JSON（缩进 1，UTF-8 不转义中文）
        │  write
        ▼
app/src/main/assets/data/*.json
        │  Repo（首次读 assets → 解析 → 内存缓存，之后不再读盘）
        ▼
Models.kt（数据类）  ←── DataParser.kt（org.json 解析、指南块分派）
        │
        ▼
ui/*.kt（Compose 组件）  ←── Theme.kt（配色）+ Common.kt（通用组件）
        │
        ▼
MainActivity.kt（Tab 容器 + 详情页状态）
```

**为什么不被 Kotlin 直接读 HTML/CSV？** JSON 结构稳定、可增量补字段，而且 HTML 版和 App 版共享同一个 Python 数据源，不会出现「网页和 App 数字不一致」。

---

## 3. 分层职责

### 3.1 数据层 `com.vp2.guide.data`

**`Models.kt`** — 5 个数据类，全部字段带默认值：

| 类 | 用途 | 关键字段 |
| --- | --- | --- |
| `Einherjar` | 英灵/战魂 | `id, cn/en/jp, cls, dungeon, relic, prob, years, skill, resist, gm, after（解放后重逢地点）, itemA/B/C（解放回馈：第4章前/第5章后/红莲开放后）, conv, note, moves[], spells[]`（`spells` 仅魔术师英灵有，来自 `einherjar_moves.MENU_SPELLS/MENU_LEARN`） |
| `Move` | 招式 | `cn / jp / en`（中文为主，日文原名与英文名并列）, `ap`, `lv`（习得 Lv，`SG`＝红莲迷宫宝箱技）, `spec`（热量×段数原文，如 `5×3`）, `heat`（合计热量）, `elem`（自带属性）, `eff`（浮空/击倒/石化…）, `extra`（附加效果）, `note`, `kind`（`通常技`／`菜单魔法`／`大魔法`） |
| `PartyMember` | 主角团 | `cn/en, cls, join, leave, sc`（Soul Crush）, `note, quote, moves`（通常技 9～10 条）, `spells`（菜单魔法／大魔法，仅阿莉夏 3／鲁法斯 6／雷扎德 15／蕾娜丝 10）, `altTitle / altNote / altMoves`（变身形态，目前只有阿莉夏的「真·瓦尔基里」10 条） |
| `Reward` | 离队奖励 | `char, whenText, lv, item, spec` |
| `EquipItem` / `EquipCat` / `EquipDoc` | 装备图鉴 | `EquipItem`：`cat, jp, cn, rune, shape, stats, eff, get, soulCrush, attacks`（`shape` 由 `tools/item_shape.py` 生成，界面据它画 `ShapeIcon`；`soulCrush` 可/不可 与 `attacks` 攻击回数由 `tools/ffsky_weapons.py` 从 ffsky 武器快照解析）；`EquipCat`：`key, name, sub, note, rune` |
| `BossGuide` | Boss 打法手册 | `name, jp, round, hp, weak, resist, drops, phases[], tips[], notes[], enemy`（来自 `tools/boss_data.py`，按迷宫挂到 `Dungeon.bossGuide`；`enemy` 对应敌人图鉴中文名） |
| `ItemEntry` | 物品索引 | `cn, jp, cat, kind, shape, rune, stats, eff, get, soulCrush, attacks`（`items.json`：装备 597 + 消耗品/素材 132；迷宫 / 敌人页点击掉落或宝箱里的物品名后按它查详情） |
| `Skill` / `SkillType` / `SkillDoc` | 技能 | `Skill`：`type(St/At/De/Cr/Re), jp, cn, cp, ch, color, runes, eff, tip`；`SkillDoc` 另带 `cp`（CP 上限表）与 `system`（系统说明）两组 k/v |
| `Dungeon` / `DungeonDoc` | 迷宫 | `Dungeon`：`jp, cn, ch, kind(town/dg/sg), shop, verified, boss, bossJp, chests[], chestsCn[], enemies[], tips[], stones[], einherjar[], shops[]`（`shops` 仅城镇有：`Shop(name, goods[ShopGood(cn,jp,cat,price)], recipes[ShopRecipe(cn,jp,price,mats[])])`，来自 `tools/shop_data.py` 的天幻网商店快照）（`verified=false` 表示该迷宫的敌人表/宝箱清单尚未核对，UI 只渲染已证信息并显示「待核」说明）；`enemies` 是 `DungeonEnemy(name, nameCn, hp, weak, la, laCn, drop, dropCn, exp, oth)`（la＝部位破坏/最后一击掉落；`*Cn` 为空时 UI 自动回退到日文原名），`stones`/`einherjar` 是精简投影（只留展示需要的字段，详情仍去对应 Tab 看） |
| `Enemy` / `EnemyDoc` | 敌人图鉴 | `Enemy`：`name, nameCn, hp, weak, la, laCn, drop, dropCn, exp, oth, dungeons[], chapters[]`（`*Cn` 由 `tools/enemy_cn.py` 在导出时算好，装备类复用 `equipment.json` 汉化译名，敌名/素材为直译）——由 `dungeons.json` 聚合去重而来（同一敌人在多个迷宫出现只算一条，`dungeons` 记出没地） |
| `SealStone` / `StoneDoc` | 封印石 | `SealStone`：`jp, cn, cost, origin, tag, eff, tip`；`StoneDoc` 另带 `origins`（14 个迷宫，做筛选）与 `system`（机制 k/v） |
| `Section` + `Block` | 指南章节 | `key, group("combat"/"system"), title, sub, blocks` |

`Block` 是密封类，把「一段文字 / 列表 / 键值对 / 表格」四种排版抽出来，数据只声明类型，UI 只管渲染：

```kotlin
sealed class Block {
    data class P(val text: String) : Block()
    data class Bullets(val items: List<String>) : Block()
    data class Kv(val items: List<Pair<String, String>>) : Block()
    data class Tbl(val headers: List<String>, val rows: List<List<String>>) : Block()
}
```

每个类都有 `companion object { fun from(o: JSONObject) }`，字段一律 `o.optString(...)`：**JSON 少字段 → 得到空串，不抛异常**。这是「以后还能继续加内容」的关键。

**`DataParser.kt`**（`internal object`）— 只做三件事：解析招式数组、解析字符串数组、按 `type` 字段把 JSON 块分派成 `Block`。新增块类型 = 加一行 `when` 分支。

**`Repo.kt`**（`object`）— 单例仓库，4 个懒加载缓存：

```kotlin
fun einherjar(ctx: Context): List<Einherjar>            // arrays
fun party(ctx: Context): List<PartyMember>              // party.json → members
fun rewards(ctx: Context): List<Reward>                 // party.json → rewards
fun sections(ctx: Context, group: String): List<Section> // guide.json 按 group 过滤
fun equipment(ctx: Context): EquipDoc                   // equipment.json 整包（cats + items）
fun skills(ctx: Context): SkillDoc                      // skills.json 整包（types + cp + system + skills）
fun enemyDex(ctx: Context): EnemyDoc                     // enemies.json 整包
fun items(ctx: Context): List<ItemEntry>                 // items.json 物品索引
// Boss 打法手册随 dungeons.json 的 bossGuide 一起读入（BossGuide.from）
fun dungeons(ctx: Context): DungeonDoc                   // dungeons.json 整包（chapters + dungeons）
fun sealstones(ctx: Context): StoneDoc                  // sealstones.json 整包（origins + system + stones）
```

读取方式是 `ctx.assets.open("data/xxx.json").bufferedReader().use { it.readText() }`，解析用 Android 内置 `org.json`——零额外依赖。缓存放在 `object` 里，进程内只解析一次。

> 注意：`Repo` 没有持有 Context 引用，每次都从调用方传入，不会泄漏 Activity。

### 3.2 界面层 `com.vp2.guide.ui`

**`Theme.kt`** — 一套 `darkColorScheme`（默认即深色，跟随游戏 UI）：

```
Gold #D8B465   BgDeep #0A0E18   Bg #0D1220   PanelBg #141B2D   PanelHi #1D2942
Line #2A3550   InkMain #E8EEF8  InkSub #C6D2E6  InkDim #93A1BD   InkFaint #6E7C99
```

外加 `classColor(cls)`：轻战士=蓝、重战士=橙、弓战士=绿、魔术师=紫，四类身份在列表用 3dp 色条 + 圆角 Pill 一眼分辨。

**`Common.kt`** — 7 个可复用组件（新增 `EmptyState` 空结果提示），全部无状态：

| 组件 | 作用 |
| --- | --- |
| `ScreenHeader(title, sub, right)` | 页头：中文标题 + 字母间距的英文小标 |
| `Chip(text, selected, accent, onClick)` | 职业筛选胶囊 |
| `Pill(text, color)` | 徽标（职业、出现率、AP、热量） |
| `Panel(accent, content)` | 圆角描边卡片容器，全站统一 |
| `InfoRow(label, value, labelWidth)` | 左标签右值；值为空或 `—` 时**整行不渲染** |
| `NoteBox(text)` | 金色点评框 |
| `BackBar(text, onBack)` | 详情页返回行 |

**三个 Screen 文件** — 都是「接收数据 → 渲染」，不自己取数据：

- `RoleScreen.kt`：`RoleScreen(tab, onTab, einherjar, party, onSelectEin, onSelectParty, state)` — 「角色」Tab 的外壳：自己画页头 + 两个一级分栏（英灵 / 主角团）；英灵下再设二级分栏（图鉴 / 招式 / 魔法），由 `RoleState.einView` 保存；技能统一在装备页，角色页不再重复。招式与魔法只列英灵（`EinherjarMoveLibrary` / `MagicScreen.kt` 的 `MagicLibrary`），主角团招式在主角团详情；子列表用 `embedded = true` 关掉各自的页头。`MoveLibraryScreen(party, einherjar)` 是招式表，内部再分两套：**主角团**（按角色分段，每人专属 Soul Crush；通常技、变身形态与菜单魔法合成一个可搜索清单，标题注明各表条数）与**英灵通常技**（只保留职业筛选，按职业聚合习得情况，不重复图鉴里的角色筛选）；`LinkedHashMap` 按招式名聚合出职业总表，`lrnSummary()` 把「习得者 N / Lv 区间 / SG 人数」压成一行。`AtkMoveRow` 渲染单招（中文名 + 属性 Pill + AP + 段数，次行习得 Lv；日文/英文原名只留在数据里供检索）。
- `GearScreen.kt`：`GearScreen(equip, skills, stones, tab, onTab, onItem, onRune, equipState, skillState, stoneState)` — 「装备」Tab 外壳，Chip 切换 `EquipScreen` / `SkillScreen` / `StoneScreen` / `RuneLibraryScreen`（四者支持复用，符文为第四个子页）；`SkillScreen` 的符文点击通过 `onRune(color, token)` 进入详情页。
- `EinherjarScreen.kt`：`EinherjarListScreen(list, onSelect, embedded)` 里用 `remember` 保存 `query` 与 `cls`，本地过滤（中/英/日/迷宫四路匹配 + 职业精确匹配）；`EinherjarDetailScreen(e, onBack)` 四段：基本资料 / 通常技（按 `lv` 升序，含 AP・段数・属性，末尾一行说明「按职业通用」）/ 解放回馈 / 点评。
- `PartyScreen.kt`：`PartyListScreen(members, onSelect, embedded)`（离队奖励已并进 `PartyMember.rewards`，列表只显示一个 Lv 标记，详情页单独一段） 一个 LazyColumn 里混排成员卡和离队奖励卡；`PartyDetailScreen(m, onBack)` 渲染档案 + 招式卡列表。
- `EnemyLinks.kt`：`EnemyMatcher` / `EnemyGetLinker` / `LinkedGetText` — 把装备「入手途径」里的「落：怪物（迷宫）」解析成敌人图鉴条目并可点击跳详情（别名、稀有标记前缀、地点/部位后缀容错）。物品详情与装备卡片共用。
- `EquipScreen.kt`：`EquipScreen(doc, embedded, state, enemies, onEnemy)` — 搜索框（名称/效果/入手地点）+ 分类 Chip（12 类，Chip 颜色取自分类的符文色）+ 可折叠的饰品形态筛选；卡片显示中文名 + 日文原名 + 符文 Pill + 面板 + 效果 + 入手途径。`runeColor()` 把符文色映射成颜色（赤/青/緑/无色），技能页复用了它。
- `SkillScreen.kt`：`SkillScreen(doc, equip, embedded, state, onRune)` — 顶部「技能 / 技能系统」两个 Chip 视图：技能视图是类型 Chip 筛选 + 技能卡（CP、可习得章节、符文组合、效果、实战 tip）；技能系统视图放 7 条系统说明 + CP 上限表。符文图标（28dp）可点击，`onRune(color, token)` 进入 `RuneScreen.kt` 的 `RuneDetailScreen`，不再弹窗。
- `RuneScreen.kt`：`RuneLibraryScreen(equip, onRune)` 按赤/青/绿与 20 个类目浏览符文；`RuneDetailScreen(color, token, equip, onItem, onBack)` 沿用原弹窗的匹配规则：饰品按「色·类目」精确匹配，`头/体/腕/脚` 改找同色 `head/body/arm/leg` 防具；结果展示装备属性、效果、入手途径，点装备经 `MainActivity.openItem` 进 `ItemDetailScreen`，返回键逐层回到符文或技能页。
- `EnemyScreen.kt`：`EnemyScreen(doc, items, onItem, state)` — 顶部搜索框 + 弱点 Chip（固定吸顶）（6 属性 + 全部）+「只看有 LA 掉落」开关 + 六路搜索（敌名 / LA / 掉落 的中文与日文都能命中 / 迷宫）；标题、LA 与掉落只显示中文，日文原名留在数据里供搜索；有 LA 的敌人名与边框用金色，属性按元素配色。
- `DungeonScreen.kt`：`DungeonScreen(doc, onDungeon, state)` — 章节 Chip（全部 / 第 1~6 章 / 炽天使之门，带数量）+ 全文搜索（地点、Boss、宝箱、敌人名与掉落、封印石、英灵、攻略要点六路匹配）+ 列表卡片（一行摘要：Boss / 宝箱 N / 敌人 N / 石 N / 英 N，点卡片进入详情页，不再手风琴展开）。`DungeonDetailScreen(d, items, enemies, onEnemy, onItem, onBack)` 是迷宫详情页：顶部锚点 Chip 可滚到 Boss / 攻略 / 商店 / 宝箱 / 敌人 / 封印石 / 战魂；内容含 Boss 行、攻略要点、关键宝箱、敌人表（HP／弱点／掉落）、本迷宫封印石、可招战魂，全部只渲染中文；敌人 / 物品名可点进对应详情，返回回到迷宫详情。章节色 `chapterColor()` 逐章递进，SG 用橙红。日文原名不再显示：地点的 `jp`、封印石的 `jp`、敌人的日文名与日文掉落都只留在数据里供搜索；Boss、攻略要点、宝箱、弱点的中文由 `tools/dungeon_cn.py` 与 `tools/chest_cn.py` 在导出时生成）。
- `StoneScreen.kt`：`StoneScreen(doc, embedded, state)` + `StoneDetailScreen(s, onBack)`（迷宫详情点封印石进入） — 顶部「图鉴 / 机制」两个 Chip 切换视图；图鉴按原产地筛选（默认前 6 个，可展开全部 14 个）+ 全文搜索，卡片显示 COST（按档位配色：<1000 绿、<4000 蓝、<20000 金、≥20000 橙）、效果栏短标、原产地、三档效果与实战建议。
- `GuideScreen.kt`：`GuideScreen(title, sub, sections, tabs, tabIndex, onTab)`——后三个参数可选（默认空），传入时在页头下方渲染一排 Chip 做内部分栏，「指南」Tab 就靠它在「战斗与连段 / 系统机制」之间切换而不再占用底部导航。 + `RenderBlock(b)` 把四种 `Block` 落到四种排版（表格类块渲染成「首列加粗 + 其余为 InfoRow」的卡片式表格，窄屏不横向滚动）。

### 3.3 容器层 `MainActivity.kt`

各列表页筛选/搜索状态集中在 `ui/ScreenState.kt`（`EquipState` / `SkillState` / `StoneState` / `DungeonListState` / `EnemyState` / `RoleState`），由 `MainActivity` `remember` 后传入屏幕，切 Tab 回来不丢。

一个 `ComponentActivity` + `Scaffold`，底部 5 个 `NavigationBarItem`（角色 / 装备 / 迷宫 / 敌人 / 指南；封印石并入装备页）。页面状态有：

```kotlin
var tab by remember { mutableStateOf(0) }
var einDetail by remember { mutableStateOf<Einherjar?>(null) }
var partyDetail by remember { mutableStateOf<PartyMember?>(null) }
var crumbs by remember { mutableStateOf<List<Crumb>>(emptyList()) }   // 迷宫 / 物品 / 敌人 详情栈
```

`crumbs` 的每一层是 `Crumb.Dun(cn)` / `Crumb.Item(cn)` / `Crumb.Mob(nameCn)`：从迷宫列表点进去是 `Dun`，再点敌人或物品压入 `Mob` / `Item`，逐层返回用 `dropLast(1)`。

`when` 决定渲染哪个屏幕（详情优先于 Tab）；`BackHandler` 在详情页时接管系统返回键，先退详情再退出。切换 Tab 会清空详情，符合直觉。

**为什么不用 Navigation-Compose？** 详情层级靠 `crumbs` 列表就能表达（栈顶决定渲染哪个详情页，返回即 `dropLast(1)`），配 `BackHandler` 接管返回键；用导航图反而多一层状态同步风险（尤其底部导航 + 返回栈），也让 CI 多一个依赖点。

> 注：Compose 状态在进程被系统回收后不保留（配置变化已在 Manifest 用 `configChanges` 兜住）。以「查资料」为主的用法里，退到后台重进回到首页是可接受的取舍。

---

## 4. JSON 结构示例

`einherjar.json`（数组，40 项）：

```json
{ "id": 1, "cn": "米特拉", "en": "Mithra", "jp": "ミトラ", "cls": "魔术师",
  "dungeon": "…", "relic": "…", "prob": "…", "years": "…", "skill": "…",
  "resist": "…", "gm": "…", "after": "…", "itemA": "…", "itemB": "…", "itemC": "…",
  "conv": "…", "note": "…",
  "moves": [ { "jp": "クールダンセル", "en": "Frigid Damsel", "cn": "冰刃贵妇",
               "ap": "16", "elem": "氷", "gauge": "25 Hit（8+7+9）",
               "desc": "氷属性魔法，一定几率冻结；伤害取术者 Lv。",
               "note": "", "lv": "1" } ] }
```

`moves` 已按习得 Lv 升序排好（SG 在最后）。**通常技按职业通用**：同职业的招式集合完全相同，只有 `lv` 不同——所以 UI 侧不需要按角色去重，直接读各人 `moves` 即可；`einherjar_moves.py` 是唯一数据源（`MOVES` 招式定义 + `LEARN` 逐人习得 Lv 矩阵）。

`party.json`：

```json
{ "members": [ { "cn": "蕾娜丝", "en": "Lenneth", "cls": "轻战士", "join": "…",
                 "leave": "…", "sc": "…", "note": "…", "quote": "…",
                 "moves": [ { "cn": "闪电斩", "en": "Bolt Slash", "ap": "6",
                              "spec": "10×1", "heat": "10", "eff": "倒地",
                              "extra": "—", "note": "…" } ] } ],
  "rewards": [ { "char": "…", "when": "…", "lv": "…", "item": "…", "spec": "…" } ] }
```

`equipment.json`：

```json
{ "cats": [ { "key": "sword", "name": "剑", "sub": "SWORD",
              "note": "轻战士／爱莉夏／莉奥妮／蕾娜丝／战乙女", "rune": "斩·红" } ],
  "items": [ { "cat": "sword", "jp": "名刀五月雨", "cn": "名刀五月雨", "rune": "斩·红",
               "stats": "ATK 130・2 段・MAG+20", "eff": "攻击命中 2 次（等同双重刃）",
               "get": "得：港镇佐尔德／EV：给卡尔斯塔德少年 100～290 OTH" } ] }
```

`skills.json`：

```json
{ "types": [ { "key": "St", "name": "能力", "sub": "STATUS", "note": "常驻型：直接改数值" } ],
  "cp": [ { "k": "Lv 40–", "v": "12" } ],
  "system": [ { "k": "习得原理", "v": "装备品的「颜色 + 符文」拼出特定组合…" } ],
  "skills": [ { "type": "St", "jp": "アイアンフィスト", "cn": "铁拳", "cp": "2", "ch": "2",
                "color": "青", "runes": "体·炎", "eff": "战斗中 ATK ×1.2", "tip": "…" } ] }
```

`sealstones.json`：

```json
{ "origins": ["塞尔德伯格山岳遗迹", "…"],
  "system": [ { "k": "效果范围（最重要）", "v": "自己持有 → 效果作用于我方；放到台座 → 效果作用于敌人…" } ],
  "stones": [ { "jp": "剣の加護", "cn": "剑之加护", "cost": "150", "origin": "塞尔德伯格山岳遗迹",
                "tag": "↑ ATK×1.2", "eff": "【战】ATK ×1.2", "tip": "前期性价比最高的携带石…" } ] }
```

`guide.json`：

```json
{ "sections": [ { "key": "combat-chain", "group": "combat", "title": "决之技连锁：热度与顺位",
                  "sub": "SOUL CRUSH CHAIN",
                  "blocks": [ { "type": "p", "text": "…" },
                              { "type": "bullets", "items": ["…"] },
                              { "type": "kv", "items": [{ "k": "…", "v": "…" }] },
                              { "type": "table", "headers": ["…"], "rows": [["…","…"]] } ] } ] }
```

---

## 5. 扩展点速查

| 想做的事 | 改哪里 |
| --- | --- |
| 补一条英灵 / 改点评 | `tools/build.py` 的 `D` → 跑 `tools/export_app_data.py` |
| 加/改主角招式 | `tools/party_moves.py`（`MOVES` 通常技 / `SPELLS` 菜单魔法 / `ALT` 变身形态；导出一句话 `python3 tools/export_app_data.py`） |
| 加装备 / 改装备 | `tools/gear_weapons.py`、`gear_armor.py`、`accessory_data.py`（一行一件元组） |
| 加技能 | `tools/skill_data.py` 的 `SKILLS`（一行一个元组） |
| 加封印石 | `tools/sealstone_data.py` 的 `STONES`（一行一颗；新迷宫自动出现在筛选里，也会自动挂到迷宫 Tab） |
| 改译名 | `tools/name_map.py` 的 `RENAME`（旧写法 → 汉化版写法）一改全站生效；旧写法自动成为搜索别名。依据见 NAMING.md |
| 更新迷宫数值 | 重跑 `tools/parse_dungeons.py`（读 `tools/raw/*.html`）→ `export_app_data.py`；站点表→本清单的映射在 `dungeon_data.py` 的 `SITE_MAP` |
| 加迷宫 / 敌人 | `tools/dungeon_data.py` 的 `DUNGEONS`（一行一处；石与英灵不用写，导出时按原产地/所在地自动挂；旧译名差异写进最后一列 `aliases`） |
| 新增指南章节 | `tools/build.py` 的 guide 数据 → 同上（自动出现在「招式」或「机制」Tab，看 `group`） |
| 新增数据字段 | `Models.kt` 加字段（带默认值）+ `from()` 加一行 + 导出脚本加键；UI 按需读取 |
| 新增指南块样式 | `Block` 加子类 + `DataParser` 加 `when` 分支 + `RenderBlock` 加分支 |
| 换配色 | `Theme.kt` 顶部常量 |
| 加 Tab | `MainActivity.kt` 的 `TAB_LABELS` / `TAB_BADGES` + `when` 分支 |

---

## 6. 构建与签名

- Gradle 8.7 / AGP 8.6.1 / Kotlin 2.0.21 / Compose BOM 2024.09.03 / `compileSdk 34`、`minSdk 24`、`targetSdk 34`。
- `app/build.gradle.kts` 里判断环境变量 `KEYSTORE_FILE`：有则用正式签名，没有则 release 复用 debug 签名，保证 CI 产出的 `app-release.apk` 一定可安装。
- 正式签名的 keystore 存在仓库 Secret 里（`KEYSTORE_BASE64`、`KEYSTORE_PASSWORD`、`KEY_ALIAS`、`KEY_PASSWORD`），CI 构建前还原并注入上面的环境变量，所以 release 包每次都用同一把密钥签名，可以直接覆盖升级。签名一旦启用就不要更换。
- CI（`.github/workflows/android.yml`）：`push`/`PR`/手动触发 → 预检 → 还原签名 → 构建 release → 上传 artifact；`v*` tag → 自动创建 GitHub Release 并挂 APK。
