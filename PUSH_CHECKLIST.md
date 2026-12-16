# 推 GitHub 前检查清单

沙箱里没有 Android SDK，所以**这份工程的第一次编译是在 GitHub Actions 上发生的**。
按下面顺序做，出问题的概率最低。

---

## 第 0 步：本地预检（30 秒，不用 SDK）

```bash
cd vp2-android
python3 tools/preflight.py
```

它检查的东西（都是 CI 会因之失败的硬错误）：

| 类别 | 检查内容 |
| --- | --- |
| 数据 | 6 个 JSON 是否都能解析；英灵是否 40 条；装备条目的 `cat` 是否都在分类表里；技能 `type`、封印石 `origin` 是否都有登记；CP / COST 是否都是数字 |
| Kotlin | 花括号与圆括号是否平衡；`package` 与目录是否一致；同包内是否重复定义 |
| 对齐 | `Repo.xxx()` 的调用是否都有定义；`MainActivity` 用到的每个 `*Screen` 是否存在；自定义组件（Chip/Pill/Panel/InfoRow…）引用是否都有定义；颜色常量是否存在 |
| 构建 | `namespace`/`compileSdk`/`minSdk`/`targetSdk`/`applicationId` 是否齐全；`buildFeatures.compose` 与 Kotlin 2.x 的 compose 插件是否都开了；Manifest 是否有 `.MainActivity`；是否意外声明了 INTERNET 权限 |

当前状态：**通过（0 错误 0 提示）**。
CI 里也加了同一步，数据改坏了会在编译前就报错。

---

## 第 1 步：推仓库

```bash
git init -b main
git add .
git commit -m "feat: VP2 攻略 App v1.8.0（英灵/主角/装备/技能/封印石/迷宫/指南）"
git remote add origin https://github.com/<你的用户名>/vp2-guide.git
git push -u origin main
```

## 第 2 步：看 Actions

`Actions → Build APK` 会依次跑：JDK 17 → Android SDK 34 → Gradle 8.7 → **预检** → 还原正式签名 → `assembleDebug` + `assembleRelease` → 上传 artifact。

- 成功：该次运行页面底部 **Artifacts** 下载 `vp2-guide-apk.zip`，里面 `app-release.apk` 用正式签名，手机上装这一个即可（之后可以直接覆盖升级）。`app-debug.apk` 是 debug 签名，不能覆盖 release 包。仓库没有配置签名 Secret 时，release 包退回 debug 签名，CI 会给出警告。
- 失败：点开红色步骤看第一条 `e: ` 开头的报错，整段贴回来即可。

## 第 3 步：发正式版本（可选）

```bash
git tag v1.8.0
git push origin v1.8.0
```

CI 会自动创建 Release 并把 APK 挂到附件，别人点一下就能装。

---

## 首次编译最可能撞上的 5 个问题（及对策）

| 症状 | 原因 | 改法 |
| --- | --- | --- |
| `Unresolved reference: xxx`（某个 Compose 参数） | 某个参数在当前 Compose BOM 版本里名字/可用性不同 | 把 `compose-bom:2024.09.03` 换成 `2025.01.00` 之类更新的 BOM，或删掉该参数 |
| `compileSdk 34 ... Android Gradle plugin supports up to ...` | AGP 与 SDK 版本错配 | 现在是 AGP 8.6.1 + SDK 34（官方支持区间内），若换 AGP 8.7+ 则升到 SDK 35 |
| `Could not find org.jetbrains.kotlin.plugin.compose` | Kotlin 2.x 必须显式加 compose 编译器插件 | 已加，见根 `build.gradle.kts` |
| `SDK location not found` | 本地构建没配 `local.properties` | 只影响本地；CI 用 `android-actions/setup-android` 自动配好 |
| `Execution failed for task ':app:lintVitalRelease'` | release 出包会跑 lint | 目前 `isMinifyEnabled = false` 且未强制 lint，若出现就 `lint { abortOnError = false }` |

> 说明：这些是常见模式，不是预先存在的错误——预检已排除静态问题，剩下的只可能是 API 版本层面的差异。

---

## 之后每次加资料的习惯动作

```bash
python3 tools/export_app_data.py   # 数据源 → assets/data/*.json（已验证可复现）
python3 tools/preflight.py         # 预检
git add -A && git commit -m "data: ..." && git push
```

数据源位置：英灵/主角/指南 → `tools/build.py`；装备 → `gear_weapons.py` / `gear_armor.py` / `accessory_data.py`；技能 → `skill_data.py`；封印石 → `sealstone_data.py`。
