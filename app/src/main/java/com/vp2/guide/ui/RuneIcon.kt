package com.vp2.guide.ui

import android.graphics.BitmapFactory
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * 符文图标：基于 ffsky VP2 符文一览页 (rone.htm) 的原版 28x28 图标。
 * 三色系（青/赤/緑）× 20 类（斩/殴/穿/头/体/足/腕/炎/冰/雷/土/圣/暗/治/强/弱/发/炼/反/创），
 * 资源放在 assets/runes/<编号>.gif。
 */

private val RUNE_ALIAS = mapOf(
    "红" to "赤", "蓝" to "青", "緑" to "绿", "聖" to "圣",
    "炎" to "火", "氷" to "冰", "闇" to "暗",
    "頭" to "头", "腳" to "脚", "發" to "发", "強" to "强", "弱" to "弱",
    "煉" to "炼", "創" to "创"
)

fun runeDisplayName(token: String): String = RUNE_ALIAS[token.trim()] ?: token.trim()

/** 颜色系 key：青/赤/绿（统一后） */
private fun colorKey(token: String): String? = when (runeDisplayName(token)) {
    "青" -> "青"
    "赤" -> "赤"
    "绿" -> "绿"
    else -> null
}

/** 类目 key（统一后）-> 页面图标编号后缀查表用的规范名 */
private fun catKey(token: String): String? = when (runeDisplayName(token)) {
    "斩" -> "斩"
    "殴" -> "殴"
    "穿" -> "穿"
    "头" -> "头"
    "体" -> "体"
    "足", "脚" -> "足"
    "腕" -> "腕"
    "火" -> "火"
    "冰" -> "冰"
    "雷" -> "雷"
    "土" -> "土"
    "圣" -> "圣"
    "暗" -> "暗"
    "治" -> "治"
    "强" -> "强"
    "弱" -> "弱"
    "发" -> "发"
    "炼" -> "炼"
    "反" -> "反"
    "创" -> "创"
    else -> null
}

// ffsky rone.htm: (color, category) -> gif number
private val RUNE_GIF: Map<String, Map<String, String>> = mapOf(
    "青" to mapOf(
        "斩" to "10", "殴" to "16", "穿" to "19", "头" to "05", "体" to "06", "足" to "04",
        "腕" to "03", "火" to "08", "冰" to "13", "雷" to "09", "土" to "18", "圣" to "12",
        "暗" to "17", "治" to "01", "强" to "07", "弱" to "02", "发" to "11", "炼" to "14",
        "反" to "15", "创" to "20"
    ),
    "赤" to mapOf(
        "斩" to "22", "殴" to "39", "穿" to "23", "头" to "32", "体" to "21", "足" to "24",
        "腕" to "33", "火" to "30", "冰" to "37", "雷" to "27", "土" to "38", "圣" to "34",
        "暗" to "29", "治" to "26", "强" to "28", "弱" to "40", "发" to "25", "炼" to "36",
        "反" to "31", "创" to "35"
    ),
    "绿" to mapOf(
        "斩" to "60", "殴" to "45", "穿" to "52", "头" to "47", "体" to "44", "足" to "49",
        "腕" to "42", "火" to "43", "冰" to "55", "雷" to "56", "土" to "58", "圣" to "59",
        "暗" to "57", "治" to "54", "强" to "41", "弱" to "46", "发" to "53", "炼" to "50",
        "反" to "48", "创" to "51"
    )
)

/** 从一串符文 token 里推断色系（用于技能：token 只有类目，颜色由技能 color 提供） */
fun inferRuneColor(tokens: List<String>, fallbackAccent: Color? = null): String? {
    for (t in tokens) {
        colorKey(t)?.let { return it }
    }
    // fallback by accent color
    return when (fallbackAccent) {
        Color(0xFF8FD0FF) -> "青"
        Color(0xFFFF8F6B) -> "赤"
        Color(0xFFA9E08A) -> "绿"
        else -> null
    }
}

/** 解析单个 token 的图标资源路径（assets/runes/NN.gif），若无法对应则 null */
fun runeAssetPath(token: String, contextColor: String?): String? {
    val name = runeDisplayName(token)
    val ck = colorKey(name)
    val cat = catKey(name)
    if (cat != null) {
        val color = ck ?: contextColor
        val num = color?.let { RUNE_GIF[it]?.get(cat) } ?: return null
        return "runes/$num.gif"
    }
    // 纯颜色 token：没有单独图标，返回 null（用色块表示）
    return null
}

fun runeTokenColor(token: String, accent: Color = Gold): Color = when (runeDisplayName(token)) {
    "赤" -> Color(0xFFFF8F6B)
    "青" -> Color(0xFF8FD0FF)
    "绿" -> Color(0xFFA9E08A)
    "无色", "素材" -> Color(0xFFB9A6D8)
    "火" -> Color(0xFFFF8F6B)
    "冰" -> Color(0xFF8FD0FF)
    "雷" -> Color(0xFFFFD479)
    "土" -> Color(0xFFA9E08A)
    "圣" -> Color(0xFFE8EEF8)
    "暗" -> Color(0xFFC7A6FF)
    else -> accent
}

/** 单个符文图标：优先用 ffsky 原版 gif，纯颜色/未知则用色块圆点 */
@Composable
fun RuneIcon(
    token: String,
    tint: Color,
    size: Dp = 14.dp,
    modifier: Modifier = Modifier,
    contextColor: String? = null
) {
    val path = remember(token, contextColor) { runeAssetPath(token, contextColor) }
    val context = LocalContext.current
    val bitmap = remember(path) {
        if (path == null) null else try {
            context.assets.open(path).use { BitmapFactory.decodeStream(it)?.asImageBitmap() }
        } catch (_: Throwable) { null }
    }
    if (bitmap != null) {
        Image(
            bitmap = bitmap,
            contentDescription = runeDisplayName(token),
            modifier = modifier.size(size)
        )
    } else {
        // 纯颜色 token / 无色 / 素材：小色块
        val name = runeDisplayName(token)
        Surface(
            shape = RoundedCornerShape(3.dp),
            color = tint.copy(alpha = 0.85f),
            border = BorderStroke(1.dp, tint.copy(alpha = 0.95f)),
            modifier = modifier.size(size)
        ) {
            // empty colored square as color indicator
        }
    }
}

/**
 * 一个符文胶囊：仅显示原版图标（ffsky GIF / 色块回退）。
 * 文本标签已去掉，因为原版图标本身已足够辨识，且同一行并列多枚时更紧凑；可访问性名称仍由 RuneIcon.contentDescription 保留。
 */
@Composable
fun RuneChip(
    token: String,
    accent: Color = Gold,
    modifier: Modifier = Modifier,
    contextColor: String? = null,
    onClick: (() -> Unit)? = null,
    iconSize: Dp = 14.dp
) {
    val name = runeDisplayName(token)
    val t = runeTokenColor(name, accent)
    val resolvedContext = contextColor ?: colorKey(name)
    Surface(
        shape = RoundedCornerShape(50),
        color = t.copy(alpha = 0.12f),
        border = BorderStroke(1.dp, t.copy(alpha = 0.45f)),
        modifier = if (onClick != null) modifier.heightIn(min = 48.dp).clickable { onClick() } else modifier
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 3.dp, vertical = 2.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            RuneIcon(token = name, tint = t, size = iconSize, contextColor = resolvedContext)
        }
    }
}

/**
 * 一串符文（「赤·斩」「体·炎·氷·土·雷」）逐 token 画成胶囊。
 *
 * 先用全部 token 推断色系（纯色 token 如「赤/青/緑/无色/素材」只承担色系上下文，不单独成图标），
 * 再只渲染能映射到 ffsky 原版 GIF 的 token：颜色信息已被对应图标本身表达，重复画色块会造成冗余；
 * 而纯色/素材类装备本就没有符号图标，强行画色块反而误导为“有符文”。无可渲染 token 时整行留空。
 */
@Composable
fun RuneRow(
    runes: String,
    accent: Color = Gold,
    modifier: Modifier = Modifier,
    onToken: ((String) -> Unit)? = null,
    iconSize: Dp = 14.dp
) {
    val tokens = runes.split("·", "　", " ").map { it.trim() }.filter { it.isNotEmpty() }
    val ctxColor = inferRuneColor(tokens, accent)
    val renderable = tokens.filter { runeAssetPath(runeDisplayName(it), ctxColor) != null }
    Row(modifier = modifier, verticalAlignment = Alignment.CenterVertically) {
        renderable.forEachIndexed { i, tok ->
            if (i > 0) Spacer(Modifier.width(4.dp))
            RuneChip(
                tok, accent, contextColor = ctxColor,
                onClick = onToken?.let { cb -> { cb(tok) } },
                iconSize = iconSize
            )
        }
    }
}
