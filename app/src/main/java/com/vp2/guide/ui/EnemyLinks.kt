package com.vp2.guide.ui

import androidx.compose.foundation.text.ClickableText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.TextUnit
import com.vp2.guide.data.Enemy

/** 入手途径文本的一段：enemyName 非空表示该段是可点击的怪物名（值为敌人图鉴的 nameCn） */
data class GetPiece(val text: String, val enemyName: String?)

/**
 * 拼出武器 / 装备的「入手途径」里的「落：怪物（迷宫）」文字，并把能对上敌人图鉴的怪物名做成可点击。
 * 攻略站写的怪物名和敌人图鉴的中文名经常有出入（如 アリューゼ＝亚琉哲、アース神族＝阿萨神族），
 * 所以匹配用别名表 + 去掉【稀有标记】前缀 + 括号里的地点/部位后缀；对不上时保持纯文本，不硬链。
 */
object EnemyMatcher {
    /** 入手途径里的写法 → 敌人图鉴写法 */
    private val ALIAS = mapOf(
        "阿瑟神族" to "阿萨神族",
        "伊瑟莉亚女王" to "伊塞莉亚女王",
        "被甩掉的跟踪狂" to "被甩的跟踪狂",
        "穿长袜的乌尔" to "穿及膝袜的乌尔",
        "阿留泽" to "亚琉哲",
        "蜥蜴人" to "鳄鱼战士",
        "マスカリティストーカー" to "四手巨人",
        "エヴォルブ" to "进化体"
    )

    /** 入手途径里的地点写法 → 迷宫表写法 */
    private val LOC_ALIAS = mapOf(
        "奥杜拉水神殿" to "奥杜拉水上神殿",
        "彩虹桥" to "比弗罗斯特"
    )

    private val BRACKET_PREFIX = Regex("^【[^】]*】\\s*")

    private fun strip(s: String): String = s.replace(BRACKET_PREFIX, "").replace("！", "").trim()

    private fun baseName(s: String): String =
        strip(s).substringBefore("(").substringBefore("（").trim()

    private fun normKana(s: String): String = s.replace("ヴ", "ブ").replace("・", "")

    /** 按怪物名 + 可选的位置/部位，找敌人图鉴里的条目；可能多个（如 进化体(1)/(2)） */
    fun resolve(rawName: String, loc: String?, enemies: List<Enemy>): List<Enemy> {
        val name = rawName.trim()
        if (name.isEmpty()) return emptyList()
        val base = strip(ALIAS[name] ?: name)
        var cands = enemies.filter {
            strip(it.nameCn) == base || strip(it.name) == base ||
                baseName(it.nameCn) == base || baseName(it.name) == base ||
                normKana(strip(it.name)) == normKana(base)
        }
        if (cands.isEmpty()) return emptyList()
        if (loc.isNullOrBlank()) return cands
        val parts = loc.split("／", "/", "・", " ").map { it.trim() }.filter { it.isNotEmpty() }
        val narrowed = cands.filter { e ->
            parts.any { p ->
                val lp = LOC_ALIAS[p] ?: p
                val dkey = lp.split("第").first().trim()
                e.nameCn.contains(p) || e.name.contains(p) ||
                    e.dungeons.any { d -> d.contains(dkey) || dkey.contains(d) }
            }
        }
        // 地点/部位一个都对不上时保留原候选：攻略站常把同一条记到不同层，名字对上了就算
        return if (narrowed.isNotEmpty()) narrowed else cands
    }

    /** 从「入手途径」文本里解析出掉落该物品的怪物（只认「落：」片段） */
    fun dropsFromGet(get: String, enemies: List<Enemy>): List<Enemy> {
        val out = ArrayList<Enemy>()
        for (seg in EnemyGetLinker.splitTop(get)) {
            if (!seg.startsWith("落：")) continue
            for (tok in EnemyGetLinker.splitTop(seg.removePrefix("落："))) {
                if (tok == "／" || tok == "/") continue
                val lp = tok.indexOfFirst { it == '（' || it == '(' }
                val name = if (lp < 0) tok else tok.substring(0, lp)
                val loc = if (lp < 0) null else tok.substring(lp).trim('（', '）', '(', ')')
                for (e in resolve(name, loc, enemies)) {
                    if (out.none { it.nameCn == e.nameCn }) out.add(e)
                }
            }
        }
        return out
    }
}

object EnemyGetLinker {
    /** 按顶层 ／ / 切分（括号里的不切），分隔符本身也保留为独立片段 */
    fun splitTop(s: String): List<String> {
        val out = ArrayList<String>()
        val buf = StringBuilder()
        var depth = 0
        for (ch in s) {
            if (ch == '（' || ch == '(') depth++
            else if ((ch == '）' || ch == ')') && depth > 0) depth--
            if (depth == 0 && (ch == '／' || ch == '/')) {
                out.add(buf.toString())
                out.add(ch.toString())
                buf.setLength(0)
            } else {
                buf.append(ch)
            }
        }
        out.add(buf.toString())
        return out
    }

    /** 把「落：A／B」这类片段拆成可点击的怪物名；其它片段原样返回 */
    fun split(text: String, enemies: List<Enemy>): List<GetPiece> {
        val out = ArrayList<GetPiece>()
        var inDrop = false
        for (seg in splitTop(text)) {
            if (seg == "／" || seg == "/") {
                out.add(GetPiece(seg, null))
                continue
            }
            if (seg.startsWith("落：")) {
                inDrop = true
                out.add(GetPiece("落：", null))
                emitToken(seg.removePrefix("落："), enemies, out)
                continue
            }
            val other = seg.startsWith("店：") || seg.startsWith("宝：") || seg.startsWith("得：") ||
                seg.startsWith("EV：") || seg.startsWith("◇")
            if (inDrop && !other && seg.isNotBlank()) {
                emitToken(seg, enemies, out)
            } else {
                if (other) inDrop = false
                out.add(GetPiece(seg, null))
            }
        }
        return out
    }

    private fun emitToken(tok: String, enemies: List<Enemy>, out: MutableList<GetPiece>) {
        val lp = tok.indexOfFirst { it == '（' || it == '(' }
        if (lp < 0) {
            val hit = EnemyMatcher.resolve(tok.trim(), null, enemies).firstOrNull()
            out.add(GetPiece(tok, hit?.nameCn))
            return
        }
        val name = tok.substring(0, lp)
        val rest = tok.substring(lp)
        val loc = rest.trim('（', '）', '(', ')')
        val hit = EnemyMatcher.resolve(name.trim(), loc, enemies).firstOrNull()
        out.add(GetPiece(name, hit?.nameCn))
        out.add(GetPiece(rest, null))
    }
}

/** 入手途径文字：可点的怪物名标成金色下划线，点击跳敌人详情 */
@Composable
fun LinkedGetText(
    text: String,
    enemies: List<Enemy>,
    color: Color,
    fontSize: TextUnit,
    lineHeight: TextUnit,
    onEnemy: (Enemy) -> Unit,
    modifier: Modifier = Modifier
) {
    val enemyByName = remember(enemies) { enemies.associateBy { it.nameCn } }
    val pieces = remember(text, enemies) { EnemyGetLinker.split(text, enemies) }
    val annotated = remember(pieces) {
        buildAnnotatedString {
            for (p in pieces) {
                val target = p.enemyName
                if (target != null) {
                    pushStringAnnotation("enemy", target)
                    withStyle(
                        SpanStyle(
                            color = Gold,
                            fontWeight = FontWeight.Medium,
                            textDecoration = TextDecoration.Underline
                        )
                    ) { append(p.text) }
                    pop()
                } else {
                    append(p.text)
                }
            }
        }
    }
    ClickableText(
        text = annotated,
        style = TextStyle(color = color, fontSize = fontSize, lineHeight = lineHeight),
        modifier = modifier,
        onClick = { offset ->
            val anns = annotated.getStringAnnotations(tag = "enemy", start = offset, end = offset)
            val target = anns.firstOrNull()?.item ?: return@ClickableText
            enemyByName[target]?.let(onEnemy)
        }
    )
}
