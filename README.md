# 北欧女神 2（Valkyrie Profile 2）攻略资料 App

把《北欧女神 2：希尔梅莉亚》的中文攻略资料（40 名英灵、主角团档案、招式数据、连段与系统机制）做成一款**完全离线**的安卓 App。

- 语言：Kotlin + Jetpack Compose（Material 3，纯原生）
- 数据：随包内置 JSON（`app/src/main/assets/data/`），**无网络权限**，装完即用
- 构建：GitHub Actions 云端出包，手机上直接装 APK

---

## 功能

| Tab | 内容 |
| --- | --- |
| **英灵** | 40 名战魂图鉴。支持「中文名 / 英文名 / 日文名 / 迷宫名」搜索 + 职业筛选（轻战士 / 重战士 / 弓战士 / 魔术师）。点开看：生卒年、遗物所在与位置、出现率、初始技能、属性抗性、大魔法、解放后所在、三段解放回馈（第 4 章前 / 第 5 章后 / 红莲开放后）与点评 |
| **主角团** | 10 名剧情角色卡片 + 8 条离队奖励（附二周目 +5 级门槛说明）。点开看：加入 / 离队时点、专属决之技（Soul Crush）、档案、台词，以及逐条招式卡（AP、热量×段数、命中的击倒/浮空效果、附加效果、点评） |
| **装备** | **597 件装备图鉴**：武器 114（剑 36 / 大剑 26 / 弓 24 / 杖 17 / 枪 5 / 拳套 5 / 透器 1）、防具 97（头 23 / 体 40 / 腕 17 / 脚 17）、饰品 386（含 152 件无色饰品与 12 件合成素材）。12 个分类 Chip 筛选 + 全文搜索（名称 / 效果 / 入手地点），每条标出符文色（赤·青·緑·无色）、面板数值、特殊效果与入手途径 |
| **技能** | **50 个技能全表**：按能力 / 攻击 / 防御 / 暴击 / 反应 5 类筛选，每个技能标出 CP、可习得章节、所需符文组合、效果与实战用法。顶部完整讲清技能系统：符文怎么拼、link 与同色、习得率公式、CP 上限表（Lv40 封顶 12）、全技能约需 23 次组合 |
| **封印石** | **66 颗全表 / 14 个迷宫**：每颗标出返還所需魔晶石 COST（按档位配色的胶囊）、原产地、游戏内效果栏原文短标（↑有利 / ↓不利 / ◆属性变化 / ！特殊）、带【P】持有 /【战】战斗 /【台】台座 三档差异的完整效果，外加我的实战取舍建议。另有「机制」分页：效果范围四态、台座覆盖与断开规则、能带几颗、3 个封陣器入手点、泉的返還与引出、魔晶石 80 上限与刷法 |
| **迷宫** | **30 处地点全清单 / 6 章 + 炽天使之门**：每处含 Boss、关键宝箱与入手方法、可招战魂（自动挂上遗物名与职业）、该迷宫的封印石（自动挂上 COST）、主要敌人表（名称／HP／弱点／值得刷的掉落）、攻略要点。章节 Chip 筛选 + 全文搜索（地点／Boss／宝箱／敌人／英灵都能搜），卡片点开即展开。**已逐条抓到敌人表的 6 个第 3 章迷宫标「已核」，其余标「待核」并只列已证信息**——见下节说明 |
| **指南** | 内部分两栏：**战斗与连段**（5 节：四条底层规则、决之技连锁的热度与顺位、宝石与 AP 续航、可照抄的连段模板、把连段变长的六个手段）／**系统机制**（3 节：英灵的物质化与随机、解放与回馈、一周目要点） |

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
│   │   ├── dungeons.json             #   30 处地点 + 39 条敌人 + 归属石/英灵
│   │   └── guide.json                #   8 个指南章节（combat 5 + system 3）
│   ├── java/com/vp2/guide/
│   │   ├── MainActivity.kt           # Scaffold + 底部 7 Tab + 详情页状态 + 返回键处理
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
│   ├── dungeon_data.py               # 迷宫 30 条 + 已核对敌人 39 条 + 攻略要点
│   ├── name_map.py                   # 译名映射（旧写法 → VP2 汉化版写法）+ 依据注释
│   ├── preflight.py                  # 本地预检（JSON + Kotlin 静态，CI 也会跑）
│   └── export_app_data.py            # 以上全部 → assets/data/*.json
└── .github/workflows/android.yml     # CI：构建 debug/release APK，打 tag 自动发 Release
```

依赖只有 Compose 官方库（`compose-bom 2024.09.03` + `activity-compose`），没有 Hilt / Room / Retrofit / Navigation，也没有网络权限——**尽可能少的东西会坏**。

技术细节见 [ARCHITECTURE.md](ARCHITECTURE.md)。

---

> 沙箱与本地都没有 Android SDK 的读者，请先看 **[PUSH_CHECKLIST.md](PUSH_CHECKLIST.md)**：里面有推仓库前必跑的预检脚本、首次编译最可能撞上的 5 个问题与对策。
> 预检命令：`python3 tools/preflight.py`（当前状态：通过，0 错误 0 提示）。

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

推送后进入仓库 **Actions → Build APK**，它会依次：装 JDK 17 → 装 Android SDK 34 → 构建 `assembleDebug` 与 `assembleRelease` → 上传产物。

构建完成后，在该次运行页面底部 **Artifacts** 里下载 `vp2-guide-apk.zip`，解压得到：

- `app-debug.apk`
- `app-release.apk`

> 两个都能直接装。默认没有配置正式签名时，release 包会**复用 debug 签名**，所以仍然是可安装的 APK（只是不适合上架 Google Play）。

### 3. 打 tag 发正式 Release

```bash
git tag v1.0.0
git push origin v1.0.0
```

CI 检测到 `v*` tag 会自动创建 GitHub Release，并把 APK 挂到 Release 附件里，别人点一下就能下载安装。

### 4.（可选）换成你自己的正式签名

在本地生成一次 keystore：

```bash
keytool -genkey -v -keystore vp2-release.jks -alias vp2 -keyalg RSA -keysize 2048 -validity 10000
```

把 `vp2-release.jks` 用 base64 存进仓库 Secret，并设置 4 个环境变量（仓库 **Settings → Secrets and variables → Actions**）：

| 变量名 | 含义 |
| --- | --- |
| `KEYSTORE_FILE` | keystore 文件路径（CI 里先 `base64 -d` 落盘再指向它） |
| `KEYSTORE_PASSWORD` | keystore 口令 |
| `KEY_ALIAS` | 别名（如 `vp2`） |
| `KEY_PASSWORD` | 别名口令 |

`app/build.gradle.kts` 读到 `KEYSTORE_FILE` 就自动切换到正式签名，读不到就用 debug 签名。对应的 CI 步骤示例：

```yaml
      - name: Decode keystore
        if: ${{ secrets.KEYSTORE_BASE64 != '' }}
        run: echo "${{ secrets.KEYSTORE_BASE64 }}" | base64 -d > $RUNNER_TEMP/vp2.jks
        # 并在 Build 步骤注入 env: KEYSTORE_FILE: ${{ runner.temp }}/vp2.jks ...
```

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
- **迷宫的 Boss / 敌人 HP、弱点与掉落**取自「青珠の星々」VP2 迷宫页（chart/*.html）的 エネミー 表，逐张核对；目前第 3 章有 6 个迷宫已抓齐完整表（39 条敌人，标「已核」），其余迷宫在 App 里标「待核」，**只列已核对的地点／商店／Boss 名／封印石／可招战魂五项**，不凭记忆补敌人 HP 与宝箱清单（`preflight.py` 会强制这一点：标待核却带敌人表就报错）。补抓 chart1/3/4/5 与 seraphic 后即可填满。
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
- 弓战士的部分技能习得等级原文未标，脚本按「初」或近似值处理，App 内已注明。
- Eclesis 中 Adonis 的第 9 招原文重复为 Iron Bash，属原始资料问题，已加注而非补写。
- 装备中文名为参考译名（见上节）；饰品里有 152 件「无色」饰品是 +3% 一类的细碎收集品，已完整收录但价值普遍不高，主力其实集中在少数几件（三连纹章、魔龙大角、代谢装置、力量手镯、魔法手镯等）。
- 封印石「違法消しの理」在部分站点写作「異法消しの理」，两者是同一颗石，App 内已注明。
- 封印石的「台座效果」只列了原文明确写出的那几个（如森林遗迹水洼变毒、矿山必被偷袭），没写到的石不代表没有关卡机关。
- 技能「习得率」只是机制描述，没有给出具体百分比——原作是隐藏数值，攻略站也只给出「1～40 场」的区间。

---

## 六、版本记录

- **v1.3.0** — 译名对齐 VP2 汉化版（12 个地点译名改正，旧译名保留为搜索别名，`preflight.py` 增加译名一致性校验）；新增「迷宫」Tab：30 处地点按章节（含炽天使之门）列出，每处含 Boss、关键宝箱与打法、可招战魂、该迷宫封印石、主要敌人表与攻略要点；敌人表已核对的 6 个迷宫标「已核」，其余标「待核」只列已证信息（另加预检强制校验，防止未核对数值混入）。封印石与英灵不再重复维护，由导出脚本按「原产地 / 所在地」自动挂到迷宫下（37 行代码换来 66 颗石 + 40 名英灵零遗漏，预检会对比总数）。`preflight.py` 增加迷宫四项校验（数量/去重/HP 为数字/归属完整性）。底部导航扩为 7 项。

- **v1.2.0** — 新增「封印石」Tab（66 颗全表 + 机制分页）；「招式」与「机制」合并为「指南」Tab 内部分栏，底部导航保持 6 项。
- **v1.1.0** — 新增「装备」与「技能」两个 Tab：597 件装备全表、50 个技能全表与技能系统说明；底部导航扩为 6 个 Tab。
- **v1.0.0** — 首个版本：英灵图鉴（40）、主角团（10 + 8 条离队奖励）、招式指南（5 节）、系统机制（3 节）；全离线、零权限。
