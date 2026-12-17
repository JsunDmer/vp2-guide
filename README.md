# 北欧女神 2（Valkyrie Profile 2）攻略资料 App

把《北欧女神 2：希尔梅莉亚》的中文攻略资料（40 名英灵、主角团档案、招式数据、连段与系统机制）做成一款**完全离线**的安卓 App。

- 语言：Kotlin + Jetpack Compose（Material 3，纯原生）
- 数据：随包内置 JSON（`app/src/main/assets/data/`），**无网络权限**，装完即用
- 构建：GitHub Actions 云端出包，手机上直接装 APK

---

## 功能

| Tab | 内部 | 内容 |
| --- | --- | --- |
| **角色** | 英灵 / 主角团 / **招式** | **英灵 40 名**（中/英/日/迷宫四路搜索 + 职业筛选）／**主角团 10 名**（离队奖励已并进各自角色卡，按 Lv 门槛列出武器；附「又名」并列）／**招式表 61 + 360 条**：主角团 61 条每人专属招式，加英灵 **53 种通常技**（按职业通用，逐人 10／6 招，含习得 Lv、AP、段数、属性、决之技槽增量），可按职业→角色两级筛选、按招式名或效果搜索 |
| **装备** | 装备 / 技能 | **装备 597 件**（12 分类 Chip + 全文搜索）／**技能 50 个**（5 类筛选 + CP 表 + 7 条系统说明）。两者本来就是同一套符文系统，合在一个 Tab 里 |
| **封印石** | 图鉴 / 机制 | **66 颗全表 / 14 个迷宫**：COST 分档配色、原产地、效果栏短标、三档（持有/战斗/台座）差异 + 实战建议；机制页含四态、台座扩散、上限 1→4、封陣器三件、泉返还与魔晶石 80 上限 |
| **迷宫** | 地点 | **30 处 / 6 章 + 炽天使之门**：Boss、关键宝箱与打法、可招战魂、本迷宫封印石、敌人表（中文名 + 原名，HP/弱点/**LA 掉落**/EXP/OTH）。章节 Chip + 六路搜索；整页只显示中文（日文原文留在数据里供搜索） |
| **敌人** | — | **226 只去重图鉴**：敌人名 / LA / 掉落**全部有中文**（中文为主 + 日文原名小字并列）；弱点筛选 +「只看有 LA 掉落」+ 六路搜索（中日文名／LA／掉落／迷宫，可按「屠龙剑」反查谁掉），显示出没迷宫 |
| **指南** | 战斗与连段 / 系统机制 | 战斗 5 节（四条底层规则、决之技连锁热量与顺位、宝石与 AP 续航、分队与连携、Boss 通用套路）／机制 3 节 |

> 关键结论在 App 里保持一致：**决之技与大魔法「同职业通用」只适用于战魂（Einherjar）；剧情角色每人有专属 Soul Crush。** 招式名以官方英文为主，旧译名并列注记。

---

## 目录结构

```
vp2-android/
├── app/src/main/
│   ├── assets/data/                  # App 唯一的数据来源（离线 JSON）
│   │   ├── einherjar.json            #   40 名英灵
│   │   ├── party.json                #   10 名主角 + 8 条离队奖励
│   │   ├── equipment.json            #   597 件装备（武器/防具/饰品）
│   │   ├── skills.json               #   50 个技能 + 系统说明 + CP 表
│   │   ├── sealstones.json           #   66 颗封印石 + 机制说明
│   │   ├── dungeons.json             #   30 处地点 + 247 条敌人 + 200 条宝箱（含中文版 chestsCn）+ 归属石/英灵
│   │   ├── enemies.json              #   226 只去重敌人（弱点/LA/掉落/出没地）
│   │   ├── einherjar.json            #   40 名英灵（含 moves：通常技与习得 Lv）
│   │   └── guide.json                #   8 个指南章节（combat 5 + system 3）
│   ├── java/com/vp2/guide/
│   │   ├── MainActivity.kt           # Scaffold + 底部 6 Tab + 详情页状态 + 返回键处理
│   │   ├── data/                     # 数据层
│   │   │   ├── Models.kt             #   数据类 + Block 密封类 + from(JSONObject)
│   │   │   ├── DataParser.kt         #   org.json 解析（招式 / 字符串数组 / 指南块）
│   │   │   └── Repo.kt               #   assets 读取 + 内存缓存
│   │   └── ui/                       # 界面层
│   │       ├── Theme.kt              #   深色金色配色（Bg #0D1220 / Gold #D8B465）+ 职业配色
│   │       ├── Common.kt             #   ScreenHeader / Chip / Pill / Panel / InfoRow / NoteBox …
│   │       ├── EinherjarScreen.kt    #   英灵列表 + 英灵详情
│   │       ├── PartyScreen.kt        #   主角团列表 + 离队奖励 + 主角详情 + 招式卡
│   │       ├── EquipScreen.kt        #   装备图鉴（分类筛选 + 搜索 + 符文配色）
│   │       ├── SkillScreen.kt        #   技能全表 + 系统说明 + CP 上限
│   │       ├── StoneScreen.kt        #   封印石图鉴 + 机制分页
│   │       ├── DungeonScreen.kt      #   迷宫清单（章节筛选 + 搜索 + 展开）
│   │       ├── EnemyScreen.kt        #   敌人图鉴（弱点筛选 + LA 反查）
│   │       └── GuideScreen.kt        #   指南章节渲染（P / Bullets / Kv / Table 四种块）
│   └── res/                          # 图标、主题、字符串
├── PUSH_CHECKLIST.md                 # 推仓库 / 首次 CI 的对照清单
├── tools/
│   ├── build.py                      # 英灵/主角/指南数据源（同时生成 HTML/CSV 版资料）
│   ├── gear_weapons.py               # 武器 114 条（剑/大剑/弓/杖/枪/拳套/透器）
│   ├── gear_armor.py                 # 防具 97 条（头/体/腕/脚）
│   ├── accessory_data.py             # 饰品 386 条（按符文色分组）
│   ├── skill_data.py                 # 技能 50 条 + 技能系统文案 + CP 表
│   ├── sealstone_data.py             # 封印石 66 条（按迷宮分组）+ 机制文案
│   ├── dungeon_data.py               # 迷宫 30 条 + 攻略要点 + 站点映射（SITE_MAP）
│   ├── parse_dungeons.py             # 从攻略站解析迷宫敌人表/宝箱（含 tools/raw/ 页面快照）
│   ├── dungeon_tables.py             # 解析产物（自动生成，勿手改）
│   ├── enemy_cn.py                   # 敌人名 226 / 部位 121 / 素材约 125 的译名表 + 掉落串解析器
│   ├── chest_cn.py                   # 关键宝箱清单的中文化（物品名替换 + 机关说明）
│   ├── name_map.py                   # 译名映射（旧写法 → VP2 汉化版写法）+ 依据注释
│   ├── einherjar_moves.py            # 英灵通常技：53 种招式定义 + 40 人习得 Lv 矩阵
│   ├── preview_moves.py              # 生成 preview-moves.html（招式页排版预览，不影响 App）
│   ├── preview_enemies.py            # 生成 preview-enemies.html（敌人图鉴排版预览，带筛选/搜索）
│   ├── preflight.py                  # 本地预检（JSON + Kotlin 静态，CI 也会跑）
│   └── export_app_data.py            # 以上全部 → assets/data/*.json
└── .github/workflows/android.yml     # CI：构建 debug/release APK，打 tag 自动发 Release
```

依赖只有 Compose 官方库（`compose-bom 2024.09.03` + `activity-compose`），没有 Hilt / Room / Retrofit / Navigation，也没有网络权限——**尽可能少的东西会坏**。

技术细节见 [ARCHITECTURE.md](ARCHITECTURE.md)。

---

> 沙箱与本地都没有 Android SDK 的读者，请先看 **[PUSH_CHECKLIST.md](PUSH_CHECKLIST.md)**：里面有推仓库前必跑的预检脚本、首次编译最可能撞上的 5 个问题与对策。
> 预检命令：`python3 tools/preflight.py`（当前状态：通过，0 错误 4 提示）。
> 想先看排版：`python3 tools/preview_moves.py` → 打开根目录的 `preview-moves.html`（两张手机框图，无需编译）。

## 一、用 GitHub 出发布包（推荐流程）

### 1. 建仓库并推送

在 GitHub 新建一个空仓库（例如 `vp2-guide`），然后在本目录执行：

```bash
git init -b main
git add .
git commit -m "feat: VP2 攻略资料 App 首个版本"
git remote add origin https://github.com/<你的用户名>/vp2-guide.git
git push -u origin main
```

### 2. 等 CI 自动出 APK

推送后进入仓库 **Actions → Build APK**，它会依次：装 JDK 17 → 装 Android SDK 34 → 构建 `assembleRelease` → 上传产物。

构建完成后，在该次运行页面底部 **Artifacts** 里下载 `vp2-guide-apk.zip`，解压得到：

- `app-release.apk`

> `app-release.apk` 用的是固定的正式签名，之后的版本可以直接覆盖升级。
> 如果仓库没有配置签名（见下节第 4 步），release 包会退回 debug 签名，CI 会给出警告。

### 3. 打 tag 发正式 Release

```bash
git tag v1.0.0
git push origin v1.0.0
```

CI 检测到 `v*` tag 会自动创建 GitHub Release，并把 APK 挂到 Release 附件里，别人点一下就能下载安装。

### 4. 配置正式签名（换到自己的仓库时需要做一次）

release 包的固定签名放在仓库 Secret 里，CI 构建时自动还原。没有这 4 个 Secret，release 包就只能用 debug 签名，装了旧版的手机无法覆盖升级。

在本地生成一次 keystore（keystore 和口令不要提交进仓库）：

```bash
keytool -genkey -v -keystore vp2-release.jks -alias vp2 -keyalg RSA -keysize 4096 -validity 10950
base64 -i vp2-release.jks | gh secret set KEYSTORE_BASE64 --repo <你的用户名>/vp2-guide
```

再到仓库 **Settings → Secrets and variables → Actions** 确认下面 4 个 Secret 都已设置：

| Secret 名 | 含义 |
| --- | --- |
| `KEYSTORE_BASE64` | keystore 文件的 base64 内容 |
| `KEYSTORE_PASSWORD` | keystore 口令 |
| `KEY_ALIAS` | 别名（如 `vp2`） |
| `KEY_PASSWORD` | 别名口令 |

`.github/workflows/android.yml` 会在构建前把 `KEYSTORE_BASE64` 还原成文件，并把上面几个值作为环境变量交给 `app/build.gradle.kts`。签名一旦启用就不要更换，否则已安装的用户无法覆盖升级。

### 5. 手机安装

把 APK 传到手机（数据线 / 微信文件传输 / Release 链接直接下载），点击安装，允许「安装未知应用」即可。App 不需要任何权限。

---

## 二、本地构建（可选）

需要 JDK 17 + Android SDK 34。用 Android Studio 打开本目录最省事（会自动补 Gradle wrapper）。

命令行方式：

```bash
gradle wrapper --gradle-version 8.7     # 首次执行，生成 gradlew 与 wrapper jar
./gradlew :app:assembleDebug
# 产物：app/build/outputs/apk/debug/app-debug.apk
```

CI 用的是系统 Gradle（`gradle/actions/setup-gradle`），所以仓库里没有提交 `gradle-wrapper.jar`，只保留了 `gradle/wrapper/gradle-wrapper.properties`。

---

## 三、数据来源与译名说明

- **英灵 / 主角 / 连段 / 机制**：来自本项目自建数据（`tools/build.py`），结论已交叉核对。
- **装备 / 技能 / 封印石**：数据取自日文攻略站「青珠の星々」的 VP2 武器 / 防具 / 饰品 / 技能 / 封印石全表，并与 zapanet、chulip 的同类表逐项对照；CP、符文组合、习得章节、入手途径均为原文数据。
- **译名**：装备与技能的中文名是我按日文原名做的**直译参考**（日文原名并列显示在中文名下方），用于检索与阅读；VP2 无官方中文译名，正式引用时请以日文原名为准。
- **迷宫的 Boss / 敌人 HP、弱点与掉落**取自「青珠の星々」VP2 攻略チャート（chart1–5 + seraphic）的 エネミー 表，用 `tools/parse_dungeons.py` **直接解析站点表格**而不是手抄：30 个地点全覆盖（247 条敌人、200 条宝箱），字段含 LA 掉落与 EXP/OTH。解析器与原始页面快照（`tools/raw/`）都在仓库里，随时可重跑或换站交叉复核；逐迷宫明细见 **[DUNGEON_VERIFY.md](DUNGEON_VERIFY.md)**。敌人名 / LA / 掉落的中文见下一节：**武器·防具·饰品直接用 `equipment.json` 里那套汉化版译名，敌人名与素材名只能直译**。
- **敌人名 / LA / 掉落的中文（v1.9.0）**：三段的依据不一样，别混为一谈——
  ① **装备类**（掉落里的武器/防具/饰品，如 `魔竜の大角`、`屠龙剑`）直接复用 `equipment.json` 里那套**已对齐汉化版**的译名，App 里显示的口径与装备 Tab 完全一致；
  ② **敌人名与素材/消耗品名**只能**直译**——汉化版没有公开过敌人名词表（补丁只汉化文本，没有可检索的名词对照），所以这 226 条是「直译参考」，不是汉化版原文；
  ③ 因此敌人 Tab 是**中文为主、日文原名小字并列**，不覆盖原文；迷宫 Tab 则只显示中文，日文原文留在数据里仅供搜索。
  译名表与解析器在 `tools/enemy_cn.py`（`ENEMY_CN` 226 / `PART_CN` 121 / `ITEM_CN` 约 125 / 装饰前缀 5），`python3 tools/enemy_cn.py` 会自检覆盖率，**当前 226/226 有中文名、掉落串 0 条未翻译片段**。源数据里 `低確率)`、`稲妻のコイン(下半身)プライムエリクサー` 这类截断/缺分隔符的脏串已按异写各记一条处理，解析器按括号配对递归拆。
- **中文译名以 VP2 汉化版为准**：本作没有官方中文版，唯一依据是民间汉化补丁（VP2汉化组，2014-02-05，除战斗外全汉化）。12 个地点（15 条映射）已按汉化版改正（港镇佐鲁迪 / 迪邦 / 其赛那草原 / 柯里安托鲁村 / 塞尔德贝鲁克 / 龙之坟场 / 世界树 / 雷扎德·瓦雷斯之塔 等），映射表在 `tools/name_map.py`，逐条依据与 6 处待确认项见 **[NAMING.md](NAMING.md)**。
- 封印石的「效果栏短标」保留游戏内原文写法（↑/↓/◆/！），「实战建议」一行是我加的，不是攻略站原文。
- 技能名如「アイアンフィスト（铁拳）」「ボディパッセージ（躯体贯通）」保留了英文原名对应的常用叫法，方便对照英文攻略。

## 四、继续补充资料

数据只有一条链路，改完重跑脚本即可，界面代码不用动：

```bash
python3 tools/export_app_data.py      # 内部会 import tools/build.py 并重新生成 assets/data/*.json
git add app/src/main/assets/data && git commit -m "data: 补充 XXX" && git push
```

- **改内容** → 英灵/主角/指南改 `tools/build.py`；装备改 `tools/gear_weapons.py` / `gear_armor.py` / `accessory_data.py`；技能改 `tools/skill_data.py`。改完重跑 `export_app_data.py`。
- **加一件装备** → 在对应数据文件里加一行元组即可，App 自动出现（分类丰富度靠 `*_CATS` 列表）。
- **加字段** → `Models.kt` 中所有字段都有默认值、解析用 `optString`，JSON 缺字段不会崩；新增字段只需在数据类加一行默认值即可。
- **加新的指南块类型**（例如引用块、分隔线）→ 在 `Models.kt` 的 `sealed class Block` 加一个子类，在 `DataParser.blocks()` 加一个 `when` 分支，在 `GuideScreen.RenderBlock()` 加一个渲染分支。

---

## 五、已知限制

- 部分主角（鲁法斯、迪兰、亚琉哲、莉奥妮、雷扎德）目前是**招式简表**，其中莉奥妮只有 1 条占位记录，等资料补齐后在 `tools/build.py` 扩充即可。
- 英灵通常技的 **AP／段数** 以青珠之星为主表，与 gamekouryaku 有出入的 6 招（レゾネイトペイン、スウィープダイブ、ソニックエッジ、スロートシュート、ダブルウインド、フレールクラップ 的表记）在招式备注里标出「他站作 …」，未擅自取平均。
- 弓战士的部分技能习得等级原文未标，脚本按「初」或近似值处理，App 内已注明。
- Eclesis 中 Adonis 的第 9 招原文重复为 Iron Bash，属原始资料问题，已加注而非补写。
- 装备中文名为参考译名（见上节）；饰品里有 152 件「无色」饰品是 +3% 一类的细碎收集品，已完整收录但价值普遍不高，主力其实集中在少数几件（三连纹章、魔龙大角、代谢装置、力量手镯、魔法手镯等）。
- 封印石「違法消しの理」在部分站点写作「異法消しの理」，两者是同一颗石，App 内已注明。
- 封印石的「台座效果」只列了原文明确写出的那几个（如森林遗迹水洼变毒、矿山必被偷袭），没写到的石不代表没有关卡机关。
- 技能「习得率」只是机制描述，没有给出具体百分比——原作是隐藏数值，攻略站也只给出「1～40 场」的区间。

---

## 六、版本记录

- **v1.12.0** — **迷宫 Tab 只显示中文**：Boss 名、攻略要点、关键宝箱、敌人表、封印石都不再显示日文。Boss 名改用敌人图鉴的译名；攻略要点里写成日文的封印石名换成封印石页的写法；19 条取宝箱的走法说明补上直译；敌人弱点改为「火 / 冰 / 雷 / 土 / 圣 / 暗」。日文原文仍保存在数据里，搜索时输入日文也能找到。
- **v1.11.0** — CI 只构建并发布 `app-release.apk`，不再附带 debug 包。
- **v1.10.0** — **关键宝箱中文化**：迷宫页的「关键宝箱 / 道具」改为显示中文（日文原文仍保存在数据里）。译名只使用已有的两套表：装备类沿用装备页的译名，消耗品与素材沿用敌人掉落的直译；另外补了 24 个只在宝箱里出现的道具（各种「心得」、传送石、护身符、矿山钥匙等）的直译，并对照英文维基核对了它们分别是什么物品。括号里的机关说明（爆炸 / 毒气 / 箭矢等）一并译出。以「…」开头的 19 条取宝箱走法说明当时保留日文，v1.12.0 已译出。
- **v1.9.1** — 修正主角团列表的排版：名字、职业标签、英文名改为纵向排列，右侧的离队说明限制宽度并右对齐，名字不再被挤成多行、职业标签不再被挤成竖条。
- **v1.9.0** — **敌人图鉴中文化**：226 只敌人的名字、LA 掉落、普通掉落全部补上中文，UI 改「中文为主 + 日文原名并列」（敌人图鉴与迷宫里的敌人表都改）；搜索中日文都认，掉落串按括号配对解析成「物品（部位）」结构。译名口径分三类：装备类沿用 `equipment.json`（与汉化版一致），敌人名与素材名为**直译参考**并已在界面与 README 标明，不宣称与汉化版逐条对齐。新增 `tools/enemy_cn.py`（226 敌名 / 121 部位 / 约 125 素材 + `drop_cn()` 解析器 + 覆盖率自检）。
- **v1.8.0** — 角色页的界面改动已合入；角色立绘功能已移除，App 不包含版权美术。
- **v1.7.0** — **英灵通常技补全**：`einherjar.json` 每条英灵新增 `moves`（40 人 × 10／6 招 = **360 条**，去重 **53 种**招式），字段含官方英文名、日文原名、中文直译参考、AP、属性、决之技槽增量、说明、**习得 Lv**；招式 Tab 改成「主角团 / 英灵通常技」两套表——英灵侧按**职业 → 角色**两级筛选，「全部」显示该职业总表（习得人数 + Lv 区间），英灵详情页新增「通常技」面板按习得 Lv 排序。数据源：青珠之星（习得 Lv 逐人表）+ gamekouryaku（AP／段数交叉核对）+ VP 英文维基（官方英译名）。
- **v1.6.0** — 界面重排：8 个 Tab 收敛为 **6 个**——「英灵 + 主角团 + 招式」合成「角色」（内部分栏）、「装备 + 技能」合成「装备」（内部分栏）；离队奖励从列表末尾并进各自角色详情（列表只留一个 Lv 标记）；新增**招式总表**，把只存在于角色详情里的 61 条招式摊平成可搜索、可按角色筛选的清单。
- **v1.5.0** — 新增「敌人」Tab（226 只去重图鉴，按弱点筛选 + LA 掉落反查）；主角团补「又名」并列（艾丽希亚／爱莉夏、理查德·瓦雷斯／雷扎德 等），并说明人物名无汉化版原文可依。
- **v1.4.0** — 迷宫数据全部改为「解析攻略站表格」而非手写：30/30 地点已核对，敌人 39→**247** 条、宝箱→**200** 条，新增 LA 掉落 / EXP / OTH 字段与多层 Boss 分层标注；连自己上一版记错的 4 处（溪谷 HP、森林遗迹 Boss、比弗罗斯特 Boss、SG 各层 Boss）一并修正。新增 `parse_dungeons.py` 与 `DUNGEON_VERIFY.md`。
- **v1.3.0** — 译名对齐 VP2 汉化版（12 个地点译名改正，旧译名保留为搜索别名，`preflight.py` 增加译名一致性校验）；新增「迷宫」Tab：30 处地点按章节（含炽天使之门）列出，每处含 Boss、关键宝箱与打法、可招战魂、该迷宫封印石、主要敌人表与攻略要点；敌人表已核对的 6 个迷宫标「已核」，其余标「待核」只列已证信息（另加预检强制校验，防止未核对数值混入）。封印石与英灵不再重复维护，由导出脚本按「原产地 / 所在地」自动挂到迷宫下（37 行代码换来 66 颗石 + 40 名英灵零遗漏，预检会对比总数）。`preflight.py` 增加迷宫四项校验（数量/去重/HP 为数字/归属完整性）。底部导航扩为 7 项。

- **v1.2.0** — 新增「封印石」Tab（66 颗全表 + 机制分页）；「招式」与「机制」合并为「指南」Tab 内部分栏，底部导航保持 6 项。
- **v1.1.0** — 新增「装备」与「技能」两个 Tab：597 件装备全表、50 个技能全表与技能系统说明；底部导航扩为 6 个 Tab。
- **v1.0.0** — 首个版本：英灵图鉴（40）、主角团（10 + 8 条离队奖励）、招式指南（5 节）、系统机制（3 节）；全离线、零权限。
