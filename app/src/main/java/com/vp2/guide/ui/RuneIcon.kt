package com.vp2.guide.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlin.math.cos
import kotlin.math.sin

/**
 * 符文的形状：装备的「赤·斩」「体·炎」这类标签原来只有文字，这里给每个符文 token
 * 画一个对应轮廓（斩＝弯刀弧、穿＝箭穿竖线、治＝十字、强/弱＝上/下箭头、属性＝火焰/冰晶/山/雷/圣光/月牙…），
 * 让颜色、种类、属性一眼可分。不依赖图片资源。
 */

// 同一符文在不同数据源里有不同写法：武器用「红/蓝」，饰品用「赤/青/緑/聖/闇」，
// 技能里「圣」是简体。界面统一成简体中文写法（红→赤、蓝→青、緑→绿、聖→圣、炎→火、氷→冰、闇→暗）。
private val RUNE_ALIAS = mapOf(
    "红" to "赤", "蓝" to "青", "緑" to "绿", "聖" to "圣",
    "炎" to "火", "氷" to "冰", "闇" to "暗"
)

/** 统一后的符文名（简体中文写法），用于显示与形状分派 */
fun runeDisplayName(token: String): String = RUNE_ALIAS[token.trim()] ?: token.trim()

/** 单个符文 token 的颜色：颜色类 / 属性类各有固定色，种类类用传入的强调色 */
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

/** 单个符文的形状图标 */
@Composable
fun RuneIcon(token: String, tint: Color, size: Dp = 13.dp, modifier: Modifier = Modifier) {
    Canvas(modifier = modifier.size(size)) {
        drawRuneGlyph(token, tint)
    }
}

/** 一个符文胶囊：形状图标 + 中文名 */
@Composable
fun RuneChip(token: String, accent: Color = Gold, modifier: Modifier = Modifier) {
    val name = runeDisplayName(token)
    val t = runeTokenColor(name, accent)
    Surface(
        shape = RoundedCornerShape(50),
        color = t.copy(alpha = 0.12f),
        border = BorderStroke(1.dp, t.copy(alpha = 0.45f)),
        modifier = modifier
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 6.dp, vertical = 1.5.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            RuneIcon(token = name, tint = t, size = 13.dp)
            Spacer(Modifier.width(3.dp))
            Text(text = name, color = t, fontSize = 10.sp)
        }
    }
}

/** 一串符文（「赤·斩」「体·炎·氷·土·雷」）逐 token 画成胶囊 */
@Composable
fun RuneRow(runes: String, accent: Color = Gold, modifier: Modifier = Modifier) {
    val tokens = runes.split("·", "　", " ").map { it.trim() }.filter { it.isNotEmpty() }
    Row(modifier = modifier, verticalAlignment = Alignment.CenterVertically) {
        tokens.forEachIndexed { i, tok ->
            if (i > 0) Spacer(Modifier.width(4.dp))
            RuneChip(tok, accent)
        }
    }
}

private fun DrawScope.drawRuneGlyph(token: String, tint: Color) {
    val s = size.minDimension
    val fill = tint.copy(alpha = 0.24f)
    val sw = s * 0.10f
    val stroke = Stroke(width = sw, cap = StrokeCap.Round, join = StrokeJoin.Round)
    fun o(x: Float, y: Float) = Offset(x * s, y * s)
    fun sz(w: Float, h: Float) = Size(w * s, h * s)
    fun line(x1: Float, y1: Float, x2: Float, y2: Float, color: Color = tint, w: Float = sw) {
        drawLine(color, o(x1, y1), o(x2, y2), strokeWidth = w, cap = StrokeCap.Round)
    }
    fun path(block: Path.() -> Unit): Path = Path().apply(block)
    fun fillStroke(p: Path) {
        drawPath(p, fill)
        drawPath(p, tint, style = stroke)
    }
    fun diamond(): Path = path {
        moveTo(0.5f * s, 0.08f * s); lineTo(0.90f * s, 0.5f * s)
        lineTo(0.5f * s, 0.92f * s); lineTo(0.10f * s, 0.5f * s); close()
    }
    fun rays(cx: Float, cy: Float, r1: Float, r2: Float, count: Int, startDeg: Float = 0f) {
        for (k in 0 until count) {
            val a = Math.toRadians((startDeg + 360f * k / count).toDouble())
            val c = cos(a).toFloat(); val sn = sin(a).toFloat()
            line(cx + c * r1, cy + sn * r1, cx + c * r2, cy + sn * r2, w = sw * 0.8f)
        }
    }

    when (runeDisplayName(token)) {
        // ── 颜色：菱形宝石 ──────────────────────────────
        "赤", "青", "绿" -> drawPath(diamond(), tint.copy(alpha = 0.85f))
        "无色" -> drawPath(diamond(), tint, style = stroke)
        "素材" -> {
            drawPath(diamond(), tint, style = stroke)
            drawCircle(tint, radius = s * 0.09f, center = o(0.5f, 0.5f))
        }
        // ── 种类 ──────────────────────────────────────
        "斩" -> {
            // 弯刀弧：一撇弧形刀光
            val p = path {
                moveTo(0.82f * s, 0.10f * s)
                quadraticBezierTo(0.22f * s, 0.28f * s, 0.20f * s, 0.88f * s)
                quadraticBezierTo(0.52f * s, 0.46f * s, 0.82f * s, 0.10f * s)
                close()
            }
            drawPath(p, tint.copy(alpha = 0.85f))
        }
        "穿" -> {
            // 一支箭穿过竖线
            line(0.10f, 0.50f, 0.88f, 0.50f, w = sw * 0.9f)
            line(0.68f, 0.30f, 0.90f, 0.50f, w = sw * 0.9f)
            line(0.68f, 0.70f, 0.90f, 0.50f, w = sw * 0.9f)
            line(0.28f, 0.18f, 0.28f, 0.82f, w = sw * 0.8f)
        }
        "殴" -> {
            // 打击：中心实心圆 + 放射冲击线
            drawCircle(tint, radius = s * 0.17f, center = o(0.5f, 0.5f))
            rays(0.5f, 0.5f, 0.30f, 0.47f, 8, 0f)
        }
        "体" -> {
            // 躯干 / 铠甲轮廓
            val p = path {
                moveTo(0.30f * s, 0.10f * s); lineTo(0.70f * s, 0.10f * s)
                lineTo(0.80f * s, 0.38f * s); lineTo(0.66f * s, 0.90f * s)
                lineTo(0.34f * s, 0.90f * s); lineTo(0.20f * s, 0.38f * s); close()
            }
            fillStroke(p)
            line(0.22f, 0.42f, 0.78f, 0.42f, w = sw * 0.7f)
        }
        "头" -> {
            // 头盔：圆 + 面甲开口
            drawCircle(tint, radius = s * 0.34f, center = o(0.5f, 0.52f), style = stroke)
            line(0.16f, 0.52f, 0.84f, 0.52f, w = sw * 0.9f)
            line(0.5f, 0.18f, 0.5f, 0.52f, w = sw * 0.7f)
        }
        "腕" -> {
            // 手臂 + 拳头
            drawRoundRect(fill, o(0.10f, 0.40f), sz(0.46f, 0.26f), CornerRadius(s * 0.10f))
            drawRoundRect(tint, o(0.10f, 0.40f), sz(0.46f, 0.26f), CornerRadius(s * 0.10f), style = stroke)
            drawCircle(fill, radius = s * 0.20f, center = o(0.74f, 0.53f))
            drawCircle(tint, radius = s * 0.20f, center = o(0.74f, 0.53f), style = stroke)
        }
        "脚" -> {
            // 靴子
            val p = path {
                moveTo(0.30f * s, 0.10f * s); lineTo(0.60f * s, 0.10f * s)
                lineTo(0.60f * s, 0.56f * s); lineTo(0.88f * s, 0.70f * s)
                lineTo(0.88f * s, 0.88f * s); lineTo(0.30f * s, 0.88f * s); close()
            }
            fillStroke(p)
        }
        "发" -> {
            // 三缕飘发
            for (dx in listOf(-0.22f, 0f, 0.22f)) {
                val p = path {
                    moveTo((0.5f + dx) * s, 0.12f * s)
                    cubicTo((0.5f + dx - 0.10f) * s, 0.36f * s,
                        (0.5f + dx + 0.10f) * s, 0.60f * s,
                        (0.5f + dx) * s, 0.88f * s)
                }
                drawPath(p, tint, style = stroke)
            }
        }
        "治" -> {
            // 十字
            line(0.50f, 0.16f, 0.50f, 0.84f, w = sw * 1.5f)
            line(0.16f, 0.50f, 0.84f, 0.50f, w = sw * 1.5f)
        }
        "强" -> {
            // 双上箭头
            line(0.50f, 0.86f, 0.50f, 0.22f)
            line(0.28f, 0.42f, 0.50f, 0.20f); line(0.72f, 0.42f, 0.50f, 0.20f)
            line(0.28f, 0.66f, 0.50f, 0.48f); line(0.72f, 0.66f, 0.50f, 0.48f)
        }
        "弱" -> {
            // 双下箭头
            line(0.50f, 0.14f, 0.50f, 0.78f)
            line(0.28f, 0.58f, 0.50f, 0.80f); line(0.72f, 0.58f, 0.50f, 0.80f)
            line(0.28f, 0.34f, 0.50f, 0.52f); line(0.72f, 0.34f, 0.50f, 0.52f)
        }
        "反" -> {
            // 镜面 + 折返箭头
            line(0.52f, 0.10f, 0.52f, 0.90f, w = sw * 0.8f)
            line(0.14f, 0.26f, 0.42f, 0.50f); line(0.42f, 0.50f, 0.14f, 0.74f)
            line(0.86f, 0.26f, 0.62f, 0.50f); line(0.62f, 0.50f, 0.86f, 0.74f)
        }
        "炼" -> {
            // 炼金三角 + 液面线
            val p = path {
                moveTo(0.50f * s, 0.10f * s); lineTo(0.88f * s, 0.86f * s)
                lineTo(0.12f * s, 0.86f * s); close()
            }
            fillStroke(p)
            line(0.30f, 0.58f, 0.70f, 0.58f, w = sw * 0.8f)
        }
        "创" -> {
            // 四角星（创造）
            val p = path {
                moveTo(0.5f * s, 0.04f * s)
                quadraticBezierTo(0.56f * s, 0.44f * s, 0.96f * s, 0.5f * s)
                quadraticBezierTo(0.56f * s, 0.56f * s, 0.5f * s, 0.96f * s)
                quadraticBezierTo(0.44f * s, 0.56f * s, 0.04f * s, 0.5f * s)
                quadraticBezierTo(0.44f * s, 0.44f * s, 0.5f * s, 0.04f * s); close()
            }
            drawPath(p, tint.copy(alpha = 0.9f))
        }
        // ── 属性 ──────────────────────────────────────
        "火" -> {
            val p = path {
                moveTo(0.52f * s, 0.06f * s)
                cubicTo(0.74f * s, 0.30f * s, 0.84f * s, 0.46f * s, 0.76f * s, 0.68f * s)
                cubicTo(0.70f * s, 0.86f * s, 0.56f * s, 0.94f * s, 0.46f * s, 0.92f * s)
                cubicTo(0.22f * s, 0.86f * s, 0.14f * s, 0.62f * s, 0.30f * s, 0.42f * s)
                cubicTo(0.38f * s, 0.34f * s, 0.42f * s, 0.30f * s, 0.42f * s, 0.20f * s)
                cubicTo(0.46f * s, 0.28f * s, 0.48f * s, 0.32f * s, 0.52f * s, 0.06f * s); close()
            }
            fillStroke(p)
        }
        "冰" -> {
            // 六角雪花
            for (k in 0 until 3) {
                val a = Math.toRadians(60.0 * k)
                val c = cos(a).toFloat(); val sn = sin(a).toFloat()
                line(0.5f - c * 0.42f, 0.5f - sn * 0.42f, 0.5f + c * 0.42f, 0.5f + sn * 0.42f)
            }
            drawCircle(tint, radius = s * 0.09f, center = o(0.5f, 0.5f))
        }
        "土" -> {
            // 双峰山
            val p = path {
                moveTo(0.06f * s, 0.86f * s); lineTo(0.34f * s, 0.30f * s)
                lineTo(0.50f * s, 0.60f * s); lineTo(0.68f * s, 0.22f * s)
                lineTo(0.94f * s, 0.86f * s); close()
            }
            fillStroke(p)
        }
        "雷" -> {
            // 闪电
            val p = path {
                moveTo(0.60f * s, 0.04f * s); lineTo(0.24f * s, 0.56f * s)
                lineTo(0.46f * s, 0.56f * s); lineTo(0.36f * s, 0.96f * s)
                lineTo(0.76f * s, 0.42f * s); lineTo(0.54f * s, 0.42f * s)
                lineTo(0.68f * s, 0.04f * s); close()
            }
            drawPath(p, tint.copy(alpha = 0.9f))
        }
        "圣" -> {
            // 光轮：实心日 + 光芒
            drawCircle(tint, radius = s * 0.16f, center = o(0.5f, 0.5f))
            rays(0.5f, 0.5f, 0.28f, 0.46f, 8, 0f)
        }
        "暗" -> {
            // 月牙
            val p = path {
                moveTo(0.64f * s, 0.10f * s)
                cubicTo(0.18f * s, 0.24f * s, 0.18f * s, 0.76f * s, 0.64f * s, 0.90f * s)
                cubicTo(0.40f * s, 0.74f * s, 0.40f * s, 0.26f * s, 0.64f * s, 0.10f * s)
                close()
            }
            drawPath(p, tint.copy(alpha = 0.9f))
        }
        else -> {
            drawCircle(fill, radius = s * 0.34f, center = o(0.5f, 0.5f))
            drawCircle(tint, radius = s * 0.34f, center = o(0.5f, 0.5f), style = stroke)
        }
    }
}
